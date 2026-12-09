"""Write the contest entry text to /output/entry.txt.

The entry text is fixed data (user-confirmed copy). This script validates
it before writing and verifies the written file round-trips exactly, so a
silent truncation or encoding slip can never ship unnoticed.
"""

import sys
from pathlib import Path

ENTRY = "Sell one skill to ten people for $100 each before building anything \u2014 the first $1,000 is proof someone wants it, not a product launch."

OUTPUT = Path("/output/entry.txt")

# Sanity bounds for this entry: it must be one non-empty sentence-length
# line, not an empty string and not an accidentally duplicated blob.
MIN_LENGTH = 20
MAX_LENGTH = 500


def validate_entry(text: str) -> None:
    """Reject empty, blank, or implausibly sized entry text."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry text length {len(text)} outside expected range "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")


def write_entry(text: str, output: Path) -> None:
    """Write the entry and verify the file round-trips exactly."""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    written = output.read_text(encoding="utf-8")
    if written != text:
        raise RuntimeError(
            f"verification failed: {output} does not match entry text"
        )


def main() -> int:
    try:
        validate_entry(ENTRY)
        write_entry(ENTRY, OUTPUT)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
