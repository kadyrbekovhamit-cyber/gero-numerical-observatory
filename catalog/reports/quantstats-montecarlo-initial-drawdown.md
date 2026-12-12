> Research record published 12 December 2026. Proposed fixes; not yet accepted by maintainers.

Authors: Xamit Kadirbekov and Daniyal Kadirbekov. AI assistance disclosed.

[Original GERO report](https://www.gero.uz/research/articles/quantstats-montecarlo-initial-drawdown.html)

<h1>Every path loses 49.6%. QuantStats reports a 0% chance of crossing a 45% drawdown.</h1><p>Xamit Kadirbekov and Daniyal Kadirbekov · 12 December 2026</p><p><strong>Status:</strong> proposed fix, awaiting maintainer review. <a href="https://github.com/ranaroussi/quantstats/pull/597">Pull request #597</a>.</p><h2>The smallest check</h2><pre>import pandas as pd
import quantstats as qs
mc = qs.stats.montecarlo(pd.Series([-0.10, -0.20, -0.30]),
                        sims=1000, bust=-0.45, seed=42)
print(mc.bust_probability)  # 0.0; reference: 1.0</pre>
<p>Starting with 100, the balance becomes 90, then 72, then 50.4. The drawdown is 49.6%. All six permutations have the same final balance and only losses, so <strong>every shuffled path</strong> crosses the 45% threshold. This 100% is a property of the stipulated simulation, not a forecast of real-world default.</p>
<h2>Why the loss disappears</h2><p>The running peak starts at the first post-return balance. If the first return is negative, the initial wealth is missing. The reported maximum drawdowns range from −44% to −28%, instead of −49.6%.</p><p>The proposed correction is <code>cumulative.cummax().clip(lower=1.0)</code>: include the initial unit of wealth without changing the returned path shape.</p>
<h2>What users could lose</h2><p>For scale, apply the same stipulated unlevered returns to different starting balances. These are hypothetical stress losses, not losses documented at any institution.</p>
<table><thead><tr><th>Starting capital</th><th>Stress loss</th><th>Reported loss range</th><th>Understated risk</th></tr></thead><tbody>
<tr><td>$100,000</td><td>$49,600</td><td>$28,000–$44,000</td><td>$5,600–$21,600</td></tr>
<tr><td>$1,000,000</td><td>$496,000</td><td>$280,000–$440,000</td><td>$56,000–$216,000</td></tr>
<tr><td>$10,000,000</td><td>$4,960,000</td><td>$2,800,000–$4,400,000</td><td>$560,000–$2,160,000</td></tr></tbody></table>
<p>A concrete decision rule makes the potential cash consequence clearer. Assume an investor allocates <em>loss budget / worst modeled drawdown</em>, has enough cash, uses no leverage, pays no fees, and the uninvested balance earns zero. For a $100,000 loss budget:</p>
<pre>Bug-based allocation: 100,000 / 0.44  = $227,272.73
Correct allocation:   100,000 / 0.496 = $201,612.90
Loss on bug-sized allocation: 227,272.727… × 0.496 = $112,727.27
Excess over the loss budget: $12,727.27 (12.73%)</pre>
<p>The last figure is an additional loss conditional on this decision rule and this stress path. It is not the entire $112,727 loss attributable to the software, nor evidence that anyone actually used this policy. Market losses are possible with correct software too.</p>
<h2>Prior work and boundaries</h2><p><a href="https://github.com/ranaroussi/quantstats/issues/438">Issue #438</a> previously addressed initial drawdowns in <code>max_drawdown</code> and <code>to_drawdown_series</code>. We credit that prior work. This report concerns the separate Monte Carlo implementation, which still omitted initial wealth in the checked version. It does not claim discovery of the general initial-wealth problem.</p>
<p>The branch includes 11 regression cases, covering all permutations, a one-day loss, positive controls and independently calculated seeded paths. Its complete suite passed: 236 tests.</p><h2>Verification and reproduction</h2><p>Reproduced through the public API on QuantStats 0.0.86 and upstream main at <a href="https://github.com/ranaroussi/quantstats/tree/d1a214fb906e76f974f45cdccf923b601c67a756">d1a214fb906e</a>. Regression references use direct arithmetic, not the affected implementation. The two PRs are independent. No maintainer confirmation or actual customer loss is claimed. AI assisted research, implementation and verification.</p><p><a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/reproduce.py.txt">Offline reproduction script</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/results-release.json">Release results</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/results-main.json">Pinned-main results</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/impact.py.txt">Financial scenario calculation</a> · <a href="https://www.gero.uz/research/data/quantstats-audit-2026-12-12/impact.json">Exact decimal results</a></p><p>The result files omit local machine paths; undefined single-sample standard deviations are represented as JSON null.</p><h2>Related report</h2><p><a href="https://www.gero.uz/research/articles/quantstats-montecarlo-first-return-sharpe.html">A losing return series gets a positive Sharpe ratio when QuantStats drops its first observation.</a></p>

## Publication links

- [pr](https://github.com/ranaroussi/quantstats/pull/597)
- [linkedin](https://www.linkedin.com/feed/update/urn:li:activity:7537503471785177088/)
- [huggingface](https://huggingface.co/datasets/XamitK/gero-research-evidence-2026-09/discussions/12)
- [x](https://x.com/hamitkadirbekov/status/2131738513595097268)
