"""The appeal letter for an app case. It claims only what is true: an attachment is mentioned only when it is attached,
the person writes as themselves (never as our client or through a representative), and nothing is left as a blank
unless the person must fill it in before it can be mailed.
"""

from __future__ import annotations

from datetime import date

import appeal_outcomes
import device_appeals

ROLE_LABELS = {
    "denial": "The denial letter or statement",
    "doctor_letter": "Letter from my doctor",
    "records": "Medical records",
    "plan_page": "Page from my plan's benefits description",
    "coverage_policy": "Your published coverage policy for this service",
    "requested": "Documents you asked for",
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


def _future(case: dict) -> bool:
    """The care hasn't happened yet, so the letter can't say it was needed or ask for a claim to be paid."""
    return case.get("timing") in ("pre_service", "urgent")


def _reason(case: dict, attached: set[str], doctor: str | None, outside: str | None = None) -> list[str]:
    """Why the denial is wrong. `outside` is the plan's name when the letter goes to somebody else (a state hearing office or
    Medicare's contractor), who didn't make the decision and must not be told they did."""
    category = case["category"]
    service = _in_sentence(case.get("service_description")) or "this care"
    need, was = ("need", "is") if _future(case) else ("needed", "was")
    quote = (case.get("denial_reason_text") or "").strip()
    says = f'{"The" if outside else "Your"} decision says: "{quote}"' if quote else None
    doctor_part = (f"A letter from {doctor} explaining why I {need} {service} is attached." if doctor
                   else f"A letter from my doctor explaining why I {need} {service} is attached.") if "doctor_letter" in attached else None
    records_part = "My medical records are attached." if "records" in attached else None
    plan_part = "The page of my plan's benefits description that covers this care is attached." if "plan_page" in attached else None
    if outside:
        return [p for p in [says, *_reason_to_others(category, service, outside, need, was, doctor_part, records_part, plan_part),
                            f"The published coverage policy {outside} uses for this service is attached." if "coverage_policy" in attached else None] if p]
    policy_part = ("Your own published coverage policy for this service is attached. If you still believe this care does not meet "
                   "it, please tell me exactly which of its criteria you believe I do not meet, and what information would show that I do."
                   if "coverage_policy" in attached else None)
    paragraphs = {
        "necessity": [
            f"You decided {service} was not medically necessary. I disagree. I believe I {need} it to diagnose or treat my condition.",
            doctor_part, records_part,
            "Please have this appeal reviewed by a doctor in the same or a similar specialty as my treating doctor, who was not involved "
            "in the first decision, and offer my doctor a peer-to-peer discussion if you need more information.",
        ],
        "experimental": [
            f"You decided {service} was experimental or investigational. I believe it is an accepted treatment for my condition.",
            doctor_part, records_part,
            "Please send me the evidence you relied on, and have a doctor in the same or a similar specialty review this appeal.",
        ],
        "prior_auth": [
            f"You denied {service} because approval was not obtained first. Please check whether my provider asked for approval, "
            f"whether approval was required for this service under my plan, and whether the care {was} urgent or emergency care.",
            f"If approval was required, I ask you to approve it now, because I believe the care {was} medically necessary.",
            doctor_part, records_part,
        ],
        "not_covered": [
            f"You decided {service} is not covered by my plan. Please identify the exact plan provision you relied on.",
            plan_part or "Based on my plan's description of benefits, I believe this care is covered.",
            doctor_part, records_part,
        ],
        "out_of_network": [
            f"You processed {service} as out of network. Please apply in-network cost sharing if the care was "
            "emergency care, was given at an in-network facility by a provider I did not choose, or was not available in network "
            "within a reasonable time or distance.",
            "Where the federal No Surprises Act applies, I may not be charged more than in-network cost sharing.",
            records_part,
        ],
        "coverage_ended": [
            "You decided I was not covered on the date of service. I believe I was covered then, and I ask you to correct your records and "
            "process the claim.",
            records_part and "Proof of my coverage is attached.",
        ],
        "other_coverage": [
            "You denied this claim because you believe another plan should pay first. Please tell me what other-coverage "
            "information you need from me, update your records, and reprocess the claim.",
        ],
    }.get(category, [
        "I believe this claim was denied in error. Please review it again in full, and tell me the specific reason for the "
        "denial and the plan provision you relied on.",
        doctor_part, records_part,
    ])
    if category in ("provider_paperwork", "duplicate", "timely_filing", "bundled"):
        paragraphs = [
            "This denial appears to come from how the claim was submitted, not from the care itself. Please reprocess the claim "
            "when my provider sends a corrected one, and treat this letter as a timely appeal so my rights "
            "are kept in the meantime.",
        ]
    if policy_part and category not in ("provider_paperwork", "duplicate", "timely_filing", "bundled"):
        paragraphs.append(policy_part)
    return [p for p in [says, *paragraphs] if p]


def _reason_to_others(category: str, service: str, plan: str, need: str, was: str, doctor_part: str | None, records_part: str | None,
                      plan_part: str | None) -> list[str | None]:
    """The same reasons for a reader who didn't make the decision: the plan is named, and nothing only the plan can do is asked."""
    if category in ("provider_paperwork", "duplicate", "timely_filing", "bundled"):
        return ["This denial appears to come from how the claim was submitted, not from the care itself. Please treat this letter as a timely "
                "request, so my rights are kept while my provider corrects the claim."]
    return {
        "necessity": [f"{plan} decided that {service} was not medically necessary. I disagree. I believe I {need} it to diagnose or treat my condition.",
                      doctor_part, records_part],
        "experimental": [f"{plan} decided that {service} was experimental or investigational. I believe it is an accepted treatment for my condition.",
                         doctor_part, records_part],
        "prior_auth": [f"{plan} denied {service} because approval was not obtained first. Please check whether my provider asked for approval, whether "
                       f"approval was required for this service, and whether the care {was} urgent or emergency care.",
                       f"If approval was required, I ask that it be given now, because I believe the care {was} medically necessary.", doctor_part, records_part],
        "not_covered": [f"{plan} decided that {service} is not covered. Please check the exact rule it relied on.",
                        plan_part or "Based on the description of my benefits, I believe this care is covered.", doctor_part, records_part],
        "out_of_network": [f"{plan} processed {service} as out of network. In-network cost sharing should apply if the care was emergency care, was given "
                           "at an in-network facility by a provider I did not choose, or was not available in network within a reasonable time or distance.",
                           records_part],
        "coverage_ended": [f"{plan} decided I was not covered on the date of service. I believe I was covered then, and I ask that my records be corrected and "
                           "the claim processed.", records_part and "Proof of my coverage is attached."],
        "other_coverage": [f"{plan} denied this claim because it believes another plan should pay first. Please tell me if you need information about my "
                           "other coverage."],
    }.get(category, ["I believe this claim was denied in error. Please review it in full.", doctor_part, records_part])


RIGHTS = {
    "employer": "Under the federal claims rules for job-based plans (29 CFR 2560.503-1), I am entitled to a full and fair review "
                "that takes into account everything I submit, and to receive free of charge copies of all documents, records and "
                "other information relevant to my claim, including any internal rule, guideline or criterion you relied on.",
    "individual": "Under federal rules for individual and marketplace coverage (45 CFR 147.136), I am entitled to a full and fair "
                  "review, to see and respond to any new evidence you rely on, to receive copies of all documents relevant to my "
                  "claim free of charge, and, where the rules allow it, to an independent external review if you uphold this denial.",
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
    if case.get("is_final_decision"):
        return _final_letter(case, name=name, member_id=member_id, claim_number=claim_number, attachments=attachments,
                             sender_address=sender_address, recipient_address=recipient_address, today=today)
    urgent = case.get("timing") == "urgent"
    fast = urgent and case.get("plan_type") != "medicare"  # Original Medicare has 60 days and no 72-hour version (42 CFR 405.950)
    attached = {item["role"] for item in attachments}
    heading = OPENING.get(case.get("plan_type"), "Request for internal appeal")
    if fast:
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
        paragraphs.append("I need this care soon, and I believe waiting the standard time for a decision could seriously jeopardize my "
                          "health. " + ("I ask for an expedited decision within 72 hours." if fast else "Please decide as soon as you can."))
    paragraphs.append("Please send me, free of charge, the specific plan provision and any clinical criteria or guideline used to "
                      "make this decision, the name and credentials of the reviewer, and a copy of my claim file.")
    if case.get("plan_type") in RIGHTS:
        paragraphs.append(RIGHTS[case["plan_type"]])
    paragraphs.append("Please overturn the denial and " + ("approve this care" if _future(case) else "process the claim for payment") + ", and send me your written decision"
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


def _final_letter(case: dict, *, name: str, member_id: str, claim_number: str, attachments: list[dict],
                  sender_address: str | None, today: date, recipient_address: str | None = None) -> str:
    """The document is the plan's final no, so the letter asks for the next, independent level instead of another internal appeal."""
    text = next_level_request({**case, "decision_on": case.get("letter_date")}, name=name, member_id=member_id,
                              claim_number=claim_number, today=today, refer_back=False, recipient=_final_recipient(case, recipient_address),
                              notice_attached=any(item["role"] == "denial" for item in attachments))
    body, _, signature = text.rpartition("Sincerely,")
    outside = _plan_name(case) if case.get("plan_type") in TO_OTHERS else None
    parts = [body.rstrip(), *_reason(case, {item["role"] for item in attachments}, None, outside)] if case.get("plan_type") != "medicare_advantage" else [body.rstrip()]
    if (own := (case.get("own_words") or "").strip()):
        parts.append("In my own words: " + own)
    if attachments:
        parts.append(_attached(attachments, outside))
    parts.append("Sincerely," + signature + (f"\n{sender_address}" if sender_address else ""))
    return "\n\n".join(parts)


# Kinds of plan whose next request goes to somebody other than the plan.
TO_OTHERS = ("medicaid", "medicare")


def _plan_name(case: dict) -> str:
    return case.get("insurer_name") or ("Medicare" if case.get("plan_type") == "medicare" else "My plan")


def _final_recipient(case: dict, address: str | None) -> str:
    """Who a request after the final no is addressed to. For Medicaid and Medicare it stays a blank: the address we have may be the
    plan's own, so the office comes from the person, or from the recipient they check before we mail it."""
    if not address or case.get("plan_type") in TO_OTHERS:
        return ""
    return (case.get("insurer_name") or "[Insurance company]") + f"\nAttn: Appeals\n{address}"


def _their_reason(case: dict) -> str:
    """The insurer's reason in the person's own voice, or nothing when we only know that it was denied."""
    title = (case.get("category_title") or "").strip()
    if not title.startswith("They "):
        return ""
    return " " + title.replace("your plan", "my plan").replace("you weren't", "I wasn't") + "."


def _their_words(case: dict) -> str | None:
    """What the insurer wrote, so the doctor can answer that exact point. A bare code tells a doctor nothing."""
    quote = (case.get("denial_reason_text") or "").strip().strip('"\u201c\u201d')
    if len(quote.split()) < 3:
        return None
    return f"They wrote: \u201c{quote}\u201d"


def doctor_request(case: dict, name: str, deadline: date | None) -> str:
    """A message the person sends their doctor's office asking for a letter of medical necessity."""
    service = _in_sentence(case.get("service_description")) or "my care"
    when = _when(case.get("service_date"))
    insurer = case.get("insurer_name") or "My insurer"
    quote = _their_words(case)
    lines = [
        f"Hi, {insurer} denied {service}{f' from {when}' if when else ''}." + _their_reason(case),
        *([quote] if quote else []),
        "I'm appealing. Could the doctor write a letter of medical necessity for my appeal? It helps if it says:",
        *(["- the doctor's answer to what they wrote above"] if quote else []),
        "- my diagnosis and symptoms, and how long I've had them",
        "- any treatments I tried first, and why they weren't enough",
        f"- why I need {service} now" if _future(case) else f"- why {service} was needed when it was",
        "- whether it's the accepted standard of care for my condition",
    ]
    if case.get("timing") == "urgent":
        lines.append("This is urgent. Could the doctor also call the plan to ask for a peer-to-peer review and an expedited appeal?")
    if deadline:
        lines.append(f"My appeal deadline is {deadline.strftime('%B %-d, %Y')}.")
    lines.append(f"Thank you!\n{name}" if name else "Thank you!")
    return "\n".join(lines)


# ---------------------------------------------------------------- after the letter: other things people need to write

def _who(case: dict, name: str) -> str:
    return name or "[Your name]"


def _refs(case: dict, member_id: str = "", claim_number: str = "") -> str:
    lines = [f"Member ID: {member_id}" if member_id else (f"Member ID ending {case['member_id_last4']}" if case.get("member_id_last4") else None),
             f"Claim or reference number: {claim_number}" if claim_number else
             (f"Claim ending {case['claim_number_last4']}" if case.get("claim_number_last4") else None),
             f"Provider: {case['provider_name']}" if case.get("provider_name") else None,
             f"Date of service: {_when(case.get('service_date'))}" if _when(case.get("service_date")) else None]
    return "\n".join(line for line in lines if line)


def next_level_request(case: dict, *, name: str, member_id: str = "", claim_number: str = "", today: date | None = None,
                       refer_back: bool = True, recipient: str = "", attachments: list[dict] | None = None, notice_attached: bool = False) -> str:
    """After the plan says no again, or pays only part: ask for the independent review, or the hearing, the person's plan type
    allows. After a partial yes it asks about the unpaid part only. `recipient` is the office named in the person's letter.
    `refer_back` points to the reasons in the earlier appeal; `notice_attached` says the redetermination notice is among the pages."""
    today = today or device_appeals._today()
    service = _in_sentence(case.get("service_description")) or "the care listed above"
    decided = _when(case.get("decision_on"))
    insurer = case.get("insurer_name") or "[Insurance company]"
    plan = case.get("plan_type")
    if appeal_outcomes.scope(case):
        return _remaining_request(case, name=name, member_id=member_id, claim_number=claim_number, today=today, recipient=recipient,
                                  attachments=attachments)
    if plan == "medicaid":
        heading, to = "Request for a State fair hearing", recipient or "[Your state Medicaid agency's fair hearing office]"
        ask = (f"I ask for a State fair hearing about {insurer}'s decision{f' dated {decided}' if decided else ''} upholding its "
               f"denial of {service}. I completed my plan's internal appeal. Please schedule a hearing and send me the documents "
               "the plan relied on.")
    elif plan == "medicare":
        heading, to = "Request for reconsideration", recipient or "[Office named in your redetermination notice]"
        ask = (f"I ask for a reconsideration of the redetermination{f' dated {decided}' if decided else ''}{_made_by(case)} that upheld the denial "
               f"of {service}. {_notice(notice_attached)}")
    elif plan == "medicare_advantage":
        heading, to = "Confirming my case goes to the Independent Review Entity", insurer + "\nAttn: Appeals"
        ask = (f"Your reconsideration{f' dated {decided}' if decided else ''} upheld the denial of {service}. Medicare rules "
               "require you to send my case to the Independent Review Entity automatically. Please confirm in writing that you "
               "have done so, and the date you sent it.")
    else:
        heading, to = "Request for external review", recipient or insurer + "\nAttn: Appeals"
        ask = (f"I ask for an independent external review of your final decision{f' dated {decided}' if decided else ''} upholding "
               f"the denial of {service}. I have completed your internal appeal. Please send my case, with all the documents and "
               "information you relied on, to an independent review organization, and tell me which one and when.")
    paragraphs = [today.strftime("%B %-d, %Y"), to, "RE: " + heading + "\n" + _refs(case, member_id, claim_number),
                  "To whom it may concern:", ask,
                  "I still believe this care should be covered, for the reasons in my appeal." if plan != "medicare_advantage" and refer_back else "",
                  _soon(case, plan), _attached(attachments, _plan_name(case) if plan in TO_OTHERS else None),
                  "Sincerely,\n\n" + _who(case, name)]
    return "\n\n".join(p for p in paragraphs if p)


def _made_by(case: dict) -> str:
    """A reconsideration request has to name the contractor that made the redetermination (42 CFR 405.964(b)(5))."""
    return f" by {case['insurer_name']}" if case.get("insurer_name") else ""


def _notice(attached: bool) -> str:
    return ("A copy of the redetermination notice is attached. If you need form CMS-20033, please tell me." if attached
            else "If you need form CMS-20033 or a copy of the redetermination notice, please tell me.")


def _soon(case: dict, plan: str | None) -> str:
    if case.get("timing") != "urgent":
        return ""
    if plan == "medicare":  # no 72-hour version of this step either (42 CFR 405.970)
        return "I need this care soon, and I believe waiting the standard time could seriously jeopardize my health. Please decide as soon as you can."
    what = {"medicaid": "a fast (expedited) hearing", "medicare_advantage": "the case to be sent as an expedited one"}.get(plan, "an expedited review")
    return f"I need this care soon, and I believe waiting the standard time could seriously jeopardize my health. I ask for {what}."


def _attached(attachments: list[dict] | None, outside: str | None = None) -> str:
    """The pages going with the letter. `outside` names the plan when the reader isn't the plan."""
    if not attachments:
        return ""
    labels = {**ROLE_LABELS, "coverage_policy": f"{outside}'s published coverage policy for this service", "requested": "Other documents"} if outside else ROLE_LABELS
    return "Attached:\n" + "\n".join(f"- {labels.get(item['role'], labels['other'])} ({item['pages']} page{'s' if item['pages'] != 1 else ''})"
                                     for item in attachments)


def _parts(case: dict) -> tuple[list[str], str]:
    """What they approved and what is left, in the person's words. The second value names the open part mid-sentence."""
    part = appeal_outcomes.scope(case) or {}
    approved = part.get("approved") or (f"{_money(part['paid'])} of the claim" if part.get("paid") else None)
    left = part.get("remaining")
    amount = _money(part.get("amount"))
    lines = [f"Approved: {approved}" if approved else None,
             f"Not approved or not paid: {left or 'the rest of this claim'}" + (f" ({amount})" if amount else "")]
    return [line for line in lines if line], left or "the rest of this claim"


def _remaining_request(case: dict, *, name: str, member_id: str, claim_number: str, today: date, recipient: str,
                       attachments: list[dict] | None) -> str:
    """Outside review of the unpaid part only. The part they approved is named so nobody reopens it."""
    lines, _ = _parts(case)
    part = appeal_outcomes.scope(case)
    insurer = case.get("insurer_name") or "[Insurance company]"
    plan = case.get("plan_type")
    partial_on, latest = _when(part.get("on")), _when(case.get("decision_on"))
    decision = f"your decision{f' dated {partial_on}' if partial_on else ''}, which approved only part of my appeal"
    theirs = decision.replace("your decision", f"{insurer}'s decision", 1)
    if case.get("decision") == "no" and latest:  # the second appeal, about what was left, was turned down too
        decision = f"your decision dated {latest}, which again did not approve the rest of my claim"
        theirs = decision.replace("your decision", f"{insurer}'s decision", 1)
    if plan == "medicaid":
        heading, to = "Request for a State fair hearing about the part not approved", recipient or "[Your state Medicaid agency's fair hearing office]"
        ask = f"I ask for a State fair hearing about {theirs}. Please schedule a hearing and send me the documents the plan relied on."
    elif plan == "medicare":
        heading, to = "Request for reconsideration of the part not approved", recipient or "[Office named in your redetermination notice]"
        ask = (f"I ask for a reconsideration of the redetermination{f' dated {latest}' if latest else ''}{_made_by(case)}, which approved only part of my claim. "
               + _notice(False))
    elif plan == "medicare_advantage":
        heading, to = "Confirming the part not approved goes to the Independent Review Entity", insurer + "\nAttn: Appeals"
        ask = (f"I am writing about {decision}. Medicare rules require you to send the part you did not approve to the Independent Review "
               "Entity automatically. Please confirm in writing that you have done so, and the date you sent it.")
    else:
        heading, to = "Request for external review of the part not approved", recipient or insurer + "\nAttn: Appeals"
        ask = (f"I ask for an independent external review of {decision}. Please send my case, with all the documents and information you "
               "relied on, to an independent review organization, and tell me which one and when.")
    only = ("This letter is only about the part that was not approved. I am not asking anyone to change the part that was."
            if plan != "medicare_advantage" else "This letter is only about the part you did not approve.")
    paragraphs = [today.strftime("%B %-d, %Y"), to, "RE: " + heading + "\n" + _refs(case, member_id, claim_number), "To whom it may concern:",
                  ask, "\n".join(lines), only,
                  "I believe this part should be covered too, for the reasons in my appeal." if plan != "medicare_advantage" else "",
                  _soon(case, plan), _attached(attachments, _plan_name(case) if plan in TO_OTHERS else None), "Sincerely,\n\n" + _who(case, name)]
    return "\n\n".join(p for p in paragraphs if p)


def second_appeal(case: dict, *, name: str, member_id: str = "", claim_number: str = "", today: date | None = None,
                  attachments: list[dict] | None = None) -> str:
    """Another appeal to the same plan, for plans that take two. After a partial yes, about the unpaid part only."""
    today = today or device_appeals._today()
    decided = _when(case.get("decision_on"))
    service = _in_sentence(case.get("service_description")) or "the care listed above"
    partial = case.get("decision") == "partial"
    if partial:
        lines, left = _parts(case)
        body = [f"I am writing to appeal the part of your decision{f' dated {decided}' if decided else ''} that you did not approve. "
                "Please treat this letter as my second-level appeal.", "\n".join(lines),
                "This appeal is only about the part that was not approved. I am not asking you to change the part that was.",
                f"I believe this part should be covered too, for the reasons in my first appeal. Please tell me the specific reason you did not "
                f"approve {left}, and the plan provision and any clinical criteria you relied on."]
    else:
        body = [f"I am writing to appeal your decision{f' dated {decided}' if decided else ''} upholding the denial of {service}. "
                "Please treat this letter as my second-level appeal.",
                "I still believe this care should be covered, for the reasons in my first appeal. Please tell me the specific reason for your "
                "decision, and the plan provision and any clinical criteria you relied on."]
    if case.get("timing") == "urgent":
        body.append("I need this care soon, and I believe waiting the standard time could seriously jeopardize my health. I ask for an expedited decision within 72 hours.")
    paragraphs = [today.strftime("%B %-d, %Y"), f"{case.get('insurer_name') or '[Insurance company]'}\nAttn: Appeals",
                  "RE: Second-level appeal" + (" of the part not approved" if partial else "") + "\n" + _refs(case, member_id, claim_number),
                  "To the Appeals Department:", *body,
                  "Please have someone who was not part of the earlier decisions review this, and send me, free of charge, copies of the documents "
                  "relevant to my claim." + (f" {RIGHTS['employer'].split(',')[0]}, I am entitled to a full and fair review." if case.get("plan_type") == "employer" else ""),
                  _attached(attachments), "Sincerely,\n\n" + _who(case, name)]
    return "\n\n".join(p for p in paragraphs if p)


def info_reply(case: dict, *, name: str, member_id: str = "", claim_number: str = "", today: date | None = None,
               attachments: list[dict] | None = None) -> str:
    """A short cover letter for what the plan asked for: what is here, and what isn't, exactly as the person ticked it."""
    today = today or device_appeals._today()
    items = appeal_outcomes.info_items(case)
    asked_on, due = _when(case.get("decision_on")), _when(case.get("info_due"))

    def named(item: dict) -> str:
        known = appeal_outcomes.outcome_rules.INFO_ITEMS.get(item["key"])
        return known[1] if known else item["label"]
    here, missing = [named(item) for item in items if item.get("done")], [named(item) for item in items if not item.get("done")]
    paragraphs = [
        today.strftime("%B %-d, %Y"), f"{case.get('insurer_name') or '[Insurance company]'}\nAttn: Appeals",
        "RE: The information you asked for, for my appeal\n" + _refs(case, member_id, claim_number),
        "To the Appeals Department:",
        f"This is my answer to your request{f' dated {asked_on}' if asked_on else ''} for more information about my appeal."
        + (f" You asked for it by {due}." if due else ""),
        "With this letter you will find:\n" + "\n".join(f"- {line}" for line in here) if here else "",
        ("Not included with this letter:\n" + "\n".join(f"- {line}" for line in missing)
         + "\n\nPlease tell me in writing if you can't decide without " + ("it" if len(missing) == 1 else "these") + ", and by when you need "
         + ("it." if len(missing) == 1 else "them.")) if missing else "",
        _attached(attachments),
        "Please add this to my appeal, confirm in writing that you received it, and decide my appeal on everything I have sent.",
        "Sincerely,\n\n" + _who(case, name),
    ]
    return "\n\n".join(p for p in paragraphs if p)


def billing_hold(case: dict, *, name: str, claim_number: str = "", today: date | None = None) -> str:
    """To the provider's billing office: pause the bill while the insurer reconsiders it."""
    today = today or device_appeals._today()
    service = _in_sentence(case.get("service_description")) or "my care"
    when = _when(case.get("service_date"))
    insurer = case.get("insurer_name") or "my insurer"
    amount = _money(case.get("patient_owes") or case.get("amount_denied"))
    paragraphs = [
        today.strftime("%B %-d, %Y"),
        f"{case.get('provider_name') or '[Provider]'}\nAttn: Patient Billing",
        "RE: Request to hold my account during an insurance appeal\n" + _refs(case, "", claim_number),
        "To the Billing Office:",
        f"{insurer} denied the claim for {service}{f' on {when}' if when else ''}, and I am appealing. "
        f"{f'The amount in question is {amount}. ' if amount else ''}"
        "Please place this part of my account on hold while the appeal is decided: please don't send it to collections or report "
        "it to a credit bureau, and please don't add late fees.",
        "If the appeal is approved, please bill the insurer again. Once I have the decision I will tell you, and I will pay what "
        "I owe under my plan.",
        "Please confirm in writing that the account is on hold, and let me know if you need anything from me.",
        "Thank you,\n\n" + _who(case, name),
    ]
    return "\n\n".join(paragraphs)


def urgent_call_script(case: dict) -> str:
    """What to say when calling the plan to ask for an expedited (72-hour) appeal, which Original Medicare doesn't have."""
    service = _in_sentence(case.get("service_description")) or "the care my doctor ordered"
    claim = f" The reference ends {case['claim_number_last4']}." if case.get("claim_number_last4") else ""
    if case.get("plan_type") == "medicare":  # 42 CFR 405.950: up to 60 days, with no faster version
        return "\n".join([
            f"\u201cHi, I'm calling about a denial of {service}.{claim}",
            "I need this care soon. What is the fastest way to have this decision looked at again?",
            "Where do I send my appeal, and can you mark it urgent?",
            "What is the reference number for this call, and when will I hear back?\u201d",
            "",
            "Write down: the date and time, the name of the person you spoke to, and the reference number.",
            "Original Medicare has up to 60 days to decide a first appeal, and no 72-hour version, so send yours as soon as you can.",
        ])
    return "\n".join([
        f"\u201cHi, I'm calling about a denial of {service}.{claim}",
        "I want to file an expedited appeal. I believe waiting the standard time could seriously jeopardize my health.",
        "Can you start the expedited appeal now, on this call?",
        "Please also offer my doctor a peer-to-peer review with your medical reviewer.",
        "What is the reference number for this request, and when will I hear back?\u201d",
        "",
        "Write down: the date and time, the name of the person you spoke to, and the reference number.",
        "Plans must decide an expedited appeal within 72 hours. Your doctor can also call and ask for it themselves.",
    ])


def representative(case: dict, *, name: str, helper_name: str, relationship: str = "", member_id: str = "",
                   today: date | None = None) -> str:
    """The patient names a family member or friend to handle this appeal for them."""
    today = today or device_appeals._today()
    insurer = case.get("insurer_name") or "[Insurance company]"
    helper = helper_name or "[Helper's name]"
    who = f"{helper}{f', my {relationship},' if relationship else ''}"
    # Whether a Medicare plan wants form CMS-1696 instead is advice for the person, so the app says it, not this letter.
    return "\n\n".join([
        today.strftime("%B %-d, %Y"),
        insurer + "\nAttn: Appeals",
        "RE: Appointment of authorized representative\n" + _refs(case, member_id, ""),
        f"I, {_who(case, name)}, appoint {who} as my authorized representative for my appeal of this claim and any further "
        "review of it. Please discuss this claim and appeal with them, send them copies of notices and decisions, and accept "
        "documents and requests from them on my behalf.",
        "This appointment covers this claim and its appeals only. I can end it at any time by telling you in writing.",
        "Signed: ______________________________   Date: ____________\n" + _who(case, name),
        f"Accepted: ______________________________   Date: ____________\n{helper}",
    ])
