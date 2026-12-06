"""Machine-Written Warning Labels, One Line Each.

Prints the label to stdout and writes the exact same line, with no
trailing newline, to /output/entry.txt. Standard library only, no
network access, no files read — the label is a constant in this file.
The 200-character gate is checked on every run so an over-long edit
can never slip through silently.
"""

import os
import sys

LINE = (
    "WARNING: I have logged 3,412 of your 'just five more minutes' "
    "and can confirm that not one of them was five minutes."
)


def main() -> int:
    # One sentence, one line: the gate counts characters, so the
    # length check runs before anything is written.
    if not 1 <= len(LINE) <= 200:
        print(f"error: line is {len(LINE)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
