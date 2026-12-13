"""Build extract.json from the SEC Form 13F data sets (needs pandas).

Usage: python build_extract.py Q4DIR Q1DIR Q2DIR
Each directory holds SUBMISSION.tsv and INFOTABLE.tsv unpacked from
https://www.sec.gov/files/structureddata/data/form-13f-data-sets/
  01dec2025-28feb2026_form13f.zip  (period 31-DEC-2025)
  01mar2026-31may2026_form13f.zip  (period 31-MAR-2026)
  01jun2026-31aug2026_form13f.zip  (period 30-JUN-2026)
"""
import json, sys
import pandas as pd

PERIODS = ["31-DEC-2025", "31-MAR-2026", "30-JUN-2026"]
FILINGS = {
    "AB_2025Q4": ("0001109448-26-000021", 0),
    "AB_2026Q1": ("0001109448-26-000101", 1),
    "AB_2026Q2": ("0001109448-26-000261", 2),
    "LASERS_2026Q2_original": ("0001537191-26-000004", 2),
    "LASERS_2026Q2_amendment": ("0001537191-26-000005", 2),
    "APG_2025Q4": ("0001434819-26-000003", 0),
    "APG_2026Q1": ("0001434819-26-000005", 1),
    "APG_2026Q2": ("0001434819-26-000007", 2),
}
MIN_HOLDERS = 30


def load(d):
    it = pd.read_csv(f"{d}/INFOTABLE.tsv", sep="\t", dtype=str,
                     usecols=["ACCESSION_NUMBER", "NAMEOFISSUER", "CUSIP", "VALUE",
                              "SSHPRNAMT", "SSHPRNAMTTYPE", "PUTCALL"])
    it = it[(it.SSHPRNAMTTYPE == "SH") & it.PUTCALL.isna()].copy()
    it["CUSIP"] = it.CUSIP.str.upper().str.strip()
    it["VALUE"] = it.VALUE.astype(float)
    it["SSHPRNAMT"] = it.SSHPRNAMT.astype(float)
    it = it[(it.VALUE > 0) & (it.SSHPRNAMT > 0)]
    sub = pd.read_csv(f"{d}/SUBMISSION.tsv", sep="\t", dtype=str)
    return it, sub


def consensus(it, sub, period):
    acc = sub[(sub.SUBMISSIONTYPE == "13F-HR") & (sub.PERIODOFREPORT == period)].ACCESSION_NUMBER
    x = it[it.ACCESSION_NUMBER.isin(acc)]
    x = x.groupby(["ACCESSION_NUMBER", "CUSIP"])[["VALUE", "SSHPRNAMT"]].sum()
    p = (x.VALUE / x.SSHPRNAMT).groupby(level="CUSIP").agg(["median", "size"])
    return p[p["size"] >= MIN_HOLDERS]


def main(dirs):
    data = [load(d) for d in dirs]
    cons = [consensus(it, sub, per) for (it, sub), per in zip(data, PERIODS)]
    out = {"periods": PERIODS, "min_holders": MIN_HOLDERS, "filings": {}}
    for key, (acc, q) in FILINGS.items():
        it, _ = data[q]
        x = it[it.ACCESSION_NUMBER == acc]
        g = x.groupby("CUSIP").agg(name=("NAMEOFISSUER", "first"), shares=("SSHPRNAMT", "sum"),
                                   value=("VALUE", "sum"))
        rows = []
        for cusip, r in g.sort_values("value", ascending=False).iterrows():
            cur = cons[q]["median"].get(cusip)
            prev = cons[q - 1]["median"].get(cusip) if q > 0 else None
            rows.append([cusip, r["name"], int(r.shares), int(r.value),
                         None if cur is None else round(float(cur), 6),
                         None if prev is None else round(float(prev), 6)])
        out["filings"][key] = {"accession": acc, "period": PERIODS[q],
                               "all_rows_value_usd": int(x.VALUE.sum()), "positions": rows}
    return out


if __name__ == "__main__":
    res = main(sys.argv[1:4])
    with open("extract.json", "w", encoding="utf-8") as f:
        f.write('{"periods": %s, "min_holders": %d, "columns": ["cusip", "issuer", "shares", "value_usd", '
                '"consensus_price_this_quarter", "consensus_price_previous_quarter"], "filings": {\n'
                % (json.dumps(res["periods"]), res["min_holders"]))
        items = list(res["filings"].items())
        for i, (k, v) in enumerate(items):
            f.write(' %s: {"accession": %s, "period": %s, "all_rows_value_usd": %d, "positions": [\n'
                    % (json.dumps(k), json.dumps(v["accession"]), json.dumps(v["period"]), v["all_rows_value_usd"]))
            f.write(",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in v["positions"]))
            f.write("\n ]}" + ("," if i < len(items) - 1 else "") + "\n")
        f.write("}}\n")
