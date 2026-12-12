> Research record published 12 December 2026. Proposed fixes; not yet accepted by maintainers.

Authors: Xamit Kadirbekov and Daniyal Kadirbekov. AI assistance disclosed.

[Original GERO report](https://www.gero.uz/research/articles/quantstats-montecarlo-first-return-sharpe.html)

<h1>A losing return series gets a positive Sharpe ratio when QuantStats drops its first observation.</h1><p>Xamit Kadirbekov and Daniyal Kadirbekov · 12 December 2026</p><p><strong>Status:</strong> proposed fix, awaiting maintainer review. <a href="https://github.com/ranaroussi/quantstats/pull/598">Pull request #598</a>.</p><h2>The smallest check</h2><pre>import pandas as pd
import quantstats as qs
r = pd.Series([-0.50, 0.01, 0.02])
print(qs.stats.montecarlo_sharpe(r, sims=1, seed=42)["mean"])
# Current result: +33.67491648096547
# Reference:      -8.363130544634366</pre>
<p>With a zero risk-free rate, sample standard deviation and annualization by √252, the three-return Sharpe ratio is −8.3631. The current calculation drops the initial −50% return and uses only +1% and +2%, producing +33.6749.</p>
<h2>Why permutations should not change this Sharpe</h2><p>Reordering the same observations changes neither their mean nor their sample standard deviation. Ordinary Sharpe is therefore invariant to permutation under these assumptions. It is not necessary to simulate to establish this reference.</p><p>With 1,000 simulations and seed 42, the current implementation returns a mean of +3.4575, ranging from −10.7848 to +33.6749. The reference distribution is a single value, −8.3631. Different first observations are dropped from different paths, so the code silently compares different samples.</p>
<h2>The correction</h2><p>Reconstruct returns relative to initial wealth 1 rather than losing the first row to percentage change:</p><pre>sim_returns = (cumret / cumret.shift(1, fill_value=1.0) - 1).dropna()</pre><p>The PR also corrects documentation describing ordinary Sharpe as path-dependent. Its nine new regression cases include all permutations and independent seeded comparisons. The complete branch suite passed: 234 tests.</p>
<h2>What users could lose</h2><p>A strategy-selection process could accept a losing sample because the reported risk-adjusted return is positive, or rank strategies incorrectly. <strong>A Sharpe error does not have a direct dollar conversion.</strong> A credible loss estimate needs the allocation rule, the chosen alternative, exposure, and a realized or stipulated future price path. None of those facts is established for a real QuantStats user here.</p><p>Our companion drawdown report provides a separately specified $100,000 risk-budget example with a $12,727.27 conditional overrun. That amount must not be relabeled as a measured loss from this Sharpe bug or added to it.</p><h2>Verification and reproduction</h2><p>Reproduced through the public API on QuantStats 0.0.86 and upstream main at <a href="https://github.com/ranaroussi/quantstats/tree/d1a214fb906e76f974f45cdccf923b601c67a756">d1a214fb906e</a>. Regression references use direct arithmetic, not the affected implementation. The two PRs are independent. No maintainer confirmation or actual customer loss is claimed. AI assisted research, implementation and verification.</p><p><a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/reproduce.py.txt">Offline reproduction script</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/results-release.json">Release results</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/results-main.json">Pinned-main results</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/impact.py.txt">Financial scenario calculation</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/impact.json">Exact decimal results</a></p><p>The result files omit local machine paths; undefined single-sample standard deviations are represented as JSON null.</p><h2>Related report</h2><p><a href="https://www.gero.uz/research/articles/quantstats-montecarlo-initial-drawdown.html">Every path loses 49.6%. QuantStats reports a 0% chance of crossing a 45% drawdown.</a></p>

## Publication links

- [pr](https://github.com/ranaroussi/quantstats/pull/598)
- [linkedin](https://www.linkedin.com/feed/update/urn:li:activity:7537503670305701888/)
- [huggingface](https://huggingface.co/datasets/XamitK/gero-research-evidence-2026-09/discussions/13)
- [x](https://x.com/hamitkadirbekov/status/2131738734697554184)
