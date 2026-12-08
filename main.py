"""One line of advice for someone starting over.

Writes the entry text to /output/entry.txt (1-120 chars, one sentence).
The length guard keeps the entry inside the competition's gate.
"""
from pathlib import Path

TEXT = "Put one clean mug on the shelf tonight, so tomorrow starts with something you chose, not something you survived."

assert 1 <= len(TEXT) <= 120, "entry must be 1-120 characters"


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
