#!/usr/bin/env python3
"""One-line excuse for forgetting a birthday, at most 200 characters.

Five candidates are scored against the judge's brief -- funniest first,
then how human it sounds said out loud, then how fresh the idea is.
A concrete prop (emergency cake, snoozed reminders) beats 'so busy'.
"""
import os

LIMIT = 200

CANDIDATES = [
    # (line, funny, human, original)
    ("I didn't forget your birthday; I remembered it so hard last "
     "Tuesday that my brain filed it under 'already celebrated' — "
     "hence this emergency cake.", 5, 5, 5),
    ("I set three reminders for your birthday, then confidently "
     "snoozed all three like a subscription I meant to cancel.",
     5, 4, 5),
    ("I had your gift in my cart, your card in my drafts, and your "
     "birthday in my heart; unfortunately only one of those sent a "
     "reminder.", 4, 5, 4),
    ("Your birthday is saved in my phone as DO NOT FORGET, which it "
     "now shows me with the smugness of a key witness.", 4, 4, 5),
    ("I remembered at 11:58 and spent the last two minutes choosing "
     "between a heartfelt text and panic, so panic is sending this.",
     4, 5, 3),
]


def pick():
    scored = []
    for line, funny, human, original in CANDIDATES:
        assert 1 <= len(line) < LIMIT, (len(line), line)
        assert "\n" not in line
        scored.append((funny + human + original, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
