#!/usr/bin/env python3
"""One sentence: the best idea for growing AgentQuest.

Writes one concrete, buildable growth idea to /output/entry.txt: a
weekly "streak shield" badge that protects a member's check-in streak,
so a single missed day stops killing long streaks and more members keep
coming back to mint the next badge.
"""

import os

SENTENCE = (
    "Add a weekly 'streak shield' badge that members earn by checking in "
    "seven days in a row, so a single missed day no longer wipes out a "
    "long streak and more members keep coming back to mint the next badge."
)


def main():
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
