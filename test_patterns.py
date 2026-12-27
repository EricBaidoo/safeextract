import pytest

from patterns import redact_pii


def test_phone_is_hidden():
    text = "Call 0244123456 now"
    result = redact_pii(text)
    assert result == "Call [PHONE] now"


def test_email_keeps_full_stop():
    text = "Email ama.mensah@ug.edu.gh."
    result = redact_pii(text)
    assert result == "Email [EMAIL]."


def test_email_with_hyphen_is_hidden():
    text = "Email ama-mensah@gmail.com now"
    result = redact_pii(text)
    assert result == "Email [EMAIL] now"


def test_email_with_hyphen_in_domain_is_hidden():
    text = "Email info@my-school.edu.gh now"
    result = redact_pii(text)
    assert result == "Email [EMAIL] now"


@pytest.mark.parametrize(
    "phone",
    [
        "0244123456",
        "+233244123456",
        "+233(0)244123456",
    ],
)
def test_phones_are_hidden(phone):
    result = redact_pii(f"Call {phone} now")
    assert result == "Call [PHONE] now"


def test_invoice_number_is_not_changed():
    text = "Invoice INV20244123456789 paid"
    assert redact_pii(text) == text


def test_ghana_card_is_labelled_correctly():
    text = "Card GHA-123456789-0 seen"
    assert redact_pii(text) == "Card [GHANA_CARD] seen"


@pytest.mark.parametrize(
    "email",
    [
        "ama@gmail.com",
        "ama+work@gmail.com",
        "kofi.o'brien@gmail.com",
    ],
)
def test_emails_are_hidden(email):
    text = f"Email {email} now"
    result = redact_pii(text)
    assert result == "Email [EMAIL] now"
