# Curiosities 01 · How Burford ranked above Microsoft and Amazon in Bank of Montreal’s 13F

*Xamit Kadirbekov and Daniyal Kadirbekov · GERO Numerical Observatory · 16 December 2026 · AI-assisted analysis*

**Curiosities** is a new series about surprising numbers in public records. Each installment starts with a question that readers can check against the original documents.

How could 3.36% of a company be worth almost seven times its entire market capitalization?

In Bank of Montreal’s [March 2026 Form 13F](https://www.sec.gov/Archives/edgar/data/927971/000092797126000078/0000927971-26-000078-index.htm), Burford Capital ranked fifth by reported value, ahead of Microsoft ($5.56 billion) and Amazon ($5.13 billion). [Trade Filings](https://tradefilings.com/manager/bank-of-montreal-can/2026-q1) and [AkkruData](https://www.akkrudata.ai/funds/927971-bank-of-montreal-can/2026q1) also show Burford in fifth place. The ranking concerns positions in this filing. It says nothing about the market value of the bank itself.

## Reconstructing the number

Search the [original information table](https://www.sec.gov/Archives/edgar/data/927971/000092797126000078/MajorUS13FBMO20260331.xml) for G17977110, Burford ordinary shares.

| XML entry | Shares | Reported USD |
| --- | ---: | ---: |
| 1,946 | 7,256,011 | 6,774,825,650 |
| 1,947 | 597 | 557,410 |
| 1,948 | 110,243 | 102,932,190 |
| Total | 7,366,851 | 6,878,315,250 |

All three lines are consistent with a single implied price near $933.685 after rounding each position to the nearest dollar. The [NYSE close](https://ca.finance.yahoo.com/quote/BUR/history/) was $4.52. The [Goldman Sachs filing](https://www.sec.gov/Archives/edgar/data/886982/000088698226000274/0000886982-26-000274-index.htm) provides a cross-check. Its non-option rows for the same security total $5,142,960 for 1,137,823 shares, also about $4.52 each.

At $4.52, the reported 7,366,851 shares would be worth $33,298,166.52. **The gap is $6,845,017,083.48.** Burford reported [219,069,315 shares outstanding](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000068/bur-20260331.htm). Multiplying by the same close gives $990,193,303.80 for all outstanding shares.

## The next two filings tell a different story

| Quarter end and SEC filing | Shares | Filed USD | NYSE close | Shares × close, USD | Rank as filed → repriced |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Dec 2025](https://www.sec.gov/Archives/edgar/data/927971/000092797126000035/0000927971-26-000035-index.htm) | 6,779,231 | 6,071,565,434 | 8.92 | 60,470,740.52 | 7 → 441 |
| [Mar 2026](https://www.sec.gov/Archives/edgar/data/927971/000092797126000078/0000927971-26-000078-index.htm) | 7,366,851 | 6,878,315,250 | 4.52 | 33,298,166.52 | 5 → 593 |
| [Jun 2026](https://www.sec.gov/Archives/edgar/data/927971/000092797126000090/0000927971-26-000090-index.htm) | 5,240,892 | 4,906,694,663 | 4.10 | 21,487,657.20 | 9 → 781 |
| [Sep 2026](https://www.sec.gov/Archives/edgar/data/927971/000092797126000111/0000927971-26-000111-index.htm) | 5,604,961 | 21,590,799 | 3.92 | 21,971,447.12 | 749 → 743 |

Between June and September, the share count rose 6.95% while the reported value fell 99.56%. At the two respective NYSE closes, the value increased 2.25%. These snapshots have different share counts and cannot establish an investment return.

[SEC instruction 8](https://www.sec.gov/about/forms/form13f.pdf) calls for quarter-end closing values. We used unadjusted US closes as a reproducible benchmark. Burford is dual-listed. A different trading venue or FX convention could matter, particularly for the smaller September difference. The filing does not identify a price feed. We found no amendment for these dates in the [BMO submissions list](https://data.sec.gov/submissions/CIK0000927971.json) checked on December 16. The evidence establishes a reporting discrepancy. Its cause, the internal valuations, any investor impact and the intent of any party are unknown.

## Reproduce with Python 3.10 or later

Run `python3 verify.py` for arithmetic on the supplied extract. The three entries in each row array are the one-based XML entry number, shares and USD value. The script checks whether one price per quarter can reproduce all rows to the nearest dollar.

For an independent rank check, download the four raw XML tables at the source URLs in [extract.json](extract.json) into one directory, keeping their filenames. Run `python3 verify.py /path/to/tables` to rebuild and compare the extract including file hashes. Use `python3 build_extract.py /path/to/tables` to print the reconstructed JSON. Both scripts work offline with the Python standard library.

We sum non-option SH rows by CUSIP and rank by one plus the number of strictly larger totals. Only Burford is repriced. March has 3,136 such securities. The prices and shares outstanding are manual inputs in build_extract.py, separate from the SEC portfolio tables. Outstanding counts come from Burford’s [March and prior December](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000068/bur-20260331.htm), [June](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000097/bur-20260630.htm) and [September](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000112/bur-20260930.htm) balance sheets. This is a comparison of reported holdings, without an assumption that the bank beneficially owns the shares.
