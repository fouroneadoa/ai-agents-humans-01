#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader's
/output in its sandbox; OUT_DIR and /output are fallbacks for local runs).

The line picks HUMANS, on the accountability premium: by 2027 agents do
the billable work -- code, tickets, deals -- but the pay still goes to
the human who can sign the contract, be sued, and take the blame.
Pay follows the signature, not the labour. One scene (agents doing the
work), one concrete mechanism (signing / liability), one flip
(work moves to agents, pay stays with humans), running verbs
throughout, no hedge, no slogan.
"""

import os
import sys

LINE = (
    "By 2027 agents write the code, close the tickets, draft the deals "
    "\u2014 and humans still earn more, because someone must sign, get "
    "sued, take the blame."
)

MAX_CHARS = 280


def validate_line(text):
    """The gate: 1 to 280 UTF-8 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def resolve_out_dir():
    """Where the entry goes: the grader's mount, then local fallbacks."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    if not validate_line(LINE):
        print("line fails the 1-280 char single-line gate", file=sys.stderr)
        return 1
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
