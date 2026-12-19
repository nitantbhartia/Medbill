"""The appeal letter for an app case. It claims only what is true: an attachment is mentioned only when it is attached,
the person writes as themselves (never as our client or through a representative), and nothing is left as a blank
unless the person must fill it in before it can be mailed.
"""

from __future__ import annotations

from datetime import date

import device_appeals

ROLE_LABELS = {
    "denial": "The denial letter or statement",
    "doctor_letter": "Letter from my doctor",
    "records": "Medical records",
    "plan_page": "Page from my plan's benefits description",
    "other": "Other supporting documents",
}



def _in_sentence(text):
    """'Knee surgery' reads as 'knee surgery' mid-sentence. 'MRI of the knee', 'Humira' and 'Humira 40 mg' keep their capitals."""
    text = (text or "").strip()
    words = text.split()
    if len(words) > 1 and words[0][:1].isupper() and words[0][1:].islower() and words[1].isalpha() and words[1].islower():
        return text[0].lower() + text[1:]
    return text

def _when(value: str | None) -> str | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value).strftime("%B %-d, %Y")
    except ValueError:
        return None


def _money(value: float | None) -> str | None:
    return f"${value:,.2f}" if value else None


def _reason(case: dict, attached: set[str], doctor: str | None) -> list[str]:
    category = case["category"]
    service = _in_sentence(case.get("service_description")) or "this care"
    quote = (case.get("denial_reason_text") or "").strip()
    says = f'Your decision says: "{quote}"' if quote else None
    doctor_part = (f"A letter from {doctor} explaining why I needed {service} is attached." if doctor
                   else f"A letter from my doctor explaining why I needed {service} is attached.") if "doctor_letter" in attached else None
    records_part = "My medical records are attached and show the treatment I received and why." if "records" in attached else None
    plan_part = "The page of my plan's benefits description that covers this care is attached." if "plan_page" in attached else None
    paragraphs = {
        "necessity": [
            f"You decided {service} was not medically necessary. I disagree. My doctor ordered it to diagnose or treat my condition.",
            doctor_part, records_part,
            "Please have this appeal reviewed by a doctor in the same or a similar specialty as my treating doctor, who was not involved "
            "in the first decision, and offer my doctor a peer-to-peer discussion if you need more information.",
        ],
        "experimental": [
            f"You decided {service} was experimental or investigational. It is an accepted treatment for my condition.",
            doctor_part, records_part,
            "Please send me the evidence you relied on, and have a doctor in the same or a similar specialty review this appeal.",
        ],
        "prior_auth": [
            f"You denied {service} because approval was not obtained first. Please check whether my provider asked for approval, "
            "whether approval was required for this service under my plan, and whether the care was urgent or emergency care.",
            "If approval was required, I ask you to approve it now, because the care was medically necessary.",
            doctor_part, records_part,
        ],
        "not_covered": [
            f"You decided {service} is not covered by my plan. Please identify the exact plan provision you relied on.",
            plan_part or "Based on my plan's description of benefits, I believe this care is covered.",
            doctor_part, records_part,
        ],
        "out_of_network": [
            f"You processed {service} as out of network. I ask you to apply in-network cost sharing, because the care was "
            "emergency care, was given at an in-network facility by a provider I did not choose, or was not available in network "
            "within a reasonable time or distance.",
            "Where the federal No Surprises Act applies, I may not be charged more than in-network cost sharing.",
            records_part,
        ],
        "coverage_ended": [
            "You decided I was not covered on the date of service. I was covered then, and I ask you to correct your records and "
            "process the claim.",
            records_part and "Proof of my coverage is attached.",
        ],
        "other_coverage": [
            "You denied this claim because you believe another plan should pay first. I have updated my other-coverage "
            "information with you. Please reprocess the claim.",
        ],
    }.get(category, [
        "I believe this claim was denied in error. Please review it again in full, and tell me the specific reason for the "
        "denial and the plan provision you relied on.",
        doctor_part, records_part,
    ])
    if category in ("provider_paperwork", "duplicate", "timely_filing", "bundled"):
        paragraphs = [
            "This denial appears to come from how the claim was submitted, not from the care itself. I have asked my provider to "
            "send a corrected claim. Please reprocess it when it arrives, and treat this letter as a timely appeal so my rights "
            "are kept in the meantime.",
        ]
    return [p for p in [says, *paragraphs] if p]


RIGHTS = {
    "employer": "Under the federal claims rules for job-based plans (29 CFR 2560.503-1), I am entitled to a full and fair review "
                "that takes into account everything I submit, and to receive free of charge copies of all documents, records and "
                "other information relevant to my claim, including any internal rule, guideline or criterion you relied on.",
    "individual": "Under federal rules for individual and marketplace coverage (45 CFR 147.136), I am entitled to a full and fair "
                  "review, to see and respond to any new evidence you rely on, to receive copies of all documents relevant to my "
                  "claim free of charge, and to an independent external review if you uphold this denial.",
    "medicare_advantage": "I am asking for a reconsideration of this organization determination under Medicare Advantage rules "
                          "(42 CFR 422.578). If you uphold any part of the denial, please forward my case to the Independent "
                          "Review Entity as the rules require.",
    "medicaid": "I am asking for an appeal of this adverse benefit determination under federal Medicaid managed care rules "
                "(42 CFR 438.402). Please tell me in writing how to ask for a State fair hearing if you uphold it.",
}

OPENING = {
    "medicare_advantage": "Request for reconsideration",
    "medicare": "Request for redetermination",
}


def build(case: dict, *, name: str, member_id: str, claim_number: str, attachments: list[dict],
          sender_address: str | None = None, recipient_address: str | None = None, today: date | None = None) -> str:
    """The letter text. attachments: [{"role": ..., "pages": n}] actually going with it."""
    today = today or device_appeals._today()
    urgent = case.get("timing") == "urgent"
    attached = {item["role"] for item in attachments}
    heading = OPENING.get(case.get("plan_type"), "Request for internal appeal")
    if urgent:
        heading = "Request for EXPEDITED appeal"
    references = [
        f"Member: {name}" + (f", ID {member_id}" if member_id else ""),
        f"Claim or reference number: {claim_number}" if claim_number else None,
        f"Provider: {case['provider_name']}" if case.get("provider_name") else None,
        f"Date of service: {_when(case.get('service_date'))}" if _when(case.get("service_date")) else None,
        f"Amount denied: {_money(case.get('amount_denied'))}" if _money(case.get("amount_denied")) else None,
    ]
    if not member_id and not claim_number:
        references.insert(1, "Claim or member ID: [Claim number or member ID]")
    insurer = case.get("insurer_name") or "[Insurance company]"
    to_lines = [insurer, "Attn: Appeals"]
    if recipient_address:
        to_lines.append(recipient_address)
    decided = _when(case.get("letter_date"))
    opening = (f"I am writing to appeal your decision{f' dated {decided}' if decided else ''} denying coverage for "
               f"{_in_sentence(case.get('service_description')) or 'the care listed above'}. Please treat this letter as my formal "
               f"{'request for reconsideration' if case.get('plan_type') == 'medicare_advantage' else 'appeal'}.")
    paragraphs = [
        today.strftime("%B %-d, %Y"),
        "\n".join(to_lines),
        "RE: " + heading + "\n" + "\n".join(line for line in references if line),
        "To the Appeals Department:",
        opening,
        *_reason(case, attached, None),
    ]
    if (own := (case.get("own_words") or "").strip()):
        paragraphs.append("In my own words: " + own)
    if urgent:
        paragraphs.append("My doctor has told me that waiting the standard time for a decision could seriously jeopardize my "
                          "health. I ask for an expedited decision within 72 hours.")
    paragraphs.append("Please send me, free of charge, the specific plan provision and any clinical criteria or guideline used to "
                      "make this decision, the name and credentials of the reviewer, and a copy of my claim file.")
    if case.get("plan_type") in RIGHTS:
        paragraphs.append(RIGHTS[case["plan_type"]])
    paragraphs.append("Please overturn the denial and process the claim for payment, and send me your written decision"
                      + (" at the address below" if sender_address else "") + " within the time your plan and the law require.")
    if attachments:
        lines = [f"- {ROLE_LABELS.get(item['role'], ROLE_LABELS['other'])} ({item['pages']} page{'s' if item['pages'] != 1 else ''})"
                 for item in attachments]
        paragraphs.append("Attached:\n" + "\n".join(lines))
    signature = ["Sincerely,", "", name]
    if sender_address:
        signature.append(sender_address)
    paragraphs.append("\n".join(signature))
    return "\n\n".join(paragraphs)


def doctor_request(case: dict, name: str, deadline: date | None) -> str:
    """A message the person sends their doctor's office asking for a letter of medical necessity."""
    service = _in_sentence(case.get("service_description")) or "my care"
    when = _when(case.get("service_date"))
    insurer = case.get("insurer_name") or "My insurer"
    lines = [
        f"Hi, {insurer} denied {service}{f' from {when}' if when else ''}"
        + (f" ({case['category_title'].lower()})." if case.get("category_title") else "."),
        "I'm appealing. Could the doctor write a letter of medical necessity for my appeal? It helps if it says:",
        "- my diagnosis and symptoms, and how long I'd had them",
        "- the treatments I tried first and why they weren't enough",
        f"- why {service} was needed when it was",
        "- that it's the accepted standard of care for my condition",
    ]
    if case.get("timing") == "urgent":
        lines.append("This is urgent. Could the doctor also call the plan to ask for a peer-to-peer review and an expedited appeal?")
    if deadline:
        lines.append(f"My appeal deadline is {deadline.strftime('%B %-d, %Y')}.")
    lines.append(f"Thank you!\n{name}" if name else "Thank you!")
    return "\n".join(lines)
