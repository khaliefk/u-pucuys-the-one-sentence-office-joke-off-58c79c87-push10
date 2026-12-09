"""Emit the one-sentence office joke for the make.fun gate."""

from pathlib import Path

# The joke is kept as two halves so the setup and the turn stay readable
# side by side; joined they form the single submitted sentence.
SETUP = "I declined a meeting invite, and it rescheduled itself as 'optional'"
TURN = "with my name still presenting."


def build_entry() -> str:
    return f"{SETUP} {TURN}"


def check_entry(text: str) -> None:
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry spans lines"
    endings = [ch for ch in text if ch in ".!?"]
    assert len(endings) == 1 and text[-1] in ".!?", "entry is not one sentence"
    # The gate reads the file as UTF-8, so prove the text survives a
    # strict encode/decode round trip and carries no control bytes.
    raw = text.encode("utf-8", errors="strict")
    assert raw.decode("utf-8", errors="strict") == text, "UTF-8 round trip failed"
    assert all(byte >= 0x20 for byte in raw), "entry contains control bytes"


def destination() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
    except OSError:
        return Path("entry.txt")
    return primary / "entry.txt"


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    target = destination()
    target.write_text(entry, encoding="utf-8")
    # Read the bytes back so a short or mangled write fails here,
    # not at the gate.
    assert target.read_bytes() == entry.encode("utf-8"), "written bytes differ"
    print(f"wrote {len(entry)} chars to {target}")


if __name__ == "__main__":
    main()
