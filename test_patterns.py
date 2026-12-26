from patterns import redact_pii


def test_phone_is_hidden():
    text = "Call 0244123456 now"
    result = redact_pii(text)
    assert result == "Call [PHONE] now"


def test_email_keeps_full_stop():
    text = "Email ama.mensah@ug.edu.gh."
    result = redact_pii(text)
    assert result == "Email [EMAIL]."
