# ORB futures research

An empirical study of two questions:

1. **Does a 30-minute opening-range breakout (ORB30) on Nasdaq-100 / S&P 500 index futures (NQ, ES) have a statistically robust edge after costs?**
2. **How do prop-firm-style evaluation rules (trailing drawdown, daily loss limits, consistency rules, evaluation clocks, payout rules) change the expected value of trading that edge?**

The answer, after an independent audit of the first version of the code: the signal has a small, historically positive edge on NQ that is **not confirmed since 2025**, and under realistic account rules the expected cash outcome is **negative in the base model**. The negative results are the main output of this repository. They were kept as they came out and were not re-tuned to look better.

> Research only. Nothing here is investment advice or a recommendation to trade. All prop-firm rules are modelled as **hypothetical parameters**; firm names are replaced with labels (Firm A, Firm B, …).

## Key findings

All numbers below are copied from the reports in this repository ([`reports/orb_v3/report.md`](reports/orb_v3/report.md), [doc 19](docs/19_validated_analysis.md), [doc 20](docs/20_verdict_after_audit.md), [doc 21](docs/21_ml_methodology_and_verdict.md), [doc 22](docs/22_youtube_thesis_check.md)).

**Signal (NQ ORB30, 5-minute bars, Nov 2021 – Sep 2026, net of costs):**

| Exit | Full history | Win rate | Up to 2024 | Since 2025 | 95% CI since 2025 | Trades since 2025 |
|---|---|---|---|---|---|---|
| HOLD (no TP) | +0.096 R | 49.0% | +0.122 R | +0.048 R | [−0.081, +0.200] R | 274 |
| TP 1R | +0.070 R | 56.0% | +0.093 R | +0.029 R | [−0.079, +0.161] R | 274 |
| TRAIL 1R | +0.083 R | 55.0% | +0.132 R | −0.008 R | [−0.117, +0.136] R | 274 |

- No confidence interval since 2025 lies entirely above zero. The full-period edge on NQ with a trend filter is about t ≈ 2.2, and ES on its own shows no edge.
- A high win rate is not an edge. The TP 0.5R structure holds a stable 64–67% win rate but needs 66.7% just to break even before costs.

**Account economics (Monte Carlo, 4,000 paths per cell, 24 scenarios, block bootstrap):**

| Hypothetical scenario: five copied 150K accounts, 250 sessions | Net EV | Median | P(net profit) |
|---|---|---|---|
| Bootstrap from full history (XI 2021 – IX 2026) | −1,657 USD | −3,250 USD | 22.4% |
| Bootstrap from 2025 onwards only | −4,574 USD | −4,500 USD | 7.4% |

- An earlier version of the model reported a 53.5% pass rate and very optimistic yearly payouts. The independent audit ([doc 18](docs/18_independent_audit.md)) found errors in path modelling, account correlation and a non-zero dollar edge in the "zero edge" scenario. With those fixed, the realistic pass rate is 22–30%, and the first evaluation-plus-payout cycle is negative in all 12 sensitivity cells ([doc 20](docs/20_verdict_after_audit.md)).
- Copying one strategy across several accounts does not diversify anything: the accounts are perfectly correlated, so a losing streak hits all of them at once.

**ML as a day filter ([doc 21](docs/21_ml_methodology_and_verdict.md)):** a pre-registered logistic-regression "continuation day" classifier, validated walk-forward by year with a placebo, reaches **AUC 0.632 OOS** (placebo 0.541) for the +1R label, and **+0.134R** on days in the top tercile (n = 304). Used as a filter it lowers trade frequency, and the account-level EV gets worse. Only 4 configurations were tried, with no tuning.

**A popular YouTube thesis ([doc 22](docs/22_youtube_thesis_check.md)):** the claim was that prop accounts are convex products, so even a near-zero-EV strategy pays off. Tested on real NQ paths, the mechanism holds, but the claimed numbers are about 6–7× too high, and "high win rate / low RR" turns out to be the *worst* way to pass an evaluation (26% vs 38%).

## Methodology

- **Hypothesis first, parameters later.** Every candidate effect is tied to published literature ([appendix A1–A9](docs/appendix/)). Specifications are declared before testing ([`research/analysis_config.json`](research/analysis_config.json), [`research/strategy_protocol_v4.json`](research/strategy_protocol_v4.json)).
- **Costs are always included:** explicit commission plus slippage (v3: 0.65 USD commission and 2 ticks of slippage per side for MNQ).
- **Anti-overfitting:** in-sample / walk-forward / hold-out splits fixed in advance, a registry of tried configurations, bootstrap confidence intervals, results reported with and without the top-10 trades, and no picking of variants after the results are known.
- **Execution realism:** ordered intrabar price paths with nearest-extreme, HL and LH orderings, stop-loss checked on the entry bar, gaps, correct bar boundaries at session close, the NYSE calendar and DST handling (the America/New_York open does not sit at a fixed local time in Europe).
- **Account engine:** barrier monitoring on actual price paths, evaluation clock, fees, funded transition, payout rules, whole-micro-contract sizing and correlation between copied accounts ([`research/prop_engine.py`](research/prop_engine.py)).
- **Regression tests** for paths, barriers, costs, cashflows, calendar/DST and sizing, plus tests that the retired, flawed APIs refuse to run.
- **Independent audit and response:** [doc 18](docs/18_independent_audit.md) holds the audit, and [doc 20](docs/20_verdict_after_audit.md) goes through it point by point, listing what survived and what failed.

## Repository layout

| Path | Contents |
|---|---|
| [`research/orb_engine.py`](research/orb_engine.py) | Signal engine: opening range, entries, exits, ordered price paths |
| [`research/prop_engine.py`](research/prop_engine.py) | Account-cycle engine: evaluation → funded → payouts → reset |
| [`research/run_validated_analysis.py`](research/run_validated_analysis.py), [`research/render_analysis.py`](research/render_analysis.py) | Full v3 analysis and HTML report |
| `research/*.py` (other) | Earlier studies: prop geometry Monte Carlo, risk engine, account EV, pre-tests on 15 years of 1-min proxy data, exit studies, ML feasibility |
| [`reports/orb_v3/`](reports/orb_v3/) | Current report ([HTML](reports/orb_v3/report.html), [Markdown](reports/orb_v3/report.md)), figures, trade-level results, Monte Carlo tables |
| [`docs/`](docs/) | Research log 01–22. **Detailed notes are in Polish**; the literature appendices A1–A9 are mostly in English. Docs 01–16 are historical and carry a "post-audit correction" banner where needed. |
| [`pine/`](pine/) | TradingView Pine Script reference implementations (not compiled and verified against the Python engine) |
| [`tools/`](tools/) | Data download helpers |

## Data

Market data is **not included** and is not redistributed. The analysis expects 5-minute TradingView continuous-contract exports of `NQ1!` and `ES1!` at `data/parquet/NQ1_tv5.parquet` and `data/parquet/ES1_tv5.parquet`. [doc 12](docs/12_data_tradingview.md) and [`tools/tv_download.js`](tools/tv_download.js) describe one way to export them with your own TradingView account (an unofficial API, so check TradingView's terms first). Any licensed vendor with 1- or 5-minute CME data will also work after converting to the same columns. SHA-256 hashes of the datasets used are in [`reports/orb_v3/manifest.json`](reports/orb_v3/manifest.json).

`tools/fetch_free_data.sh` downloads free 1-minute CFD proxy data used in the early pre-tests ([doc 09](docs/09_empirical_pretests.md)).

## How to run

```bash
python3 -m venv .venv
.venv/bin/pip install -r research/requirements.txt
.venv/bin/python -m unittest discover -s research -p 'test_*.py'   # no market data needed
.venv/bin/python research/run_validated_analysis.py                # needs data/parquet/*_tv5.parquet
.venv/bin/python research/render_analysis.py
```

## Limitations

- About 1,200 sessions (Nov 2021 – Sep 2026) and roughly one signal per day. At σ ≈ 1R the smallest effect detectable at t = 2 is about 0.1R, which is the same order of magnitude as the edge itself.
- The "since 2025" evaluation is retrospective, not a fresh hold-out. A formal Deflated Sharpe ratio was not computed because the registry of earlier trials is incomplete. The only true hold-out is sessions after 11 Sep 2026.
- OHLC bars do not reveal the true tick order, so fills are modelled conservatively. Roll adjustment and MNQ fills derived from NQ prices were not verified.
- Account rules are hypothetical archetypes. The model does not include subscriptions, taxes, copier costs, news or inactivity rules, or payout approval delays.
- The Pine scripts have not been compiled and compared trade-for-trade with the Python engine.

## License

No license is granted yet. All rights reserved by the author. Contact the author if you would like to reuse the code.
