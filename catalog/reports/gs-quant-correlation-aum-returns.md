# When portfolio size is mistaken for performance: a gs-quant correlation defect

**Xamit Kadirbekov and Daniyal Kadirbekov · GERO Numerical Assurance · 11 December 2026**

![AI-generated illustration supplied by the authors: Goldman Sachs gs-quant correlation bug](https://www.gero.uz/research/images/gs-quant-correlation-aum-returns.jpeg)

**Status: reproduced in public source; proposed correction submitted in draft [PR #429](https://github.com/goldmansachs/gs-quant/pull/429), followed by [issue #430](https://github.com/goldmansachs/gs-quant/issues/430). Not accepted, merged or released at publication.**

An exact market tracker should have return correlation +1 with its benchmark. We constructed a balance-consistent example in which Goldman Sachs' open-source gs-quant reports −1 instead. In a separate example, two uncorrelated return series produce R² = 100% instead of 0%.

The calculation confuses changes in the amount invested with investment performance.

## The wrong input

In `gs_quant/timeseries/measures_reports.py`, `portfolio_correlation` promises a correlation between portfolio and benchmark returns. It calls `correlation(aum(report_id), benchmark_prices, window)` in the default PRICES mode. That transforms the AUM curve into percentage changes and treats those changes as returns. The strategy's P&L is not consulted.

AUM can change because investors add or withdraw capital. The report API also permits a custom AUM base and Long, Short, Gross or Net exposure bases. Their percentage changes need not equal the portfolio's investment return.

The same module already provides the appropriate input through `_get_daily_pnl`: daily P&L divided by prior-day AUM. The benchmark helper provides daily price returns. `r_squared` squares the erroneous portfolio correlation; the portfolio-level wrappers expose the same results.

## Two exact synthetic examples

Use these eight benchmark returns, expressed in percent: `[1, 2, 1, 2, -1, -2, -1, -2]`.

First, give the strategy exactly the same returns. Start with AUM of $1 million and account for an external flow after each day's performance. Set `PNL[t] = AUM[t-1] * return[t]` and `AUM[t] = AUM[t-1] * (1 - return[t])`. The external flow is `AUM[t] - AUM[t-1] - PNL[t]`.

The capital balance is consistent and the strategy exactly tracks the market. Its return correlation is +1. The library instead correlates the opposite AUM changes with the market and returns −1.

Second, use strategy returns `[1, -1, -1, 1, 1, -1, -1, 1]` percent. Both return means are zero and the sum of their pairwise products is zero. Their Pearson correlation and R² are exactly zero. Let external flows make AUM follow benchmark prices while P&L continues to reflect the strategy's own returns. The library reports correlation +1 and R² = 1.

| Scenario | Correct result | Unpatched gs-quant |
| --- | --- | --- |
| Exact tracker with external flows | correlation +1 | correlation −1 |
| Uncorrelated returns, benchmark-shaped AUM | R² = 0% | R² = 100% |
| Exact tracker with fixed custom AUM | correlation +1 | NaN |
| Exact tracker without flows, control | correlation +1 | correlation +1 |

These examples describe deliberately constructed tests, not the frequency of errors in real portfolios. The two headline results are separate scenarios.

## Reproduction and independent reference

We pinned the complete public master at `e3d98c600811fa4a77016919aebe3ea964c2e61c`, whose commit timestamp is 9 December 2026. The report module and numerical dependencies run from that snapshot. Only report and security data providers are replaced; a live Marquee account is not required.

The independent reference computes Pearson correlation directly from centered sums, using ordinary arithmetic and the Python standard library. It does not call pandas or gs-quant correlation. The 32-scenario check includes the four main scenarios with windows `8` and `'8d'`, plus 24 fixed-seed cases. The proposed correction agrees with the reference in every case.

The eight new provider-level regression cases give six failures and two passing controls before the correction, eight passes afterward, and the same six failures after restoration. Two existing portfolio-wrapper expectations were independently recomputed from P&L returns and checked with their dates. Those tests previously encoded the AUM-based calculation. The complete time-series suite on the submitted checkout passes: **1007 passed, 2 skipped**. Ruff and `git diff --check` also pass. The full repository suite has not been run.

## Proposed correction

Use `_get_daily_pnl(report_id)` and `_get_benchmark_daily_return(...)`, then call `correlation` with `type_=SeriesType.RETURNS`. This preserves the existing P&L/prior-day-AUM convention and corrects R² through the shared function.

Both authors' existing DCO files are included unchanged, with covered-by commit trailers. The original Goldman license is retained. The patch adds the contribution attribution requested by CONTRIBUTING.

Before submission we checked current source, the issue and PR search, relevant comments, recent file history and our own disclosure registry. We found no exact earlier report. This is a bounded novelty check, not a claim of worldwide priority. Earlier reports [#423](https://github.com/goldmansachs/gs-quant/pull/423), [#424](https://github.com/goldmansachs/gs-quant/pull/424), [#425](https://github.com/goldmansachs/gs-quant/pull/425) and [#426](https://github.com/goldmansachs/gs-quant/pull/426) cover different defects.

## Evidence and scope

- [Proposed patch and tests, PR #429](https://github.com/goldmansachs/gs-quant/pull/429)
- [Associated issue #430](https://github.com/goldmansachs/gs-quant/issues/430)
- [LinkedIn publication](https://www.linkedin.com/feed/update/urn:li:activity:7536890187956531201/)
- [X publication](https://x.com/hamitkadirbekov/status/2131126195697635538)

The evidence archive contains the pinned source archive, reproduction code, scenario outputs, submitted patch, regression tests, full time-series test log and license notices. The error can alter reported diversification or benchmark-explanation metrics. We have not established that a particular production system uses these functions, tested a live customer report, or measured customer losses.

This research, implementation and writing were assisted by OpenAI Codex. It is the authors' investigation, not an independent external evaluation. The cover is an AI-generated illustration supplied by the authors, not documentary evidence. Original report text: CC BY 4.0; code and upstream source retain their stated licenses.
