#!/usr/bin/env python3
"""Pick the funniest one-line bank text and write it as the entry.

The joke needs a specific late-night purchase, a dollar amount, and a
voice that sounds like the account itself is personally disappointed.
Candidates are scored on those markers, then on how snugly they use
the character budget without going over it.
"""

import os
from pathlib import Path

CAP = 179

CANDIDATES = [
    "Hi, it's your account. At 2:07 A.M. you bought a karaoke machine 'for the house.' The house has filed a noise complaint, and so have I: $89 gone.",
    "Alert: your balance just watched you buy a fog machine at 3 A.M. and would like to know who exactly you plan to disappear from.",
    "This is your savings account. The 2 A.M. inflatable hot tub was not in the budget we agreed on, and neither was the duck float.",
    "Good evening from your checking account: the glow-in-the-dark kayak is bold, especially for someone who fears deep water.",
    "Your account here. That 1 A.M. accordion purchase explains a lot about your neighbours' sudden interest in moving house.",
]

MARKERS = ("account", "A.M.", "$", "house", "complaint", "gone")


def score(line: str) -> tuple:
    """Rank a candidate: over-cap lines lose, marker-rich lines win.

    A precise clock time and an exact price make a bank alert feel
    real, so those markers dominate. Length is only a tie-break:
    enough room for a setup and a payoff, never padding for its own
    sake.
    """
    if len(line) > CAP:
        return (-1, 0, 0)
    hits = sum(1 for marker in MARKERS if marker in line)
    has_clock = any(ch.isdigit() for ch in line)
    return (hits, int(has_clock), len(line))


def pick_best(lines):
    return max(lines, key=score)


def output_path() -> Path:
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    winner = pick_best(CANDIDATES)
    assert len(winner) <= CAP, f"winner is {len(winner)} chars, cap is {CAP}"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(winner, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == winner, "read-back does not match the winning line"
    assert not read_back.endswith("\n"), "entry must not end with a newline"
    print(f"wrote {len(winner)} chars to {target}")
    print(winner)


if __name__ == "__main__":
    main()
