# Why two Howard County solar forecasts differ by $2.75 million

GERO Research · 16 December 2026 · Maryland, USA

Two public estimates for the same 25-year solar agreement put savings at $9.0–11.1 million and $11.8–13.9 million. One change reconciles the two ranges. Give the grid-only option the same electricity demand as the solar options. The resulting increase in projected savings is $2,748,510.68 in either price scenario. The alternatives cannot be added together.

## Follow the electricity in year two

In the [Council’s CB19-2026 fiscal analysis](https://cc.howardcountymd.gov/sites/default/files/2026-03/CB019-2026%20Fiscal%20Analysis.pdf#page=5), the panels produce 8,454,181 kWh in year two. That is 46,755 kWh less than in year one. The solar scenarios buy that shortfall from Baltimore Gas and Electric, bringing total supply back to 8,500,936 kWh.

The grid-only column pays for just 8,454,181 kWh. The additional 46,755 kWh would cost $6,719.54 at the model’s full year-two rate of $0.143718 per kWh. The difference grows as output declines and grid prices rise. By year 25 it reaches $254,305.63.

## Two ways to check the result

Take the first year’s demand times the grid rate and subtract the combined solar and replacement electricity bill. Equivalently, multiply each year’s solar output by the difference between the grid and solar rates. Both methods give the same savings every year.

| Solar price per kWh | Published savings | Same demand |
|---|---:|---:|
| $0.1096 | $11,113,035.93 | $13,861,546.60 |
| $0.1200 | $9,048,668.62 | $11,797,179.30 |

At equal demand, the grid-only bill over 25 years is $38,365,312.70. The solar bills stay unchanged. We used the published annual kWh values and a starting grid rate of $0.1409 growing at 2% a year. Rounding only at the end explains a one-cent difference if you subtract the displayed totals.

## What was already public

The Office of Community Sustainability cited $11.8–13.9 million in [March 17 testimony](https://apps.howardcountymd.gov/olis/api/Documents/LegislationDocument/43860#page=4) and [April 3 material](https://apps.howardcountymd.gov/olis/api/Documents/LegislationDocument/45073#page=7). Our result matches that range after rounding. The public records do not tell us whether the underlying workbook changed or whether the administration used this method.

This check concerns projected savings. We have no evidence of an incorrect invoice or a cash loss. GERO used AI assistance for the reconstruction and writing.

## Reproduce the calculation

Download the Council PDF linked above as `CB019-2026.pdf` beside `verify.py`. Install pdfplumber and run `python3 verify.py` with assertions enabled. The script verifies the source hash, checks all 225 annual dollar amounts and nine monetary totals, and prints the annual reconciliation.
