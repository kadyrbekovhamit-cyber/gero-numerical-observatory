# AllianceBernstein’s March and June 2026 Form 13F reports carry the previous quarter’s prices

GERO Numerical Observatory · 13 December 2026 · Independent research with AI assistance

[SEC Form 13F data sets](https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets) · [Form 13F instructions](https://www.sec.gov/about/forms/form13f.pdf) · [AllianceBernstein filings in EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001109448&type=13F&dateb=&owner=include&count=40)

## What we found

AllianceBernstein L.P. (CIK 1109448) values its holdings at the wrong date in two consecutive Form 13F reports.

| Report | Accession | Positions at this quarter’s price | Positions at the previous quarter’s price |
|---|---|---:|---:|
| 31 Dec 2025 (control) | 0001109448-26-000021 | 99.9% | |
| 31 Mar 2026 | [0001109448-26-000101](https://www.sec.gov/Archives/edgar/data/1109448/000110944826000101/) | 1.3% | 99.6% (31 Dec 2025 prices) |
| 30 Jun 2026 | [0001109448-26-000261](https://www.sec.gov/Archives/edgar/data/1109448/000110944826000261/) | 2.1% | 98.7% (31 Mar 2026 prices) |
| 30 Sep 2026 (control) | 0001109448-26-000342 | correct (Microsoft $512.87) | |

Valued at the consensus price for the report date, the matched positions change as follows.

| Report | Reported | At report-date prices | Net | Sum of absolute differences |
|---|---:|---:|---:|---:|
| 31 Mar 2026 | $305.35bn | $290.93bn | **+$14.43bn** | $38.41bn |
| 30 Jun 2026 | $298.71bn | $322.55bn | **−$23.84bn** | $72.07bn |

The largest single errors come from stock splits during the second quarter. Post-split share counts were multiplied by pre-split March prices.

* **KLA** (10-for-1 split): 7,470,622 shares × $1,472.41 = **$11.00bn** reported. At the June 30 price of $301.71 the position is about $2.25bn.
* **Booking Holdings** (25-for-1 split): 1,843,531 shares × $4,210.32 = **$7.76bn** reported. At $178.24 it is about $329m, 24 times less.

Split ratios are read from the same data: across 1,928 KLA holders and 1,695 Booking holders, the median change in share count from March to June is 10.0 and 25.0.

## A control case: Louisiana SERS corrected the same error within a day

Louisiana State Employees’ Retirement System filed its June 2026 report on 20 July ([0001537191-26-000004](https://www.sec.gov/Archives/edgar/data/1537191/000153719126000004/)). Every one of its 1,499 matched positions carried 31 March prices. On 21 July it filed a 13F-HR/A marked as a restatement ([0001537191-26-000005](https://www.sec.gov/Archives/edgar/data/1537191/000153719126000005/)), with 100% of positions at 30 June prices. As of 13 December 2026, EDGAR shows no amendment from AllianceBernstein for March or June.

## A second case: APG Asset Management reports in euros

APG Asset Management N.V. (CIK 1434819), which manages the Dutch ABP pension fund, reports market values that are a single constant fraction of the US dollar value. The fraction matches the euro exchange rate on the report date to within half a percent.

| Report | Positions | Reported / consensus price (median) | 1 / ECB USD per EUR | Reported | At consensus | Gap |
|---|---:|---:|---:|---:|---:|---:|
| 31 Dec 2025 | 540 | 0.8515 | 0.8511 | $35.23bn | $41.38bn | −$6.15bn |
| 31 Mar 2026 | 513 | 0.8679 | 0.8697 | $31.56bn | $36.37bn | −$4.81bn |
| 30 Jun 2026 | 493 | 0.8747 | 0.8777 | $40.72bn | $46.55bn | −$5.83bn |

Form 13F asks for market value in US dollars. The September 2026 report shows the same pattern (Microsoft at $451.56, about 0.88 of the $512.90 close).

## Method

For every Form 13F-HR in a period we compute value ÷ shares for each common-share position (no puts or calls). The consensus price for a CUSIP is the median across all filers, kept only where at least 30 filers hold it. A position matches a date when its implied price is within 0.2% of that date’s consensus. No market data feed is used: the comparison prices are what thousands of other managers reported to the SEC for the same day.

## Reproduce

1. `python3 verify.py` (standard library, Python 3.9+) reads `extract.json` and prints every number above. Its assertions fail if the pattern is not there.
2. To rebuild `extract.json` from the SEC data sets, download the three quarterly zips named in `build_extract.py`, unpack `SUBMISSION.tsv` and `INFOTABLE.tsv` and run `python build_extract.py Q4DIR Q1DIR Q2DIR` (needs pandas).

## Limits

The public filings show the error but not its cause. We do not know whether internal valuations, client reports or fees used the same stale prices. A 13F report is a disclosure; the error does not by itself mean any investor lost money. Only the reporting managers can amend their filings. Corrections to our matching or method are welcome.
