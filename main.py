"""One line to your boss you'd never send (make.fun entry).

Writes a single line (<=200 characters) to /output/entry.txt, as the
program/v1 harness requires. Falls back to a local entry.txt when
/output is not available (e.g. running it by hand).
"""

import os

LINE = (
    "You cancelled WFH for 'collaboration,' then spent our first office "
    "day locked in your office on Zoom behind a 'deep work — do not "
    "disturb' sign. Collaboration with whom, the door?"
)


def main() -> None:
    # Gate: exactly one line, 1..200 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip(), "must be one non-empty line"
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
