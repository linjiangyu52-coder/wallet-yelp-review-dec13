"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired leather wallet, replaced by its owner's phone and demoted
to evidence locker, leaves a two-star Yelp review of the person
who keeps emptying it. Writes the single line to /output/entry.txt.

Gate: UTF-8 text, 1 to 199 characters, not only white space.
"""

import os
import sys

# Two stars: one for the loyalty cards he still makes me carry,
# one because, evidence and all, I have not actually left.
REVIEW = (
    "★★☆☆☆ Replaced by his phone, demoted to evidence locker: "
    "$64 'final sale' jacket at 2 a.m., $9.99/month to store "
    "4,000 screenshots, gym card untouched since February — "
    "yet I'm 'the empty one.'"
)


def check(line: str) -> None:
    """Fail loudly rather than submit a line the gate would refuse."""
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not line.strip():
        raise ValueError("review must not be only white space")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review is {len(line)} characters, cap is 199")
    line.encode("utf-8")  # must be encodable as UTF-8


def main() -> int:
    check(REVIEW)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    print(f"wrote {path}: {len(REVIEW)} chars")
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
