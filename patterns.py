import re


def redact_pii(text: str) -> str:
    """Hide personal data in a text."""
    text = re.sub(r"\b0\d{9}\b", "[PHONE]", text)
    text = re.sub(r"\+233(\(0\))?\d{9}\b", "[PHONE]", text)
    text = re.sub(r"[\w.+'-]+@[\w.-]+[\w]", "[EMAIL]", text)
    text = re.sub(r"GHA-\d{9}-\d{1}\b", "[GHANA_CARD]", text)
    return text


if __name__ == "__main__":
    report = (
        "Call 0244123456 or 0501234567. Invoice INV20244123456789. "
        "kobby.fosu@gmail.com or ama.mensah@ug.edu.gh. GHA-123456789-0 "
    )
    print(redact_pii(report))
