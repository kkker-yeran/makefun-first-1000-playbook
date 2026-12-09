"""Write the contest entry text to /output/entry.txt."""

from pathlib import Path

ENTRY = "Sell one skill to ten people for $100 each before building anything \u2014 the first $1,000 is proof someone wants it, not a product launch."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
