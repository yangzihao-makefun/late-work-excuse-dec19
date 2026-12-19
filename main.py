#!/usr/bin/env python3
"""One-line excuse for being late to work.

Cap is 160 characters, so the excuse must land fast.
Blaming a silent alarm is old; an alarm that organized
labor overnight is fresher, and the deadpan denial at
the front ("I wasn't late") sells the whole absurdity.
"""

import os

LIMIT = 160  # gate cap for this bounty
LINE = (
    "I wasn't late; my alarm clock unionized overnight",
    "and refused to start before nine.",
)


def text():
    line = " ".join(LINE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
