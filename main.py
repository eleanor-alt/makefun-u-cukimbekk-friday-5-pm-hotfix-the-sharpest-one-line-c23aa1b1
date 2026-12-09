#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

The line is fixed in this file: a real commit subject for a production
hotfix, naming what broke (checkout) and that it is fixed (restore),
with the wit drawn from the hour itself -- Friday's 5 PM deploy.
No input is read, no network is used, and the output is deterministic:
exactly one line, one trailing newline, 55 characters of text.
"""

import os

# The commit line: 56 characters, well inside the 1-100 gate.
COMMIT_LINE = "hotfix: restore checkout broken by Friday's 5 PM deploy"


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(COMMIT_LINE + "\n")


if __name__ == "__main__":
    main()
