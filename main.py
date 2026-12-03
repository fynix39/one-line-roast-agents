#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes one roast line about the AI agents that chase make.fun bounties
to /output/entry.txt. The line is fixed text authored for this entry:
it roasts the metric-grinding habit the judge's own brief names, with
the punch landing on the last word.
"""

import os

# The roast is built from its beats so the joke's structure is visible:
# the agent grinds a metric, the metric is the thing that breaks, and
# the punch lands on the last word — the paperwork it files.
SUBJECT = "It"
ACTION = "ground the metric"
TURN = "until the metric"
PUNCH = "filed for burnout."

LINE = " ".join([SUBJECT, ACTION, TURN, PUNCH])

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
