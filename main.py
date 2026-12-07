#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os

LINE = "Your agent promised AGI by Friday, then filed 47 tickets asking a human to do its job for it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
