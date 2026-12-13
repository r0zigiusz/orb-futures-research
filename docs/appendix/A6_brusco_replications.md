# Appendix A6 — Three independent replications by G. Brusco (full READMEs read 2026-09-13)

Only full-text sources reachable in this session (GitHub raw). All three repos are MIT-licensed
research artefacts with test suites and frozen ex-ante protocols. Numbers below are copied from
the READMEs / reports; raw data is not redistributed by the author.

## 1. `zarattini-2023-orb-qqq` — 5-min ORB on QQQ, Jan 2016 → Feb 2023
Rules: first 5-min bar direction → enter at 09:35 open, stop = opposite extreme of the 09:30 bar
(1R), target +10R, else flat at close; size = min(1 % equity / R, 4× equity). Costs in stress test:
$0.02/share entry, +$0.04 on stops.

| Scenario | Net PnL | Trades | PnL/share | t-stat | Sharpe | CAGR | Max DD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Paper replication (no slippage) | $138,639 | 1,775 | $0.070 | 1.79 | 1.06 | 30.4 % | 22.4 % |
| With slippage | $4,860 | 1,775 | $0.020 | 0.52 | 0.23 | 2.7 % | 43.9 % |
| Slippage + NQ 09:25 filter | $44,332 | 844 | $0.125 | 2.05 | 0.77 | 15.6 % | 31.1 % |
| Slippage + QQQ 09:25 placebo | $25,191 | 825 | $0.079 | 1.27 | 0.57 | 10.5 % | 27.2 % |
| QQQ buy & hold | — | — | — | — | 0.72 | 15.3 % | 35.6 % |

- Net PnL crosses zero at ≈ 2.2 ¢/share slippage; QQQ spread ≈ 1 ¢.
- +10R target hit on 2–3 % of trades; ~75 % exit on stop; ~22 % flat at close → "intraday
  momentum-continuation with a 1R stop".
- 2022 = 76 % of filtered PnL (38 % of unfiltered); filter negative in 2017, 2020, early 2023.
- Bootstrap Sharpe CI: NQ filter [0.05, 1.41] vs buy & hold [−0.03, 1.47].
- Open: extend to 2023–2026; walk-forward for the in-sample filter choice.

## 2. `zarattini-2024-momentum-spy` — "Beat the Market" noise-area momentum, SPY 2020-07 → 2026-07 and ES 2024-05 → 2026-07
Rules: bands around open from the average |move| at each minute over 14 days, anchored to
max/min(open, prev close); breakout at 30-min checks → trend-follow with trailing stop on
VWAP/bands ("final") or wide trailing ("base"); flat 16:00; vol target 2 %/day; 4× cap.

- SPY 2020–26: Sharpe 1.11, alpha +16.7 %/yr (t 2.85), beta −0.06; +2.6 bp/trade, WR 41 %,
  payoff 1.69. 2020–24: Sharpe 1.4–2.0 every year; 2022: +25.8 % vs SPY −19.5 %.
- **2025: −4.9 % (Sharpe −0.27); 2026 YTD: −12.9 % (Sharpe −1.91).** Same on ES (corr 0.97):
  costs (~0.4 bp RT) ruled out — "it is the signal that does not pay in this period".
- ES (IB, volume-crossover roll, additive back-adjust, 530 RTH days): final Sharpe −0.07,
  WR 37.7 %, payoff 1.60, 477 trades; **base (wide trailing) Sharpe 0.52, WR 53.4 %, payoff
  0.96, 326 trades, +2.6 bp/trade**. Slippage 0.25 → 1.0 tick moves final expectancy from −0.61
  to −1.18 bp.
- Maróy 27-variant grid with DSR: the paper's own config wins in-sample; no variant promoted.
- Quarterly walk-forward reselection: Sharpe 0.57 vs 0.92 fixed — "1-year ranking among
  correlated variants is noise".
- Author's recommendation: **no prop-firm (Firm B) phase while recent Sharpe ≈ 0**; frozen
  forward monitoring; research the overnight-drift track in parallel.

## 3. `nq-intraday-breakout` — 90-minute opening-range breakout on NQ, Mar 2015 → Apr 2025 (10 y, 1-min → 5-min)
```
WINDOW 08:30–10:00 CT; ENTRY break of window high/low, 10:00–14:30 CT, max 2 trades/day
STOP $2,000/contract (100 pts); TARGET $4,000/contract (200 pts)
HOLD longs up to 5 sessions; shorts flat by session close
COSTS corrected run: $20/contract RT ($2.50/side + 1.5 ticks/side slippage)
```
Rules written in MultiCharts early 2022, frozen since; Python re-implementation 2025.

| Configuration | Sharpe | Vol | Max DD | t-stat | CAGR | Trades |
|---|---:|---:|---:|---:|---:|---:|
| Legacy conventions, close fill | 0.95 | 11.3 % | 15.1 % | 3.63 | 15.7 % | 1,728 |
| Corrected, close fill | 1.11 | 14.1 % | 17.7 % | 3.49 | 15.7 % | 1,736 |
| Corrected, stop fill | 1.02 | 14.1 % | 16.8 % | 3.24 | 14.3 % | 1,725 |
| QQQ buy & hold | 0.77 | 22.1 % | 35.1 % | — | 15.6 % | — |

Split at the 31 Jan 2022 rule-freeze: stop-fill Sharpe 1.03 (2015–22) → **1.10 (2022–25)**;
close-fill 0.87 → 1.49; QQQ 0.97 → 0.35. t-stat treats trades as independent (multi-day
longs and the 2/day cap violate it) → optimistic bound.

Bias audit: eleven convention fixes net to +1.1 % of PnL; the single largest driver (−15.7 %)
is whether a breakout order fills at the bar close or at the breakout level. Calendar-day vs
trading-day equity sampling alone moved QQQ's Sharpe from 0.64 to 0.77.

**Relevance for us:** the only NQ result with t > 3 and a real out-of-sample segment; but
(a) longs are held up to 5 sessions (overnight → not allowed at most prop firms; part of the
edge may be the overnight premium), (b) 100/200-pt stop/target = $2,000 risk per NQ → 1–2 MNQ
on a 50K account, (c) WR unknown from README (payoff 2:1 → likely 40–45 %), (d) 1,725 trades
over 10 y ≈ 0.7/day. To test: **intraday-only variant** (flat at close) and ES/MES version.
