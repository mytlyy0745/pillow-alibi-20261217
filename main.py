#!/usr/bin/env python3
"""Write the entry line for make.fun bounty u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078."""

ENTRY = "Your Honor, check the drool stain: I never left the bed—he punched me flat, pinned me under his head overnight, and hit snooze twice himself."
CAP = 160
MAX_WORDS = 25


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry exceeds word limit"
    text = ENTRY + "\n"
    assert len(text) <= CAP, "entry exceeds character cap"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(ENTRY)
    print(f"{len(text)} characters (including newline), {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
