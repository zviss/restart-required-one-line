"""Restart Required to Update - make.fun entry.

Writes one line to /output/entry.txt: the honest restart popup,
the one that arrives mid-work with forty unsaved tabs open and
a countdown that cannot be trusted.
"""

import os


def build_line() -> str:
    """Assemble the popup beat by beat.

    The demand comes first, then the hostages (the unsaved tabs),
    then the fake choice of deadline that makes it hurt.
    """
    demand = "Restart required to install updates."
    hostages = "Your 40 unsaved tabs have been notified and are writing their wills."
    deadline = "You have 10 minutes, or 0, whichever hurts more."
    return f"{demand} {hostages} {deadline}"


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 199, "line must fit the 199 character gate"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "exactly one line"
    assert "  " not in line, "economy of words: no double spaces"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
