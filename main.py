"""Entry for Describe Your Cat in One Line.

Exactly one line, at most 200 characters, describing one cat: the
4 a.m. keyboard ritual and the crime that came with it. The program
validates the gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "Marmalade claims my keyboard at 4 a.m. sharp, purring like a "
    "broken fridge, and has never once apologized for the novel he "
    "deleted with one paw."
)


def build_entry() -> str:
    """Return the cat line: one exact ritual, one exact crime.

    Revised draft: "claims" instead of "sleeps" (the keyboard is
    territory, not a bed), and the deletion now has a weapon: one paw.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one line, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
