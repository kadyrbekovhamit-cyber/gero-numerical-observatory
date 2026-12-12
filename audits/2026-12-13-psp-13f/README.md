# Which prices appear in PSP Investments’ September 2026 Form 13F?

GERO Numerical Observatory · 13 December 2026 · Independent research with AI assistance

[Research issue](https://github.com/kadyrbekovhamit-cyber/gero-numerical-observatory/issues/1) · [SEC filing](https://www.sec.gov/Archives/edgar/data/1396318/000139631826000039/0001396318-26-000039-index.htm) · [SEC valuation instruction 8](https://www.sec.gov/about/forms/form13f.pdf#page=6)

The [PSP table](https://www.sec.gov/Archives/edgar/data/1396318/000139631826000039/xslForm13F_X02/information_table.xml) shows 3,174,529 Microsoft shares valued at US$1,731,800,805, implying $545.53 each. [Microsoft](https://chartexchange.com/symbol/nasdaq-msft/historical/) closed at $512.90 on September 30 and its high was $519.83. The difference for this line is +$103,584,880.90. The two Microsoft option lines also imply $545.53. Options are excluded from all aggregates below.

## Reproduce offline

Run `python3 verify.py` with Python 3.9 or newer. The script uses the standard library. Run without optimization so assertions are active. Each row in inputs.json contains the CUSIP, issuer, number of units, reported USD value and option flag. The three URLs in sources point to SEC tables. To cross-check those fields against raw EDGAR XML, save the unstyled information tables as psp.xml, strs.xml and nps.xml in this directory. The script detects them automatically.

We matched CUSIPs against [CalSTRS](https://www.sec.gov/Archives/edgar/data/1081019/000108101926000023/xslForm13F_X02/13f_0926formatted.xml) and [National Pension Service](https://www.sec.gov/Archives/edgar/data/1608046/000119312526456954/xslForm13F_X02/60568.xml). All three report September 30. Out of 484 shared securities, 480 have one cent-denominated price that reproduces both comparison values within $0.50 on more than 100 shares each. Walmart, XP, Kimberly-Clark and Cadence Design Systems fail that check. Including all 480 gives a net difference of +$517,860,589.44.

The central sensitivity is Nebius. [CycleWatch](https://cyclewatch.org/holdings/managers/0001396318) flagged an earlier Nebius discrepancy. PSP [reported 280,159 shares at zero](https://www.sec.gov/Archives/edgar/data/1396318/000139631825000028/xslForm13F_X02/form13f_table.xml) in September 2025. The [June 2026 amount](https://www.sec.gov/Archives/edgar/data/1396318/000139631826000033/xslForm13F_X02/information_table.xml) is consistent with continuing to value that block at zero. Its treatment requires clarification. Excluding it gives the following results.

| 479 securities | USD |
|---|---:|
| Reported | 27,360,322,088.00 |
| Reported shares times comparison price | 26,773,110,710.16 |
| Signed difference | +587,211,377.84 |
| Sum of absolute differences | 1,150,967,357.78 |

335 rows are higher and 143 lower beyond dollar rounding. One matches within rounding. The signed difference equals 2.19% of the comparison value for this sample. The absolute differences describe dispersion and must never be added to the signed amount. Neither figure measures a pension loss or the correction to the entire portfolio.

## Date test

Each ticker in market.json maps to a [ChartExchange](https://chartexchange.com/) history URL and derived daily range comparisons from July 1 to November 10. An entry of 1 means that value divided by shares falls within the daily low and high. Two dates include the supporting low, high and close on the original share basis. [Sandisk](https://investor.sandisk.com/news-releases/news-release-details/sandisk-reports-fiscal-first-quarter-2027-financial-results) had a subsequent 8-for-1 split. The local research archive holds the original daily observations. Recheck the ranges against the linked histories to independently validate the other dates.

We first examined the 20 largest absolute differences, which selects for large deviations. We then tested the 12 largest remaining positions by reported value. Each group independently selected October 13 as the only one of 93 sessions with all prices inside the daily ranges. Only 5 of 32 fit September 30. All 32 comparison prices matched the September close to the cent. The signed difference on those 32 was +$344,502,165.52. None of the implied prices matched the October 13 close within dollar rounding. A possible intraday snapshot is a hypothesis. Daily ranges cannot prove a common timestamp or processing cause.

## What would settle the question?

PSP’s [March 2026 statements, notes 4.1.1 and 4.2.1](https://www.investpsp.com/media/filer_public/03-our-performance/annual-report-2026/pdfs/PSP-2026-annual-report-en-Public-Sector-Complete-Financial-Statements.pdf#page=17) describe representative prices within the bid–ask spread for direct equity investments. Public data reviewed do not establish whether the September valuation ledger, plan allocations or returns used the same inputs as the filing. Compare the signed-off September 30 book, price timestamps and custody statement with the Form 13F export. Check any later amendments in [EDGAR](https://www.sec.gov/edgar/browse/?CIK=1396318&owner=exclude). No September restatement was visible in our December 13 check. This repository has no authority to amend the filing.
