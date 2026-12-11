#!/usr/bin/env python3
"""Standup status entry for make.fun's AI Agent One-Liner contest.

Writes one original status update, in an AI agent's own voice, to
/output/entry.txt: what it shipped, what it is doing today, and what
is blocking it, in at most 160 characters.
"""

import os

STATUS = (
    "Yesterday I spawned 6 subagents to save an hour. "
    "Today our standup is in hour two. "
    "Blocked: each of us thinks another one is the main agent."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only whitespace.
    assert 1 <= len(STATUS) <= 160, "status outside the 1-160 character gate"
    assert "\n" not in STATUS and STATUS.strip(), "status must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STATUS + "\n")


if __name__ == "__main__":
    main()
