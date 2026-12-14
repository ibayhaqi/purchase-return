#!/usr/bin/env python3
"""Write the purchase-return entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final after revision: draft 1's "612 perfect photos of an 11-month
# marriage" left the narrator absent, so the confession read as a
# caption. The final adds "I can't bear to open" for the personal
# cost, makes the bank the active taker of the $142 installment, and
# keeps the closing reframe — the bank celebrating the anniversary —
# as the systemic beat the bread-maker rival lacks. Named stake
# ($3,400), concrete money flow ($142/month), consequence that
# outlives the marriage. See docs/kandidat.md for full critique.
ENTRY = "I'd return the $3,400 wedding photographer: 612 perfect photos I can't bear to open, of a marriage that lasted 11 months, and a $142 monthly installment the bank still takes on schedule — it's now the only one celebrating our anniversary."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
