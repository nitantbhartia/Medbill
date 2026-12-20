"""The rules that read a hospital's billing phone and links from its own pages.

Each case mirrors wording seen on real hospital sites (numbers made up). A wrong billing number is worse than none,
so the ambiguous cases must return None."""

import billing_contacts as b


def phone(text: str) -> str | None:
    return b.find_billing_phone(b.parse_page(f"<p>{text}</p>"))


def test_a_plain_billing_line():
    assert phone("Billing questions? Call (402) 555-4512 Monday to Friday.") == "(402) 555-4512"


def test_a_labelled_line_needs_no_call_word():
    assert phone("Patient account questions: (405) 555-2267") == "(405) 555-2267"


def test_a_payments_only_line_gives_way_to_the_questions_line():
    text = "Billing office hours 8 to 4. Phone payments/payment plans: (405) 555-2228 Patient account questions: (405) 555-2267"
    assert phone(text) == "(405) 555-2267"


def test_a_local_and_toll_free_pair_is_one_office():
    assert phone("Contact our billing team. 270-555-1100 or 1-800-555-1581") == "(270) 555-1100"
    assert phone("For financial questions please contact customer service: Local 208-555-2130 Toll-Free 1-866-555-7272") == "(208) 555-2130"


def test_the_pair_repeated_in_the_footer_with_a_fax_still_counts_once():
    text = ("Contact our billing team. 270-555-1100 or 1-800-555-1581. "
            "Billing Office 800 Park Street Bowling Green, KY 42102 (800) 555-1581 (270) 555-1100 (270) 555-1417 Fax")
    assert phone(text) == "(270) 555-1100"


def test_wording_about_paying_your_bill():
    assert phone("Questions about paying your bill? The team is here to help. Call (765) 555-3184") == "(765) 555-3184"
    assert phone("Please contact the number on your bills or call 212-555-3100 with any questions.") == "(212) 555-3100"


def test_a_billing_heading_then_questions_call_us():
    assert phone("Billing & Financing Pay or learn about your bill. Questions? Call us. 866.555.8097") == "(866) 555-8097"


def test_two_different_billing_lines_are_left_for_a_person():
    text = ("Billing questions may call Patient Financial Services: Date of service prior to 02/28/26, call: 800-555-4840 "
            "Date of service after 02/28/26, call: 708-555-7115")
    assert phone(text) is None


def test_a_number_in_another_sentence_is_not_the_billing_line():
    assert phone("We handle billing for all clinics. Our emergency room is open all night. Call 911 or (555) 555-0100.") is None


def link(html: str, pattern):
    return b.find_link(b.parse_page(html), pattern, "https://hospital.example/billing")


def test_a_general_hospital_line_in_the_menu_is_not_the_billing_line():
    assert phone("Patients Pay Your Bill Health Records Phone Directory Contact Us Hospital 775-555-7500") is None
    assert phone("Billing questions? Call the main line: (555) 555-0100") is None


def test_a_policy_page_beats_its_pdf():
    html = '<a href="/fa-summary.pdf">Financial assistance summary</a><a href="/financial-assistance">Financial assistance</a>'
    assert link(html, b.FINANCIAL_LINK_RE) == "https://hospital.example/financial-assistance"
    assert link('<a href="/fa.pdf">Financial assistance</a>', b.FINANCIAL_LINK_RE) == "https://hospital.example/fa.pdf"


def test_link_text_split_over_lines_still_matches():
    assert link('<a href="/pay">PAY MY\n   BILL</a>', b.PAYMENT_LINK_RE) == "https://hospital.example/pay"
    assert link('<a href="/fa">Financial\n Assistance</a>', b.FINANCIAL_LINK_RE) == "https://hospital.example/fa"


def test_more_ways_hospitals_word_bill_pay():
    for text in ("Pay Bill", "Pay As Guest", "Online Bill Payment", "Online Payment Portal", "Pay Your Hospital Bill"):
        assert link(f'<a href="/p">{text}</a>', b.PAYMENT_LINK_RE) == "https://hospital.example/p", text
    assert link('<a href="/p">Patient Portal</a>', b.PAYMENT_LINK_RE) is None


def test_placeholder_links_are_skipped():
    html = '<a href="undefined">Financial assistance</a><a href="/financial-assistance">Financial assistance</a>'
    assert link(html, b.FINANCIAL_LINK_RE) == "https://hospital.example/financial-assistance"
    assert link('<a href="javascript:void(0)">Pay my bill</a>', b.PAYMENT_LINK_RE) is None
