"""What letters, scripts and messages say, where the words were once wrong. Each test fails on the text as it was."""

import json
from datetime import date

import pytest

import appeal_case_letter
import appeal_rules
import assistance_application
import dispute_workflow
import insurer_policies
import itemized_request
import mail_letter
import report_recheck
import settlement
from analyzer import analyze_bill, save_bill_and_findings
from db import get_db
from tests.conftest import SAMPLE_BILL

DAY = date(2026, 12, 5)
DENIAL = [{"role": "denial", "pages": 1}]
ADDRESS = {"name": "Example Contractor", "line1": "1 Main St", "city": "Miami", "state": "FL", "zip": "33101"}


def _case(**changes) -> dict:
    return {"category": "necessity", "plan_type": "employer", "timing": "post_service", "insurer_name": "Aetna", "service_description": "MRI of the knee",
            "letter_date": "2026-11-01", **changes}


def _letter(case: dict, attachments=()) -> str:
    return appeal_case_letter.build(case, name="Ana Diaz", member_id="M1", claim_number="C1", attachments=list(attachments), today=DAY)


def _bill(**changes) -> int:
    bill = {**SAMPLE_BILL, **changes}
    return save_bill_and_findings(None, bill, analyze_bill(bill, "33021"))


def _undated(bill_id: int) -> None:
    """The scan found no date on any charge, only the statement's own."""
    with get_db() as db:
        db.execute("UPDATE line_items SET date_of_service = NULL WHERE bill_id = ?", (bill_id,))
        for row in db.execute("SELECT id, details FROM findings WHERE bill_id = ?", (bill_id,)).fetchall():
            details = json.loads(row["details"] or "{}")
            (details.get("line_item") or {}).pop("date_of_service", None)
            db.execute("UPDATE findings SET details = ? WHERE id = ?", (json.dumps(details), row["id"]))


# ── The appeal letter ──

@pytest.mark.parametrize("plan", appeal_case_letter.TO_OTHERS)
@pytest.mark.parametrize("category", list(appeal_rules.CATEGORIES))
def test_a_letter_to_the_state_or_medicare_never_says_they_made_the_decision(plan, category):
    text = _letter(_case(plan_type=plan, category=category, is_final_decision=True, denial_reason_text="Not needed"), DENIAL)
    for words in ("You decided", "You denied", "You processed", "Your decision", "peer-to-peer", "you relied on"):
        assert words not in text
    assert "The decision says" in text


def test_the_insurer_is_still_told_what_it_decided():
    assert "You decided MRI of the knee was not medically necessary" in _letter(_case())


@pytest.mark.parametrize("timing", ["pre_service", "urgent"])
def test_care_not_yet_given_is_asked_for_and_not_paid_for(timing):
    text = _letter(_case(timing=timing), [{"role": "doctor_letter", "pages": 1}])
    assert "approve this care" in text and "process the claim for payment" not in text
    assert "I need it to diagnose" in text and "why I need MRI" in text and "needed" not in text
    assert "process the claim for payment" in _letter(_case())


def test_original_medicare_is_not_asked_for_a_72_hour_answer_it_does_not_give():
    text = _letter(_case(timing="urgent", plan_type="medicare"))
    assert "72 hours" not in text and "EXPEDITED" not in text and "as soon as you can" in text
    assert "within 72 hours" in _letter(_case(timing="urgent"))
    assert appeal_rules.decision_days("urgent", "medicare") == 60 and appeal_rules.decision_days("urgent", "employer") == 3
    script = appeal_case_letter.urgent_call_script(_case(timing="urgent", plan_type="medicare"))
    assert "60 days" in script and "expedited" not in script


def test_enclosures_are_only_named_when_they_are_there():
    final = _case(plan_type="medicare", is_final_decision=True)
    assert "I am including" not in _letter(final) and "notice is attached" not in _letter(final)
    assert "A copy of the redetermination notice is attached." in _letter(final, DENIAL)
    request = appeal_case_letter.next_level_request(_case(decision="no", decision_on="2026-12-01"), name="Ana", today=DAY)
    assert "enclosed" not in request and "medically necessary" not in request


def test_a_long_blank_is_never_mailed():
    text = _letter(_case(plan_type="medicare", is_final_decision=True))
    assert mail_letter.blanks_left(text) == ["[Office named in your redetermination notice]"]
    assert mail_letter.blanks_left(f"[{'x' * 120}]")
    ready = mail_letter.prepare_text(text, {**ADDRESS, "name": "Ana Diaz"}, ADDRESS)
    assert mail_letter.blanks_left(ready) == [] and "Example Contractor\n1 Main St" in ready


def test_the_representative_letter_carries_no_advice_to_the_patient():
    text = appeal_case_letter.representative(_case(plan_type="medicare_advantage"), name="Ana", helper_name="Luis", today=DAY)
    assert "CMS-1696" not in text and text.endswith("Luis")


def test_the_doctor_note_is_in_the_patients_voice():
    other = appeal_case_letter.doctor_request(_case(category_title="Your claim was denied"), "Ana", None)
    assert "your claim" not in other.lower()
    covered = appeal_case_letter.doctor_request(_case(category_title="They said your plan doesn't cover it", timing="urgent"), "Ana", None)
    assert "They said my plan doesn't cover it." in covered and "why I need MRI of the knee now" in covered


def test_the_doctor_note_quotes_what_the_insurer_wrote():
    reason = "The records do not show six weeks of treatment before imaging."
    text = appeal_case_letter.doctor_request(_case(denial_reason_text=f'"{reason}"'), "Ana", None)
    assert f"They wrote: \u201c{reason}\u201d" in text and "- the doctor's answer to what they wrote above" in text
    for nothing in (None, "", "CO-50"):
        assert "They wrote" not in appeal_case_letter.doctor_request(_case(denial_reason_text=nothing), "Ana", None)


# ── The dispute letter and the phone script ──

def test_words_keep_their_apostrophes_and_capitals():
    assert dispute_workflow._proper("patient's room CBC iPhone") == "Patient's Room CBC iPhone"


def test_the_statement_date_is_never_called_the_date_of_care():
    bill_id = _bill()
    _undated(bill_id)
    letter, script = dispute_workflow.build_dispute_letter(bill_id)["letter"], dispute_workflow.build_phone_script(bill_id)
    assert "Date of Service" not in letter and "services received on" not in letter and "billed on the statement dated" in letter
    assert "for services on" not in script and "On the statement dated" in script
    assert "Enclosures" not in letter


def test_a_charge_without_a_code_or_level_leaves_no_gap():
    text = dispute_workflow._finding_paragraph("duplicate", "N/A", "MRI knee", 10, 0, dispute_workflow._when(None, None), {"duplicate_count": 2})
    assert "N/A" not in text and "()" not in text and "for MRI knee. Please" in text
    level = dispute_workflow._finding_paragraph("upcoding", "", "ER visit", 10, 0, dispute_workflow._when(None, None), {})
    assert "the visit level billed" in level and "level  visit" not in level


def test_withdrawing_several_items_reads_as_several(monkeypatch):
    bill_id = _bill()
    monkeypatch.setattr(report_recheck, "withdrawn_items_for_sent_letter", lambda _: ["CBC", "Chest X-ray"])
    script = dispute_workflow.build_phone_script(bill_id)
    assert "these charges were errors" in script and "you withdraw those items" in script


# ── Money and assistance ──

def test_charges_before_insurance_are_never_called_the_balance():
    bill_id = _bill()
    with get_db() as db:
        db.execute("UPDATE bills SET total_patient_owes = NULL, total_charged = 9000, provider_name = NULL WHERE id = ?", (bill_id,))
    offer = settlement.letter_for_bill(bill_id, 100, DAY)
    assert offer["balance"] is None and "Balance shown" not in offer["letter"] and "9,000" not in offer["letter"]
    assert offer["letter"].count("Patient Financial Services") == 1 and "December 5, 2026" in offer["letter"]
    application = assistance_application.build(bill_id, 150, 1, "FL", [])["letter"]
    assert "9,000" not in application and "Balance: [the amount" in application and "Patient Financial Services" not in application
    assert "household of one, and my income" in application
    assert "Patient Financial Services" not in itemized_request.for_bill(bill_id, DAY)["letter"]


def test_an_assistance_letter_names_the_days_of_care_or_the_statement():
    bill_id = _bill()
    _undated(bill_id)
    assert "on the statement dated" in assistance_application.build(bill_id, 150, 2, "FL", [])["letter"]
    assert assistance_application._care_dates("2026-09-01", "2026-09-03", "2026-10-01") == " for care from September 1, 2026 to September 3, 2026"


@pytest.mark.parametrize("answer, settled, words", [("maybe", None, "answer"), ("accepted", None, "amount you agreed to pay")])
def test_a_settlement_mistake_is_named_in_plain_words(answer, settled, words):
    with pytest.raises(ValueError, match=words):
        settlement._valid(answer, 100, settled)


# ── Notices ──

def test_a_correction_owns_the_mistake():
    change = {"provider": "hospital", "added": ["CBC"], "withdrawn": ["CBC", "Chest X-ray"], "letter_sent": True}
    (_, added, _), (_, withdrawn, _) = report_recheck._messages(change)
    assert "your hospital bill" in added
    assert "CBC and Chest X-ray are probably right after all" in withdrawn and "withdraw those items" in withdrawn and "http" not in withdrawn


def test_wellcares_iowa_page_is_named_as_iowas():
    assert "Iowa" in insurer_policies.page_for("Wellcare", None, "TX")["tip"]
    assert "Iowa" not in insurer_policies.page_for("Wellcare", None, "IA")["tip"]


def test_deleting_everything_stops_an_appeal_letter_that_is_not_printed_yet(monkeypatch):
    """Settings says so before you confirm."""
    import device_appeals
    import mail_orders
    stopped = []
    monkeypatch.setattr(mail_orders, "cancel", lambda order: stopped.append(order["id"]) or True)
    appeal_id = device_appeals.create("device-1", {}, source="scan")
    with get_db() as db:
        order = db.execute("INSERT INTO mail_orders (public_id, device_id, appeal_id, kind, status, consent_version, approved_at, amount_cents, letter_text) "
                           "VALUES ('p1', 'device-1', ?, 'appeal', 'printing', 'v1', '2026-12-01', 1499, 'text')", (appeal_id,)).lastrowid
    device_appeals.delete_for_device("device-1")
    assert stopped == [order]


@pytest.mark.parametrize("left, subject", [(0, "Today is the last day to appeal"), (1, "1 day left to appeal"), (9, "9 days left to appeal")])
def test_the_deadline_email_counts_the_days_that_are_really_left(monkeypatch, left, subject):
    from datetime import timedelta

    import web_appeals
    sent = []
    monkeypatch.setattr(web_appeals, "due_emails", lambda today: [({"id": 1, "plan_type": "employer", "printed_deadline": (DAY + timedelta(days=left)).isoformat()}, "deadline_14")])
    monkeypatch.setattr(web_appeals, "_email", lambda case, title, lines, button: sent.append((title, lines)))
    web_appeals.send_due_emails(DAY)
    assert sent[0][0] == subject and "ask your insurer" not in " ".join(sent[0][1])
