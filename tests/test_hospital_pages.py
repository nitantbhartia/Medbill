"""Regression tests for hospital SEO landing pages and sitemap."""

import os
import sys
from unittest.mock import MagicMock

# Mock google.genai before app import chain.
sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())

os.environ["DB_PATH"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

import config  # noqa: E402
from db import get_db  # noqa: E402
from hospital_seo import clear_comparison_cache, get_hospital_profile, upsert_hospital_row  # noqa: E402
from main import app  # noqa: E402


client = TestClient(app)


def _seed_hospital():
    upsert_hospital_row(
        {
            "facility_id": "10001",
            "name": "Memorial Regional Hospital",
            "address": "3501 Johnson St",
            "city": "Hollywood",
            "state": "FL",
            "zip": "33021",
            "ownership": "Voluntary non-profit",
            "hospital_type": "Acute Care Hospitals",
            "bed_count": 738,
            "cms_star_rating": 3,
            "slug": "memorial-regional-hospital-hollywood",
            "is_nonprofit": 1,
            "lat": 26.0165,
            "lon": -80.1794,
        }
    )
    with get_db() as db:
        db.execute(
            """
            INSERT INTO hcahps_scores (
                facility_id, recommend_yes, doctor_communication_top,
                nurse_communication_top, survey_period, data_updated
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            ("010001", 72.0, 78.0, 74.0, "2025-Q4", "2026-01-15"),
        )
        db.execute(
            """
            INSERT INTO hospital_financials (
                facility_id, total_charges, total_revenue, cost_to_charge_ratio, charity_care_pct_revenue,
                nonprofit_status, has_financial_assistance, fa_application_url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            ("010001", 1200000000.0, 400000000.0, 0.33, 2.1, 1, 1, "https://example.org/fap"),
        )
        db.execute(
            """
            INSERT INTO transparency_files (facility_id, file_url, parse_status, file_format, last_parsed)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("010001", "https://example.org/transparency.csv", "parsed", "csv", "2026-01-22"),
        )
        db.execute(
            """
            INSERT INTO hospital_prices (
                facility_id, cpt_code, description, gross_charge, cash_price,
                medicare_rate, markup_vs_medicare, data_year
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            ("010001", "99285", "ER visit level 5", 2800.0, 1600.0, 227.0, 12.33, 2026),
        )
        db.execute(
            """
            INSERT INTO medicare_rates (cpt_code, description, locality, facility_rate, non_facility_rate, effective_year)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(cpt_code, locality, effective_year) DO UPDATE SET description=excluded.description
            """,
            ("99285", "Emergency visit, high severity", "0000000", 227.0, 227.0, 2026),
        )
        db.execute(
            """
            INSERT INTO billing_metrics (
                facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                max_markup_vs_medicare, procedures_compared, cash_discount_avg_pct, billing_grade
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            ("010001", 12.33, 12.33, 12.33, 8, 42.9, "F"),
        )
        db.execute(
            """
            INSERT INTO benchmark_averages (
                scope, cpt_code, avg_gross_charge, avg_cash_price,
                avg_markup_vs_medicare, hospital_count
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            ("FL", "99285", 2400.0, 1400.0, 10.8, 12),
        )


class TestHospitalSeoPages:
    def test_hospital_index_redirect(self):
        _seed_hospital()
        resp = client.get("/hospital")
        assert resp.status_code == 200  # followed redirect
        assert "Hospital Billing Report Card Directory" in resp.text
        assert "/hospitals/fl/" in resp.text

    def test_state_page(self):
        _seed_hospital()
        resp = client.get("/hospitals/fl/")
        assert resp.status_code == 200
        assert "Florida Hospital Billing Report Cards" in resp.text
        assert "Memorial Regional Hospital" in resp.text
        assert "/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/" in resp.text

    def test_city_page(self):
        _seed_hospital()
        resp = client.get("/hospitals/fl/hollywood/")
        assert resp.status_code == 200
        assert "Hollywood, Florida Hospital Billing Comparison" in resp.text
        assert "Memorial Regional Hospital" in resp.text

    def test_hospital_profile_page(self):
        _seed_hospital()
        upsert_hospital_row(
            {
                "facility_id": "10011",
                "name": "State Comparison Hospital",
                "city": "Orlando",
                "state": "FL",
                "slug": "state-comparison-hospital-orlando",
                "lat": 28.5383,
                "lon": -81.3792,
            }
        )
        upsert_hospital_row(
            {
                "facility_id": "10012",
                "name": "National Comparison Hospital",
                "city": "Boston",
                "state": "MA",
                "slug": "national-comparison-hospital-boston",
                "lat": 42.3601,
                "lon": -71.0589,
            }
        )
        with get_db() as db:
            db.execute(
                """
                INSERT INTO billing_metrics (
                    facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                    max_markup_vs_medicare, procedures_compared, cash_discount_avg_pct, billing_grade
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                ("010011", 6.2, 6.2, 6.2, 8, 20.0, "D"),
            )
            db.execute(
                """
                INSERT INTO billing_metrics (
                    facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                    max_markup_vs_medicare, procedures_compared, cash_discount_avg_pct, billing_grade
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                ("010012", 2.8, 2.8, 2.8, 8, 10.0, "B"),
            )
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert "Memorial Regional Hospital" in resp.text
        assert "Call billing" in resp.text
        assert "free or discounted care" in resp.text
        assert "Send it in writing" in resp.text
        assert "Prices at a glance" in resp.text
        assert "Common procedure prices" in resp.text
        assert "Grade legend:" in resp.text
        assert 'data-free-map="hospital"' in resp.text
        assert "Location" in resp.text
        assert "Last updated:" in resp.text
        assert "Check my bill" in resp.text
        expected = f'<link rel="canonical" href="{config.APP_URL.rstrip("/")}/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/"'
        assert expected in resp.text

    def test_legacy_route_redirects_to_canonical(self):
        _seed_hospital()
        resp = client.get("/hospital/fl/memorial-regional-hospital-hollywood", follow_redirects=False)
        assert resp.status_code == 301
        assert resp.headers["location"] == "/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/"

    def test_city_slug_fallback_redirects_to_canonical_slug(self):
        upsert_hospital_row(
            {
                "facility_id": "10021",
                "name": "Aspirus Iron River Hospital Inc",
                "city": "Iron River",
                "state": "MI",
                "slug": "aspirus-iron-river-hospital-inc",
            }
        )
        resp = client.get("/hospitals/mi/iron-river/aspirus-iron-river-hospital", follow_redirects=True)
        assert resp.status_code == 200
        assert "/hospitals/mi/iron-river/aspirus-iron-river-hospital-inc/" in resp.text

    def test_top_stat_falls_back_when_hcahps_missing(self):
        _seed_hospital()
        with get_db() as db:
            db.execute("DELETE FROM hcahps_scores WHERE facility_id = ?", ("010001",))
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert "Would Recommend" not in resp.text
        assert "Bed Count" in resp.text
        assert ">738<" in resp.text

    def test_hospital_map_fallback_when_coordinates_missing(self):
        _seed_hospital()
        with get_db() as db:
            db.execute("UPDATE hospitals SET lat = NULL, lon = NULL WHERE facility_id = ?", ("010001",))
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert "Location map unavailable for this hospital." in resp.text

    def test_df_hospital_shows_surgery_center_alternative_callout(self):
        _seed_hospital()
        with get_db() as db:
            db.execute(
                """
                INSERT OR REPLACE INTO facilities (
                    facility_id, name, city, state, state_slug, city_slug, slug, facility_type, lat, lon, is_hospital_owned
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                ("asc-near-1", "Nearby ASC One", "Hollywood", "FL", "fl", "hollywood", "nearby-asc-one", "asc", 26.02, -80.18, 0),
            )
            db.execute(
                """
                INSERT OR REPLACE INTO facility_billing_metrics (
                    facility_id, facility_type, avg_markup, procedures_compared, billing_grade, benchmark_type
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                ("asc-near-1", "asc", 2.2, 12, "B", "asc"),
            )
            db.execute(
                """
                INSERT OR REPLACE INTO procedure_prices (
                    facility_id, cpt_code, description, gross_charge, medicare_benchmark_rate,
                    markup_vs_medicare, data_year, facility_type, medicare_benchmark_type
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                ("asc-near-1", "99285", "ER visit level 5", 900.0, 250.0, 3.6, 2026, "asc", "asc"),
            )
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert "Lower-cost alternatives for elective procedures" in resp.text
        assert "Nearby ASC One" in resp.text

    def test_top_stat_never_shows_directory_status(self):
        upsert_hospital_row(
            {
                "facility_id": "10031",
                "name": "No Metrics Hospital",
                "city": "Nowhere",
                "state": "TX",
                "slug": "no-metrics-hospital-nowhere",
            }
        )
        with get_db() as db:
            db.execute(
                """
                INSERT INTO billing_metrics (
                    facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                    max_markup_vs_medicare, procedures_compared, billing_grade
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                ("010031", 4.1, 4.1, 4.1, 7, "C"),
            )
        resp = client.get("/hospitals/tx/nowhere/no-metrics-hospital-nowhere/")
        assert resp.status_code == 200
        assert "Directory Status" not in resp.text
        assert "Patient Experience" in resp.text
        assert "Not Reported" in resp.text

    def test_sitemap_contains_hospital_paths(self):
        _seed_hospital()
        resp = client.get("/sitemap-hospitals.xml")
        assert resp.status_code == 200
        assert resp.headers["content-type"].startswith("application/xml")
        assert "<sitemapindex" not in resp.text
        assert "/hospitals/fl/" in resp.text
        assert "/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/" in resp.text

    def test_sitemap_leaves_out_hospitals_without_prices_and_one_hospital_cities(self):
        _seed_hospital()
        with get_db() as db:
            db.execute("DELETE FROM hospital_prices WHERE facility_id = '010001'")
        sitemap = client.get("/sitemap-hospitals.xml").text
        assert "/hospitals/fl/" in sitemap
        assert "/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/" not in sitemap
        assert "/hospitals/fl/hollywood/</loc>" not in sitemap
        assert client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/").status_code == 200  # still open

    def test_sitemap_and_robots_entrypoints(self):
        _seed_hospital()
        sitemap = client.get("/sitemap.xml", follow_redirects=True)
        assert sitemap.status_code == 200
        assert "<sitemapindex" in sitemap.text
        assert "https://billkarma.app/sitemap-hospitals.xml" in sitemap.text
        assert "/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/" not in sitemap.text

        robots = client.get("/robots.txt")
        assert robots.status_code == 200
        assert "User-agent: *" in robots.text
        assert "Allow: /" in robots.text
        assert "Sitemap: https://billkarma.app/sitemap.xml" in robots.text
        assert "Disallow: /itemized-bill?\n" in robots.text and "Disallow: /itemized-bill\n" not in robots.text

    def test_profile_uses_description_fallback_and_cash_column_logic(self):
        _seed_hospital()
        with get_db() as db:
            db.execute(
                """
                INSERT INTO hospital_prices (
                    facility_id, cpt_code, description, gross_charge, cash_price,
                    medicare_rate, markup_vs_medicare, data_year
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(facility_id, cpt_code, data_year) DO UPDATE SET
                    description=excluded.description,
                    gross_charge=excluded.gross_charge,
                    cash_price=excluded.cash_price,
                    medicare_rate=excluded.medicare_rate,
                    markup_vs_medicare=excluded.markup_vs_medicare
                """,
                ("010001", "99284", None, 1400.0, 1400.0, 157.0, 8.92, 2026),
            )
            db.execute(
                """
                INSERT INTO medicare_rates (cpt_code, description, locality, facility_rate, non_facility_rate, effective_year)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(cpt_code, locality, effective_year) DO UPDATE SET description=excluded.description
                """,
                ("99284", "Emergency visit, moderate-high severity", "0000000", 157.0, 157.0, 2026),
            )

        profile = get_hospital_profile("fl", "hollywood", "memorial-regional-hospital-hollywood")
        assert profile is not None
        by_code = {row["cpt_code"]: row for row in profile["prices"]}
        assert by_code["99284"]["description"] == "ER visit, level 4"
        assert profile["show_cash_column"] is True

    def test_nearby_hospitals_excludes_empty_metrics_and_normalizes_name(self):
        _seed_hospital()
        upsert_hospital_row(
            {
                "facility_id": "10002",
                "name": "ASCENSION ALLEGAN HOSPITAL",
                "city": "Hollywood",
                "state": "FL",
                "slug": "ascension-allegan-hospital-hollywood",
                "lat": 26.05,
                "lon": -80.2,
            }
        )
        upsert_hospital_row(
            {
                "facility_id": "10003",
                "name": "No Data Medical Center",
                "city": "Hollywood",
                "state": "FL",
                "slug": "no-data-medical-center-hollywood",
                "lat": 26.07,
                "lon": -80.21,
            }
        )
        with get_db() as db:
            db.execute(
                """
                INSERT INTO billing_metrics (
                    facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                    max_markup_vs_medicare, procedures_compared, cash_discount_avg_pct, billing_grade
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                ("010002", 3.4, 3.2, 4.0, 10, 20.0, "C"),
            )
            db.execute(
                "INSERT INTO billing_metrics (facility_id, procedures_compared, billing_grade) VALUES (?, ?, ?)",
                ("010003", 0, "N/A"),
            )

        profile = get_hospital_profile("fl", "hollywood", "memorial-regional-hospital-hollywood")
        assert profile is not None
        names = [row["name"] for row in profile["nearby"]]
        assert "Ascension Allegan Hospital" in names
        assert "No Data Medical Center" not in names

    def test_listings_normalize_uppercase_city_and_name(self):
        upsert_hospital_row(
            {
                "facility_id": "20001",
                "name": "ADVENTIST HEALTH SYSTEM SUNBELT INC.",
                "city": "WAUCHULA",
                "state": "FL",
                "slug": "adventist-health-system-sunbelt-inc-waurchula",
            }
        )
        state_resp = client.get("/hospitals/fl/")
        assert state_resp.status_code == 200
        assert "Adventist Health System Sunbelt" in state_resp.text
        assert "Wauchula" in state_resp.text

    def test_hospital_page_has_og_and_no_markup_for_questions_it_does_not_show(self):
        _seed_hospital()
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert 'property="og:title"' in resp.text
        assert 'property="og:description"' in resp.text
        assert 'property="og:image"' in resp.text
        assert '<meta name="robots" content="index, follow">' in resp.text
        assert "FAQPage" not in resp.text

    def test_grade_gauge_shows_with_metrics(self):
        _seed_hospital()
        # Build enough state + national metrics to verify grade gauge renders.
        for i in range(130):
            fid = f"3{i:04d}"
            upsert_hospital_row(
                {
                    "facility_id": fid,
                    "name": f"Sample Hospital {i}",
                    "city": "Hollywood" if i < 80 else "Albany",
                    "state": "FL" if i < 80 else "GA",
                    "slug": f"sample-hospital-{i}",
                }
            )
            with get_db() as db:
                db.execute(
                    """
                    INSERT INTO billing_metrics (
                        facility_id, avg_markup_vs_medicare, median_markup_vs_medicare,
                        max_markup_vs_medicare, procedures_compared, cash_discount_avg_pct, billing_grade
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (fid.zfill(6), 3.4 + (i % 5) * 0.1, 3.4, 4.2, 10, 10.0, "C"),
                )
        clear_comparison_cache()
        resp = client.get("/hospitals/fl/hollywood/memorial-regional-hospital-hollywood/")
        assert resp.status_code == 200
        assert 'class="bk-grade"' in resp.text
        assert "Benchmark samples:" not in resp.text

    def test_data_quality_endpoint(self):
        _seed_hospital()
        resp = client.get("/ops/data-quality")
        assert resp.status_code == 200
        data = resp.json()
        assert "hospitals_total" in data
        assert "metrics_with_avg" in data
        assert "hcahps_recommend_yes" in data
        assert "grade_distribution" in data
        assert "markup_quantiles" in data
        assert "last_refresh_by_source" in data

    def test_old_content_version_regenerates_tips_on_profile(self):
        _seed_hospital()
        with get_db() as db:
            db.execute(
                """
                INSERT INTO hospital_content (facility_id, dispute_tips, model_used)
                VALUES (?, ?, ?)
                ON CONFLICT(facility_id) DO UPDATE SET
                    dispute_tips=excluded.dispute_tips,
                    model_used=excluded.model_used
                """,
                ("010001", "Generic stale tip.", "deterministic-template-v0"),
            )
        profile = get_hospital_profile("fl", "hollywood", "memorial-regional-hospital-hollywood")
        assert profile is not None
        assert "Generic stale tip." not in profile["tips"]
        assert "Memorial Regional Hospital" in profile["tips"]

    def test_comparison_averages_exclude_extreme_outliers(self):
        _seed_hospital()
        upsert_hospital_row(
            {
                "facility_id": "11001",
                "name": "MI Regular A",
                "city": "Detroit",
                "state": "MI",
                "slug": "mi-regular-a-detroit",
            }
        )
        upsert_hospital_row(
            {
                "facility_id": "11002",
                "name": "MI Regular B",
                "city": "Lansing",
                "state": "MI",
                "slug": "mi-regular-b-lansing",
            }
        )
        with get_db() as db:
            db.execute("UPDATE hospitals SET state = 'MI', state_slug = 'mi' WHERE facility_id = '010001'")
            db.execute(
                "INSERT INTO billing_metrics (facility_id, avg_markup_vs_medicare, procedures_compared, billing_grade) VALUES (?, ?, ?, ?)",
                ("011001", 3.2, 10, "C"),
            )
            db.execute(
                "INSERT INTO billing_metrics (facility_id, avg_markup_vs_medicare, procedures_compared, billing_grade) VALUES (?, ?, ?, ?)",
                ("011002", 3.8, 10, "C"),
            )
            # Extreme outlier should be filtered from comparison averages.
            upsert_hospital_row(
                {
                    "facility_id": "11003",
                    "name": "Extreme Outlier",
                    "city": "Flint",
                    "state": "MI",
                    "slug": "extreme-outlier-flint",
                }
            )
            db.execute(
                "INSERT INTO billing_metrics (facility_id, avg_markup_vs_medicare, procedures_compared, billing_grade) VALUES (?, ?, ?, ?)",
                ("011003", 80.0, 10, "F"),
            )
        clear_comparison_cache()
        profile = get_hospital_profile("mi", "hollywood", "memorial-regional-hospital-hollywood")
        assert profile is not None
        assert profile["comparison"]["state_avg_markup_raw"] < 10.0
        assert profile["comparison"]["national_avg_markup_raw"] < 15.0

    def test_d_grade_gauge_stays_in_d_band(self):
        _seed_hospital()
        with get_db() as db:
            db.execute(
                """
                UPDATE billing_metrics
                SET avg_markup_vs_medicare = 6.5,
                    median_markup_vs_medicare = 6.5,
                    max_markup_vs_medicare = 6.5,
                    billing_grade = 'D'
                WHERE facility_id = ?
                """,
                ("010001",),
            )
        profile = get_hospital_profile("fl", "hollywood", "memorial-regional-hospital-hollywood")
        assert profile is not None
        p = profile["grade_gauge_pct"]
        # D grade band maps to 0.2..0.4 by product scale (5x-8x Medicare).
        assert p is not None
        assert 0.2 <= p <= 0.4


class TestDoltHubDuplicates:
    def _seed_pensacola_pair(self):
        # DoltHub row (NPI) loaded first takes the plain slug; the CMS row (CCN) gets an id suffix.
        upsert_hospital_row({"facility_id": "1700979465", "name": "BAPTIST HOSPITAL", "city": "PENSACOLA",
                             "state": "FL", "slug": "baptist-hospital-pensacola"})
        upsert_hospital_row({"facility_id": "100093", "name": "BAPTIST HOSPITAL", "city": "PENSACOLA",
                             "state": "FL", "phone": "(850) 434-4011", "slug": "baptist-hospital-pensacola"})
        upsert_hospital_row({"facility_id": "1942538012", "name": "WEST FLORIDA HOSPITAL", "city": "PENSACOLA",
                             "state": "FL", "slug": "west-florida-hospital-pensacola"})

    def test_exact_duplicate_removed_and_suffixed_url_redirects(self):
        import hospital_bootstrap

        self._seed_pensacola_pair()
        with get_db() as db:
            suffixed = db.execute("SELECT slug FROM hospitals WHERE facility_id = '100093'").fetchone()["slug"]
        assert suffixed == "baptist-hospital-pensacola-100093"

        removed = hospital_bootstrap._delete_hospitals(hospital_bootstrap._exact_dolthub_duplicates())
        assert removed == 1
        upsert_hospital_row({"facility_id": "100093", "name": "BAPTIST HOSPITAL", "city": "PENSACOLA",
                             "state": "FL", "phone": "(850) 434-4011", "slug": "baptist-hospital-pensacola"})

        resp = client.get(f"/hospitals/fl/pensacola/{suffixed}/", follow_redirects=False)
        assert resp.status_code == 301
        assert resp.headers["location"] == "/hospitals/fl/pensacola/baptist-hospital-pensacola/"
        page = client.get("/hospitals/fl/pensacola/baptist-hospital-pensacola/")
        assert "(850) 434-4011" in page.text

    def test_matched_duplicate_found_by_npi(self):
        import hospital_bootstrap

        self._seed_pensacola_pair()
        matches = {
            "100093": {"npi": "1700979465"},
            "1942538012": {"npi": "1942538012"},
            "100231": {"npi": "1942538012"},
        }
        assert hospital_bootstrap._matched_dolthub_duplicates(matches) == ["1700979465", "1942538012"]
