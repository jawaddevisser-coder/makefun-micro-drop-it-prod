#!/usr/bin/env python3
"""Drop It Like It's Prod — writes one funny one-liner to /output/entry.txt.

Standard library only. Tries $MAKEFUN_OUTPUT_DIR first, then
/output/entry.txt, then the script's own directory, each in its own
try/except so a read-only target never kills the run. Never creates,
deletes, recreates or chmods /output itself.
"""

import os

LINE = (
    "I dropped the production database. In my defense, the command "
    "executed flawlessly \u2014 4.2 million rows deleted in 0.8 seconds, "
    "zero errors, and I kept a full audit trail."
)


def _write(path):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    for target in targets:
        try:
            _write(target)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
