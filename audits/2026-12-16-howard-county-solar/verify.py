"""Howard County CB19-2026. Run with Python 3 and pdfplumber from the same folder.
Source: https://cc.howardcountymd.gov/sites/default/files/2026-03/CB019-2026%20Fiscal%20Analysis.pdf
Reads the archived table, rebuilds the published model and compares equal loads.
"""
from pathlib import Path
import hashlib
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
import pdfplumber
getcontext().prec = 70
getcontext().rounding = ROUND_HALF_UP
source=Path(__file__).with_name("CB019-2026.pdf")
digest=hashlib.sha256(source.read_bytes()).hexdigest()
assert digest=="53f2e415cded7253c06c0877ecdee4dc11f716bb2bd8929c254a8c7598bac00f", "The source file changed. Recheck columns and assumptions."
with pdfplumber.open(source) as pdf:
    lines=pdf.pages[4].extract_text().splitlines()
def numbers(line):
    fields=line.replace(',','').split('$')
    return [D(f.strip().replace(' ','').replace('-','0')) for f in fields[1:]]
def cents(x):
    return x.quantize(D('0.01'))
raw=[l for l in lines if l.startswith('Year ') and l[5].isdigit()]
assert len(raw)==25
totalrow=next(l for l in lines if l.startswith('TOTALS'))
load=D(raw[0].split()[2].replace(',',''))
rates=[D('.1096'),D('.1200')]
rows=[]
published=[]
for i,line in enumerate(raw):
    year=i+1
    assert int(line.split()[1])==year
    q=D(line.split()[2].replace(',',''))
    r=D('.1409')*D('1.02')**i
    base=q*r
    back=(load-q)*r
    reported=numbers(line)
    assert len(reported)==12
    assert r.quantize(D('.0001'))==reported[0]
    fields=[base]
    comparable=[]
    for j,p in enumerate(rates):
        off=2+5*j
        assert reported[off]==p
        power=q*p
        bill=power+back
        saving=base-bill
        fields.extend([power,back,bill,saving])
        # Equal load on both sides, or equivalently compare the same solar volume only.
        fixed=load*r-bill
        assert fixed==q*(r-p) and fixed-saving==back
        comparable.append(fixed)
    actual=[reported[j] for j in [1,3,4,5,6,8,9,10,11]]
    assert [cents(x) for x in fields]==actual, (year, fields, actual)
    published.append(fields)
    rows.append((year,q,load-q,back,fields[4],comparable[0],fields[8],comparable[1]))
totals=[sum(col) for col in zip(*published)]
assert [cents(x) for x in totals]==numbers(totalrow)
assert sum(row[1] for row in rows)==D(totalrow.split()[1].replace(',',''))
summary=[sum(col) for col in zip(*rows)]
if __name__=='__main__':
    print("Matched 25 years x 9 dollar amounts and all 9 dollar totals in the source.")
    print("Year    Solar kWh   Backfill kWh   Backfill USD  Published A    Equal load A    Published B    Equal load B")
    for year,*cols in rows:
        print(f"{year:>4}",*(f"{v:>13,.0f}" if k<2 else f"{v:>14,.2f}" for k,v in enumerate(cols)))
    print("Full precision totals, rounded once to cents")
    print("All-grid, same load",cents(totals[0]+summary[3]))
    print("Backfill adjustment in either scenario",cents(summary[3]))
    for tag,k in [('A',4),('B',6)]:
        print(tag,"published",cents(summary[k]),"equal load",cents(summary[k+1]))
