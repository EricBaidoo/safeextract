def redact(text: str, secrets: list[str]) -> str:
    """Replace each secret in the text with [HIDDEN]."""
    for secret in secrets:
        text = text.replace(secret, "[HIDDEN]")
    return text


if __name__ == "__main__":
    report = "Kobby Fosu called from 0244123456 about a fire."
    print(redact(report, ["Kobby Fosu", "0244123456"]))
