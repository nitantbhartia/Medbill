import zipfile

import cms_loader
import hospital_bootstrap
from db import get_db

HEADER = "Column 1\tColumn 2\t*=in existence\tEffective\tDeletion\tModifier\tPTP Edit Rationale\n"


def _fake_release(raw, rows_per_part=2):
    raw.mkdir(parents=True, exist_ok=True)
    for part in range(1, 5):
        body = "CPT only copyright\nColumn1/Column2 Edits\n" + HEADER + "\t\tprior to 1996\tDate\tDate\t0=not allowed\n"
        for i in range(rows_per_part):
            body += f"9{part}{i:03d}\t8{part}{i:03d}\t\t20261001\t*\t1\tMutually exclusive procedures\n"
        with zipfile.ZipFile(raw / f"ncci_{cms_loader.NCCI_QUARTER}_pra_f{part}.zip", "w") as zf:
            zf.writestr(f"ccipra-{cms_loader.NCCI_RELEASE}-f{part}.TXT", body)
            zf.writestr(f"ccipra-{cms_loader.NCCI_RELEASE}-f{part}.xlsx", b"not read")


def test_the_current_release_loads_once(tmp_path, monkeypatch):
    _fake_release(tmp_path / "raw")
    monkeypatch.setattr(cms_loader, "urlretrieve", lambda *a: (_ for _ in ()).throw(AssertionError("no download")))
    original = cms_loader.refresh_ncci_release
    monkeypatch.setattr(cms_loader, "refresh_ncci_release",
                        lambda: original(str(tmp_path / "raw"), str(tmp_path / "processed")))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source LIKE 'ncci_%'")
    assert hospital_bootstrap.ensure_current_ncci_edits() is True
    assert hospital_bootstrap.ensure_current_ncci_edits() is False  # recorded: not again
    with get_db() as db:
        row = db.execute("SELECT effective_date, deletion_date, modifier_indicator FROM ncci_edits "
                         "WHERE column_1_code = '91000' AND column_2_code = '81000'").fetchone()
        logged = db.execute("SELECT records_updated FROM data_refresh_log WHERE source = ? AND status = 'success'",
                            (f"ncci_{cms_loader.NCCI_QUARTER}",)).fetchone()
    assert tuple(row) == ("2026-10-01", None, "1")
    assert logged["records_updated"] == 8


def test_a_failed_load_is_logged_and_retried(tmp_path, monkeypatch):
    monkeypatch.setattr(cms_loader, "refresh_ncci_release", lambda: (_ for _ in ()).throw(OSError("CMS down")))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source LIKE 'ncci_%'")
    assert hospital_bootstrap.ensure_current_ncci_edits() is False
    with get_db() as db:
        status = db.execute("SELECT status FROM data_refresh_log WHERE source LIKE 'ncci_%'").fetchone()["status"]
    assert status == "error"


MUE_CSV = ('"Current Procedural Terminology (CPT) codes ... copyright 2025 American Medical Association.\n\nCPT\xae is a registered '
           'trademark.",,,\n"HCPCS/\nCPT Code",Practitioner Services MUE Values,MUE Adjudication Indicator,MUE Rationale\n')


def test_the_real_mue_layout_loads(tmp_path):
    path = tmp_path / "mue.csv"
    body = MUE_CSV + "".join(f"{9000 + i}0,{1 + i % 3},2 Date of Service Edit: Policy,Code Descriptor\n" for i in range(5))
    path.write_bytes(body.encode("latin-1"))  # the notice's ® is not UTF-8 in CMS's file
    assert cms_loader.load_mue_limits(str(path), "practitioner", "2026 Q4", "2026-10-01") == 5
    with get_db() as db:
        row = db.execute("SELECT max_units, version FROM mue_limits WHERE code = '90010'").fetchone()
    assert tuple(row) == (2, "2026 Q4")


def test_the_mue_tables_load_once(tmp_path, monkeypatch):
    def fake_download(url, dest):
        rows = "".join(f"A{i:04d},{1 + i % 4},2 Date of Service Edit: Policy,x\n" for i in range(1200))
        with zipfile.ZipFile(dest, "w") as zf:
            zf.writestr("MCR_MUE_Eff_10-01-2026.csv", (MUE_CSV + rows).encode("latin-1"))
    monkeypatch.setattr(cms_loader, "urlretrieve", fake_download)
    original = cms_loader.refresh_mue_release
    monkeypatch.setattr(cms_loader, "refresh_mue_release", lambda quarter: original(quarter, str(tmp_path)))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source LIKE 'mue_%'")
    assert hospital_bootstrap.ensure_current_mue_limits() is True
    assert hospital_bootstrap.ensure_current_mue_limits() is False
    assert list(tmp_path.iterdir()) == []  # downloads removed


def test_the_newest_quarter_s_limit_applies():
    from validators.quantity import mue_limit
    with get_db() as db:
        db.execute("DELETE FROM mue_limits WHERE code = 'Q9999'")
        db.execute("INSERT INTO mue_limits VALUES ('Q9999', 6, 'practitioner', '2026 Q1', '2026-01-01')")
        db.execute("INSERT INTO mue_limits VALUES ('Q9999', 2, 'practitioner', '2026 Q4', '2026-10-01')")
        db.execute("INSERT INTO mue_limits VALUES ('Q9999', 3, 'outpatient', '2026 Q4', '2026-10-01')")
    assert mue_limit("Q9999") == (3, "2026 Q4")
