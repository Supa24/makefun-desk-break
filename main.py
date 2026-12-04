#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes a seven-day desk-break plan for office workers to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

Each day is one gentle routine of five minutes or less, done at a desk
with no equipment: exact moves with hold/repeat durations and a time
of day, covering stretches, eye rest, posture work and a breathing
reset. Every movement is slow, seated or standing at the desk, with
no strain, no risky positions and nothing needing supervision.
"""

import os
import sys

PLAN = """Seven-Day Desk-Break Plan: 5 min a day, no equipment.

Day 1 Mon 10:30 — Neck & shoulders: 10 shoulder rolls each way; ear to shoulder, 15s a side; 10 chin tucks (3s each); 3 breaths, in 4s out 6s.
Day 2 Tue 11:00 — Eyes & posture: look 20ft away 20s, x3; 10 blinks; sit tall, shoulders back 10s x3; 4 breaths.
Day 3 Wed 14:00 — Chest & upper back: hands clasped behind back, lift, 10s x3; 10 blade squeezes (5s each); 5 neck turns each way; 3 breaths.
Day 4 Thu 10:30 — Wrists & hands: 10 wrist circles each way per hand; 5 finger spreads (5s); shake hands loose 10s; stand, reach up 10s; 3 breaths.
Day 5 Fri 15:00 — Lower back & hips: seated twist left 10s, right 10s, x2; 5 knee lifts each leg; 5 side bends each side; 4 breaths.
Day 6 Sat morning — Favourite-moves reset: 1 min each of favourite Days 1-3 moves, then 1 min breathing (in 4s, out 6s).
Day 7 Sun evening — Breathing reset: sit tall, shoulders down; breathe in 4s, out 6s, 2 min; 5 neck rolls each way; 10 shoulder rolls."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PLAN.strip() + "\n"
    if not (1 <= len(text.strip()) <= 1000):
        print(f"entry too long/short: {len(text.strip())} chars", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
