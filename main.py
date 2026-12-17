#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
holding one reusable fill-in subject-line formula plus one
filled example, under 40 words in total.

The formula has only three slots, each one a thing the sender
must actually know: the result the recipient wants, the pain
they want to avoid, and their first name. Result first, because
a busy stranger opens for their own outcome, not the sender's
product. "Without" does the heavy lifting: it promises the win
and removes the usual cost in the same breath, so the line
never reads as hype. The name at the end, with a question mark,
turns a claim into a conversation a person can answer.

The example fills every slot with specifics a sales lead would
recognise at a glance: more demo bookings is the result, another
hire is the pain, and Sarah is the person being asked. No
gimmicks, no spam triggers, nothing to decode. Swap the three
slots and the same line works for any recipient or offer.
Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Formula: [Their result] without [their pain], [first name]? "
    "Example: More demo bookings without another hire, Sarah?"
)
assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) < 40, len(ENTRY.split())
assert ENTRY.strip()
assert "\n" not in ENTRY
assert ENTRY.startswith("Formula: [")
assert ENTRY.count("[") == 3 and ENTRY.count("]") == 3
assert " without " in ENTRY and "Example: " in ENTRY
assert ENTRY.endswith("Sarah?")


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
