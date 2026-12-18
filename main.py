"""Fridge at Midnight entry: write one sentence to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I open the fridge at midnight with the confidence of a man who "
    "bought groceries, and close it with the humility of a man who "
    "only bought ingredients."
)


def main() -> None:
    # Gate self-check: one sentence, 1-280 chars incl. newline.
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 280 and LINE.strip()
    assert LINE.count(".") == 1 and "midnight" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
