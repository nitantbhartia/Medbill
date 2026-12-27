"""Reconcile provider bill lines with EOB/payment math."""


def check_eob_reconciliation(extracted_data: dict) -> list[dict]:
    """
    Validate line-level insurance math:
    charged ≈ insurance_paid + insurance_adjustment + patient_responsibility
    """
    findings = []
    for item in extracted_data.get("line_items", []):
        charged = item.get("charged_amount")
        ins_paid = item.get("insurance_paid")
        ins_adj = item.get("insurance_adjustment")
        patient = item.get("patient_responsibility")

        if charged is None:
            continue
        # A part that isn't printed explains the gap: most often it is the insurer's discount. Only all three can disagree.
        if ins_paid is None or ins_adj is None or patient is None:
            continue
        # A per-line patient share the analyzer spread across lines is an estimate, not a bill figure.
        if item.get("_patient_resp_prorated"):
            continue

        total = ins_paid + ins_adj + patient
        diff = round(float(charged) - float(total), 2)
        if abs(diff) <= 1.0:
            continue

        findings.append(
            {
                "type": "eob_mismatch",
                "severity": "medium",
                "line_item": item,
                "potential_savings": max(0.0, diff),
                "message": (
                    f"Your insurance statement and this bill don't add up for '{item.get('description', 'service')}'. "
                    f"The bill charges ${charged:,.2f}, but the statement accounts for ${total:,.2f}."
                ),
                "evidence": {
                    "source": "insurance_reconciliation",
                    "data_date": item.get("date_of_service"),
                    "sample_size": 1,
                    "limitations": "Depends on extracted EOB fields being accurate.",
                },
            }
        )
    return findings
