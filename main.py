"""Write one original office-life joke to /output/entry.txt."""

from pathlib import Path

JOKE = (
    "I declined a meeting invite, and it rescheduled itself as "
    "'optional' with my name still presenting."
)


def main() -> None:
    text = JOKE
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert text.endswith("."), "entry must be one sentence ending in a period"
    assert text.count(".") == 1, "entry must be a single sentence"

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(text, encoding="utf-8")

    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
