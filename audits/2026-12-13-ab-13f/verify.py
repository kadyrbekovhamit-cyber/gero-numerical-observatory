"""Offline check of AllianceBernstein, Louisiana SERS and APG Form 13F prices.

Standard library only. Reads extract.json (built by build_extract.py from the
SEC Form 13F data sets). A position "matches" a consensus price when its
implied price (value / shares) is within 0.2% of the median implied price
reported by all 13F-HR filers holding that CUSIP (at least 30 of them).
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 0.002
ECB_USD_PER_EUR = {"31-DEC-2025": 1.1750, "31-MAR-2026": 1.1498, "30-JUN-2026": 1.1394}

d = json.load(open(os.path.join(HERE, "extract.json"), encoding="utf-8"))
F = d["filings"]


def near(a, b):
    return b is not None and abs(math.log(a / b)) < TOL


def price_test(key):
    rows = F[key]["positions"]
    both = [r for r in rows if r[4] is not None and r[5] is not None]
    cur = [r for r in both if near(r[3] / r[2], r[4])]
    prev = [r for r in both if near(r[3] / r[2], r[5])]
    val = sum(r[3] for r in both)
    return both, len(cur) / len(both), len(prev) / len(both), sum(r[3] for r in prev) / val


def deviation(key):
    rows = [r for r in F[key]["positions"] if r[4] is not None]
    rep = sum(r[3] for r in rows)
    fair = sum(r[2] * r[4] for r in rows)
    absdev = sum(abs(r[3] - r[2] * r[4]) for r in rows)
    return len(rows), rep, fair, rep - fair, absdev


print("Share of positions priced at this quarter's vs the previous quarter's consensus")
for key in ["AB_2026Q1", "AB_2026Q2", "LASERS_2026Q2_original", "LASERS_2026Q2_amendment"]:
    both, c, p, pv = price_test(key)
    print(f"  {key:26s} n={len(both):5d}  this quarter {c:6.1%}  previous quarter {p:6.1%}  (by value {pv:6.1%})")
both, c, p, pv = price_test("AB_2026Q2")
assert p > 0.98 and c < 0.05, "AB June 2026 filing should carry March prices"
both, c, p, pv = price_test("AB_2026Q1")
assert p > 0.98 and c < 0.05, "AB March 2026 filing should carry December prices"
both, c, p, pv = price_test("LASERS_2026Q2_amendment")
assert c > 0.98, "Louisiana SERS amendment should carry June prices"

ctrl = [r for r in F["AB_2025Q4"]["positions"] if r[4] is not None]
share = sum(near(r[3] / r[2], r[4]) for r in ctrl) / len(ctrl)
print(f"  {'AB_2025Q4 (control)':26s} n={len(ctrl):5d}  this quarter {share:6.1%}")
assert share > 0.98

print("\nReported value versus shares x this quarter's consensus price (USD)")
for key in ["AB_2026Q1", "AB_2026Q2"]:
    n, rep, fair, net, absdev = deviation(key)
    print(f"  {key}: n={n}  reported {rep/1e9:,.2f}bn  at consensus {fair/1e9:,.2f}bn  "
          f"net {net/1e9:+,.2f}bn  sum of absolute differences {absdev/1e9:,.2f}bn")

print("\nLargest absolute differences, AB June 2026 filing")
rows = [r for r in F["AB_2026Q2"]["positions"] if r[4] is not None]
rows.sort(key=lambda r: -abs(r[3] - r[2] * r[4]))
for r in rows[:8]:
    print(f"  {r[1][:28]:28s} {r[2]:>13,d} sh  reported {r[3]/1e6:>9,.1f}m  implied ${r[3]/r[2]:>9,.2f}"
          f"  Jun-30 ${r[4]:>9,.2f}  Mar-31 ${r[5]:>9,.2f}  at Jun-30 {r[2]*r[4]/1e6:>9,.1f}m")
for cusip, name in [("482480100", "KLA"), ("09857L108", "Booking")]:
    r = next(r for r in F["AB_2026Q2"]["positions"] if r[0] == cusip)
    assert near(r[3] / r[2], r[5]), name

print("\nAPG Asset Management: reported price / consensus price, and 1 / ECB USD-per-EUR rate")
for key in ["APG_2025Q4", "APG_2026Q1", "APG_2026Q2"]:
    rows = [r for r in F[key]["positions"] if r[4] is not None]
    ratios = sorted(r[3] / r[2] / r[4] for r in rows)
    med = ratios[len(ratios) // 2]
    within = sum(abs(x / med - 1) < 0.003 for x in ratios) / len(ratios)
    rep = sum(r[3] for r in rows); fair = sum(r[2] * r[4] for r in rows)
    ecb = 1 / ECB_USD_PER_EUR[F[key]["period"]]
    print(f"  {key}: n={len(rows)}  median ratio {med:.4f}  ({within:.1%} within 0.3%)  1/ECB {ecb:.4f}  "
          f"reported {rep/1e9:.2f}bn  at consensus {fair/1e9:.2f}bn  gap {(rep-fair)/1e9:+.2f}bn")
    assert within > 0.97 and abs(med / ecb - 1) < 0.005
print("\nAll assertions passed.")
