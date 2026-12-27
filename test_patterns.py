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
