"""Last Words at One Percent - make.fun entry.

Writes one line to entry.txt in the output directory: the last words a
phone battery at 1% says to its owner before the screen goes black.
Deterministic: every run writes exactly the same bytes.
"""

import os
from pathlib import Path

# The line has to sound like a dying battery talking to its owner, land
# a laugh on first read, and feel painfully true to a real dying phone.
# The cable is the sharpest detail: the battery carried everything -
# photos, messages, maps, alarms - for years, and the one thing asked
# of the owner in return was carrying a cable. It never happened. The
# flat "Goodbye." at the end is what makes it last words rather than a
# complaint: the screen is about to go black mid-grievance.
LINE = (
    "Three years I carried your whole life, and you couldn't carry "
    "one cable. Goodbye."
)


def check_gate(line: str) -> None:
    # The sealed scorer only passes UTF-8 text of 1 to 200 characters
    # that is not only white space, and the brief wants exactly one
    # line. Fail loudly here rather than ship an entry scored 0.
    assert line.strip(), "line is empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"


def output_dir() -> Path:
    # Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_gate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
