"""Offline arithmetic. Supply a directory of original XML files to verify the ranks too."""
import json
import sys
from fractions import Fraction
from pathlib import Path

from build_extract import INPUTS, read_table

data = json.loads(Path(__file__).with_name("extract.json").read_text())
if len(sys.argv) > 1:
    rebuilt = [read_table(Path(sys.argv[1]), *p) for p in INPUTS]
    if data != rebuilt:
        raise ValueError("SEC extract mismatch")
    print("Rebuilt all four tables, including ranks and SHA-256 hashes.")

expected = [
    (6779231, 6071565434, 6047074052, 7, 441),
    (7366851, 6878315250, 3329816652, 5, 593),
    (5240892, 4906694663, 2148765720, 9, 781),
    (5604961, 21590799, 2197144712, 749, 743),
]
for record, check in zip(data, expected, strict=True):
    rows = record["rows"]
    shares = sum(n for _, n, _ in rows)
    filed = sum(v for _, _, v in rows)
    marked = shares * record["close_cents"]
    cap = record["outstanding"] * record["close_cents"]
    before, after = record["higher_filed"] + 1, record["higher_repriced"] + 1
    if (shares, filed, marked, before, after) != check:
        raise ValueError(record["date"])
    # Each reported whole-dollar value defines a price interval.
    low = max(Fraction(2 * v - 1, 2 * n) for _, n, v in rows)
    high = min(Fraction(2 * v + 1, 2 * n) for _, n, v in rows)
    if low >= high:
        raise ValueError("No common price fits the rows")
    if record["date"] == "20260331":
        if not filed > record["microsoft"] > record["amazon"] > marked / 100:
            raise ValueError("March order changed")
    print(f"{record['date']}  {shares:,} shares  filed ${filed:,}  NYSE ${marked/100:,.2f}"
          f"  gap ${(100*filed-marked)/100:,.2f}  filed/cap {100*filed/cap:.3f}  rank {before}->{after}")
