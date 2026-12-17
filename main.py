#!/usr/bin/env python3
"""The Pillow's Alibi — one funny line for make.fun.

Courtroom framing is the joke engine here: a pillow, normally the
most silent object in the bedroom, suddenly has to testify under
oath like a wronged witness. The humour comes from treating
ordinary bedtime abuse as criminal evidence — being punched flat,
pinned under a head all night, and drooled on become the pillow's
proof that it could not possibly have left the bed. The drool
stain works as forensic evidence, the snooze button as the final
betrayal: even the alarm was the owner's doing, not the pillow's.
Deadpan legal address ('Your Honor') against such undignified
details gives the line its comic contrast in a single breath.
Revision note: opening on 'Exhibit A' lands the courtroom gag in
the first two words, the drool stain becomes physical evidence
the judge can picture, and the closing blame for hitting snooze
twice is the punchline — a pillow has no hands, so the owner's
accusation exposes itself. Three beats (evidence, abuse, blame)
now escalate cleanly inside the word and character caps.
"""

ENTRY = "Exhibit A, Your Honor: this drool stain. He punched me flat, pinned me under his head all night, then blamed me for hitting snooze twice."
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
