"""Run python3 verify.py next to inputs.json. No external dependencies.

The three tables retain CUSIP, issuer, units, USD value and put/call, in SEC order.
See README.md for the scope of the derived trading-range comparisons.
For a direct cross-check, put the three original SEC information table XML files
in this folder as psp.xml, strs.xml, nps.xml. Sources are listed in inputs.json.
"""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'inputs.json').read_text(encoding='utf-8'), parse_float=Decimal)
totals = {'psp': (1411, 45350428169), 'strs': (3002, 109151838472), 'nps': (553, 158738850567)}


def read_positions(key):
    records = data[key]
    assert (len(records), sum(row[3] for row in records)) == totals[key]
    original = ROOT / (key + '.xml')
    if original.exists():
        xml = ElementTree.parse(original)
        entries = xml.findall('.//{*}infoTable')
        assert len(entries) == len(records)
        for node, record in zip(entries, records):
            assert node.findtext('{*}cusip').strip() == record[0]
            assert int(node.findtext('{*}shrsOrPrnAmt/{*}sshPrnamt')) == record[2]
            assert int(node.findtext('{*}value')) == record[3]
            assert node.findtext('{*}putCall', '').strip().lower() == record[4].lower()
        print(key, 'XML verified')
    positions = {}
    for cusip, name, units, value, option in records:
        if option:
            continue
        assert cusip not in positions and units > 0
        positions[cusip] = (name, units, value)
    return positions


def derive_price(position):
    _, units, value = position
    price = (Decimal(value) / units).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    if units > 100 and abs(units * price - value) <= Decimal('0.50'):
        return price
    return None


psp, cal, nps = map(read_positions, ('psp', 'strs', 'nps'))
common = psp.keys() & cal.keys() & nps.keys()
assert len(common) == 484
rows = []
for code in sorted(common):
    price = derive_price(cal[code])
    if price is None or price != derive_price(nps[code]) or code == 'N97284108':
        continue
    name, units, value = psp[code]
    rows.append((code, name, units, value, price, value - units * price))
rows.sort(key=lambda r: abs(r[5]), reverse=True)
assert len(rows) == 479
net = sum(r[5] for r in rows)
gross = sum(abs(r[5]) for r in rows)
assert net == Decimal('587211377.84') and gross == Decimal('1150967357.78')
print('Positions:', len(rows), 'outside rounding:', sum(abs(r[5]) > Decimal('0.50') for r in rows))
print('Reported:', sum(r[3] for r in rows), 'recalculated:', sum(r[4] * r[2] for r in rows))
print('Net USD:', net, 'absolute deviations USD:', gross)


quotes = json.loads((ROOT / 'market.json').read_text())
days = quotes['days']
records = quotes['by_cusip']
assert len(set(days)) == 93 and days == sorted(days)
first = rows[:20]
second = sorted(rows[20:], key=lambda row: -row[3])[:12]
assert set(records) == {r[0] for r in first + second}
for code, name, units, value, price, delta in first + second:
    history = records[code]
    assert len(history['in_range']) == len(days) and set(history['in_range']) <= {'0', '1'}
    for date, quote in history['quotes'].items():
        low, high, close = map(Decimal, quote)
        assert low <= close <= high
        inside = low * units <= value <= high * units
        assert inside == (history['in_range'][days.index(date)] == '1')
        assert abs(close * units - value) > Decimal('0.50')
        if date == '2026-09-30':
            assert abs(close - price) < Decimal('0.005')

for group in (first, second, first + second):
    scores = {day: sum(int(records[r[0]]['in_range'][i]) for r in group)
              for i, day in enumerate(days)}
    assert [d for d in days if scores[d] == len(group)] == ['2026-10-13']
    print(len(group), 'positions. Inside daily range on Sep 30:', scores['2026-09-30'],
          'on Oct 13:', scores['2026-10-13'], 'net USD:', sum(r[5] for r in group))

code = 'N97284108'
print('Including Nebius, USD:', net + psp[code][2] - psp[code][1] * derive_price(cal[code]))
