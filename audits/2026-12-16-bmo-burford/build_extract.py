"""Rebuild the compact public record from four local SEC information tables."""
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

# Date, accession suffix, unadjusted NYSE close in cents, ordinary shares outstanding
INPUTS = [
    ("20251231", "035", 892, 218897440),
    ("20260331", "078", 452, 219069315),
    ("20260630", "090", 410, 219584503),
    ("20260930", "111", 392, 219595601),
]


def read_table(folder, day, suffix, close, outstanding):
    name = f"MajorUS13FBMO{day}.xml"
    raw = (folder / name).read_bytes()
    url = f"https://www.sec.gov/Archives/edgar/data/927971/000092797126000{suffix}/{name}"
    values = Counter()
    lines = []
    for idx, row in enumerate(ET.fromstring(raw), 1):
        if row.findtext(".//{*}sshPrnamtType") != "SH" or row.findtext("{*}putCall"):
            continue
        security = row.findtext("{*}cusip")
        value = int(row.findtext("{*}value"))
        values[security] += value
        if security == "G17977110":
            if row.findtext("{*}titleOfClass") != "ORD SHS":
                raise ValueError("Unexpected share class")
            lines.append([idx, int(row.findtext(".//{*}sshPrnamt")), value])
    reported = values.pop("G17977110")
    shares = sum(line[1] for line in lines)
    if not lines or not shares:
        raise ValueError("Missing Burford shares")
    return dict(
        date=day, source=url, sha256=hashlib.sha256(raw).hexdigest(),
        close_cents=close, outstanding=outstanding, rows=lines,
        microsoft=values["594918104"], amazon=values["023135106"],
        other_securities=len(values),
        higher_filed=sum(v > reported for v in values.values()),
        higher_repriced=sum(v * 100 > shares * close for v in values.values()),
    )


if __name__ == "__main__":
    print(json.dumps([read_table(Path(sys.argv[1]), *p) for p in INPUTS], indent=2))
