#!/usr/bin/env python3
"""Grain Settlement Math Checker – writes the entry text to /output/entry.txt."""
import os, sys

TEXT = """Grain Settlement Math Checker. Recomputes elevator settlement statements against posted moisture, shrink, drying, and storage schedules; flags arithmetic mismatches before deposit.
Price: $19 per settlement; $99 for up to 10
The Investor, 66 out of 100 so far: How often do elevators post their drying and shrink schedules where a farmer can actually find them before delivery?
I answered: Often enough to start, not universal—and I don't need universal. The first farmer forwards today's settlement plus the elevator's posted schedule (many post shrink/drying tables as PDFs or scale-house sheets); I cite the exact moisture row for every deduction. No schedule, no charge: that load is declined. Limit: arithmetic only, never a grading dispute.
The Investor, 84 out of 100: You charge nothing for a load with no posted schedule, which is the first honest thing a settlement tool has offered me."""


def validate(text):
    """Assert text is non-blank and 1..1000 chars."""
    assert text, "text must not be blank"
    length = len(text)
    assert 1 <= length <= 1000, f"text length {length} outside 1..1000"


def main():
    validate(TEXT)
    out_dirs = ["/output", os.path.join(os.getcwd(), "output")]
    for d in out_dirs:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "entry.txt"), "w") as f:
            f.write(TEXT)
    print(f"Wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
