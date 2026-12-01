#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. Deterministic:
the same single line, byte for byte, on every run.
"""

import os

LINE = (
    # One line, 156 characters: inside the gate's 1-160 range, no trailing
    # newline, so the file holds exactly the excuse and nothing else.
    "At 4:47pm I told the server it was Friday and it believed me: "
    "the database has clocked out, the backups are on holiday, "
    "and the fix is scheduled for Monday."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
