# A7 — Conditional evidence for Opening-Range-Breakout (ORB) / range-expansion on ES, NQ (and MES/MNQ)

Compiled 2026-09-13. Purpose: collect NUMBERS on *when* ORB works (conditioning variables) and on exit design, to inform pre-registered 1-min ES/NQ tests.

**Source credibility tags:** [A] peer-reviewed or working paper; [P] practitioner source with stated methodology (sample period, instrument, rule, sample size); [?] unverified / methodology not stated / only visible via search snippet. Numbers are quoted as reported by the source; costs and fill assumptions are noted whenever the source states them, otherwise marked "not stated". Nothing here is an independently replicated result.

**Access note (2026-09-13):** the session's egress proxy blocked direct fetches of edgeful.com, tradingstats.net, tradethatswing.com, proptradingvibes.com, quantifiedstrategies.com, ungeracademy.com, orbsetups.com, diva-portal.org, econ.umu.se, usbe.umu.se, swopec.hhs.se, ideas.repec.org, semanticscholar.org, researchgate.net. For those sources the numbers below come from search-engine snippets of the pages (marked "snippet"), not from a full read. Where the snippet was the only evidence, treat the number as approximately quoted and re-verify before relying on it.

---

## 1. Practitioner ORB statistics on ES / NQ

### 1.1 edgeful — "5 minute opening range breakout on ES: 108% return in 6 months" [P, snippet]
URL: https://www.edgeful.com/blog/posts/5-minute-opening-range-breakout-es-strategy (companion playbook: https://www.edgeful.com/orb-es-5min-free-playbook)
- Instrument/period: ES, ~6 months of NY sessions (exact dates not visible in snippet).
- Rule: 5-min OR (09:30–09:35 ET). Entry on break of OR high/low. **Target = 50% of OR height; stop = opposite edge of OR** (i.e. risk = 1 OR, reward = 0.5 OR, so ~0.5R target).
- Reported: **115 trades, 72.17% win rate, profit factor 1.623**, +108% on a $10k account (position sizing not visible). Costs/slippage: not stated in snippet. Fill assumption: not stated (edgeful reports are level-touch based).
- Conditioning evidence: (a) **Target size** — "50% of the range is the sweet spot on ES"; at 100–150% of range the win rate "drops significantly". (b) **Day of week** — "the ES backtest flagged Tuesday breakouts as underperforming" and removing Tuesday "meaningfully improved the results". (c) **ORB size filter** — "max ORB size 0.55%": skip days where the 5-min range > 0.55% of the opening price, to keep the 1-OR stop from being too expensive. Two adjustments (Tuesday filter + size filter) took it "from decent to 108%".
- Credibility: 115 trades over 6 months is a small, in-sample, tuned result (two filters chosen after looking at the data). Useful as hypothesis generator only.

### 1.2 edgeful — NQ 15-min ORB base rates [P, snippet]
URL: https://www.edgeful.com/blog/posts/nq-futures-trading
- Last 6 months (127 NY sessions), NQ 15-min OR: **breakout-only (above OR high) 37.0%, breakdown-only 32.3%, double break (both sides) 29.9%**. Implication: a 15-min OR on NQ has both sides broken ~30% of days — i.e. a stop at the opposite side of the OR is hit on at least ~30% of naive first-break trades before any target consideration.

### 1.3 edgeful — inside-day breakout data [P, snippet]
URL: https://www.edgeful.com/blog/posts/inside-day-in-trading-breakout-data — page exists ("what the breakout data says across ES, NQ, TSLA, NVDA"); numbers not retrievable via snippet. Recorded as a lead only [?].

### 1.4 tradingstats.net — "Opening Range Breakout (ORB) Strategy: 6,142 Days of ES & NQ" [P, snippet]
URL: https://tradingstats.net/orb-breakout-strategy-guide/
- Data: ES + NQ RTH sessions, Jan 2014 – Jan 2026, 6,142 instrument-days. OR lengths 5/15/30 min; three confirmation levels; extension targets 0.25x–3.0x OR; MFE/MAE from the breakout point.
- Headline: **first breakout direction = session's dominant direction 59–71% of the time**, depending on OR length and confirmation strictness (stricter confirmation and longer OR at the high end).
- Part 2 (context filters): day of week, gap direction, volatility regime, ORB internal direction (where the OR closed relative to its range); "highest-conviction combos stack multiple conditions for **80%+ continuation rates**"; also documents a "double-break reversal" pattern and 12-year year-over-year stability. Specific per-filter numbers were not visible in snippets.
- Entry: continuation statistic is measured from the break level (probability statistic, not a P&L backtest); no costs.

### 1.5 tradingstats.net — Initial Balance (60-min OR) breakout statistics, ES & NQ 2015–2025 [P, snippet]
URL: https://tradingstats.net/initial-balance-breakout-statistics/
- Data: 5,519 RTH days (2,686 ES, 2,833 NQ), Jan 2015 – Dec 2025.
- **At least one IB breakout: 97.8% of ES days, 96.2% of NQ days**; range across years 96.5–99.2% (ES) and 92.6–98.8% (NQ); no degradation over time.
- **Both sides of IB broken ("rotation day"): 28.7% ES, 22.6% NQ.** Median extension beyond IB peaks in April (76.6% of IB on ES, 63.0% on NQ). Extension levels measured at 25%–300% of IB range; MAE/MFE from breakout point; C-period (10:30–11:00) confirmation rates reported on page.
- Reading: a 60-min OR is broken on essentially every day, so the "breakout" event itself carries no information; edge, if any, must come from extension size relative to IB (and hence from stop/target geometry), not from hit-rate.

### 1.6 tradingstats.net — Gap fill, NQ 2015–2025, and "When do gaps fill" [P, snippet]
URLs: https://tradingstats.net/gap-fill-strategy/ , https://tradingstats.net/when-do-gaps-fill/
- 2,791 NQ RTH days. **60.3% of NQ gaps fill completely by the close.** By gap size/location: gap that opens *inside* the prior day's range fills **77.8%**; gap that opens *outside* the prior day's range fills only **8.2%** (large gaps); best-conditioned subset reaches 93%.
- Timing: **34% of fills occur in the first 5-min bar (08:30–08:35 CT), 61% by 09:00 CT**; the afternoon adds only 8.4 pp. So the gap-fill drift is concentrated in the first 30 minutes — exactly the ORB formation window. Implication for ORB: on inside-prior-range gap days the first move is likely a fill (fade), so a breakout *against* the gap direction in the first 30 minutes is the higher-probability side; on outside-prior-range gap days (fill rate 8%) a breakout *with* the gap direction is not fighting a mean-reverting drift.

### 1.7 tradingstats.net ORB guide — additional snippet numbers [P, snippet]
(same URL as 1.4) — **5-min OR is broken on 100.0% of days (ES n=3,034; NQ n=3,108), and on 74.3% of those days BOTH sides of the 5-min OR are breached.** 30-min OR: first-break continuation 64.6% (ES) / 67.0% (NQ). This is the cleanest base-rate we found: a raw 5-min ORB with the stop at the opposite side is stopped out on ~3 of 4 days unless the target is hit first, which is why edgeful's 50%-of-OR target "works" (it front-runs the double break) and why the 5-min ORB win rate collapses at 1x–1.5x targets.

### 1.8 orbsetups.com — cross-sectional US stock/ETF ORB statistics [P, snippet; NOT ES/NQ]
URLs: https://orbsetups.com/research/opening-range-breakout-win-rate/ ; https://orbsetups.com/research/5-minute-vs-15-minute-vs-30-minute-opening-range-which-timeframe-has-the-best-win-rate/ ; https://orbsetups.com/research/opening-range-width-u-curve/ ; https://orbsetups.com/research/orb-target-ladder-study/
- 1,178,668 ORB trades on 614 symbols (~2 years, equities/ETFs, first-break entry, stop at opposite side of OR, 1R target implied): **win rate 5-min 53.8%, 15-min 51.0%, 30-min 49.4%**; per-symbol mean expectancy ~0.004–0.028R per trade (i.e. ≈ zero before costs). "OR width U-curve" (105k trades) and "target ladder" (100,569 identical entries, five exit rules) studies exist — numbers not in snippets; the titles indicate (a) a non-monotonic relation between OR width and result, and (b) that target choice dominates outcomes for identical entries.
- Relevance: confirms that unconditional ORB on a broad cross-section is a coin flip; edge must come from conditioning or from exit asymmetry.

### 1.9 tradethatswing.com — "ORB strategy up 400% this year" [P, snippet]
URL: https://tradethatswing.com/opening-range-breakout-strategy-up-400-this-year/ (related: https://tradethatswing.com/tqqq-orb-strategy-68-backtesting-and-modifying-for-changing-conditions/)
- Rule: 15-min OR; entry on a **5-min bar CLOSE outside OR high/low** (wick does not count); if the *other* side closes out first, no trade that day (one trade/day). **Stop at OR midpoint** (0.5 OR risk), 1% equity risk per trade. Target/exit details and instrument (TQQQ/QQQ-type leveraged ETF rather than ES/NQ) not fully visible in snippet. Author notes the strategy "stopped working well since March 6" (2025) and had to be modified — a live-forward regime break, useful as a caution about short-sample ORB claims.

### 1.10 quantifiedstrategies.com — ORB backtest on S&P 500 [P, snippet]
URLs: https://www.quantifiedstrategies.com/opening-range-breakout-strategy/ ; https://quantifiedstrategies.substack.com/p/opening-range-breakout-strategy-orb
- Conclusion quoted: ORB "doesn't work very well anymore" on the S&P 500; **average gain per trade ≈ 0.04%** with a low win rate (5-min bars, exit at close; OR length and period not visible in snippet). ES equivalent of 0.04% ≈ 2–2.5 pts at 6,000 — roughly one round-trip of slippage+commission on ES, and below it on MES.
- NR7 (Crabel) on SPY, daily: buy close of NR7 day, exit on close > prior high: **924 trades, 0.27%/trade, CAGR 7.1%, MaxDD 26%**; "improved" version 899 trades, 0.27%, CAGR 7.8%. Not an intraday ORB test, but it is the only independent NR7 number we found: NR7 compression carries a small positive next-day drift, not a large one.

### 1.11 Unger Academy — "Testing Toby Crabel's ORB on Nasdaq" [P, snippet]
URL: https://ungeracademy.com/blog/testing-toby-crabel-s-opening-range-breakout-does-it-really-work-code-backtest-on-nasdaq
- NQ, cash session 08:30–15:00 CT, **30-min first bar = OR**, stop-entry at OR high/low, intraday exit. Reported qualitatively as positive equity line with a small average trade, "not ready to go live yet". Specific $ numbers not in snippet [?]. Crabel's "Stretch" (10-day average of the smaller of |open−high| and |open−low|) is the classic alternative to using the raw OR as the breakout offset.

### 1.12 tosindicators.com — ES volatility levels / ORB / ATR entries [P, snippet]
URL: https://tosindicators.com/research/es-futures-trading-strategy-volatility-levels-orb-atr-based-entries
- Claims 20+ years of backtests with 52–58% win rates, "trend days show the best results"; ORB indicator across 611 symbols/19,784 records: 52.5% win rate. Volatility levels from realized vol over 5/20/60-day lookbacks; typical ES daily range 30–50 pts, VIX>25 → 75–150+ pts, VIX<15 → 15–25 pts. No conditional P&L numbers visible; treat as [?] for anything beyond the base rate.

### 1.13 Miscellaneous snippets on event days [?]
- tradedisciple.com (https://tradedisciple.com/blog/orb-trading-strategy-guide): 15-min ORB on ES "54% win rate at 1.6:1 R:R"; "1x OR extension hits ~60–65% of valid breakouts, 1.5x ~45–50%"; both retest-confirmation and fade entries "degraded sharply on FOMC and NFP days" in a Jan–Jun 2026 ES/NQ backtest. Methodology not visible.
- proptradingvibes.com (https://proptradingvibes.com/blog/opening-range-breakout-strategy): CPI/FOMC/NFP days "produce artificial opening ranges"; on CPI days the 08:30 ET move often exhausts the day's range before the cash open. Qualitative.
- edgeful NQ 15-min second-breakout example: 57% win rate over 6 months, avg winner 1.8R, avg loser 1.0R (snippet, sample size not stated).

### 1.14 tradingstats.net — timing, confirmation and ORB-size details [P, snippet]
URLs: https://tradingstats.net/orb-strategy-research/ ; https://tradingstats.net/opening-range-close-probability/ (12 years NQ & ES)
- **Continuation by OR length (first break → session close in same direction), wick-touch entry:** ES 5-min 58.6%, 15-min 59.6%, 30-min 64.6%; NQ 59.0%, 63.0%, 67.0%. Requiring a **5-min bar close outside** the 30-min OR lifts ES continuation from 64.6% to 70.7% (+6.1 pp); best width+confirmation combo 71.5%. First-break direction predicts close direction 58–84% across windows.
- **Time-of-day of breakout (30-min OR, ES):** 52.7% of first breaks occur in the very first 5-min bar after the OR closes (10:00–10:05 ET); by 10:30 only 17% of days are still inside the OR, by 11:00 only 8%. Conditional escape rate for still-contained days falls below 50% by 11:30 and to 24–31% by 14:00 — i.e. late breakouts are rarer and come from range-bound days.
- **ORB size:** the site classifies "wide" ORB as > 0.6× (daily) ATR, typically gap/news driven, and reports that the class changes breakout probability, continuation, extension and MAE/MFE (direction not in snippet). Practitioner rule of thumb from same cluster of pages: 30-min ES OR < 5 pts → false breakouts; > 15 pts → day's move already spent.
- Caveat: continuation statistics are direction hit-rates with no stop, so they overstate the win rate of any real stop/target implementation.

---

## 2. Academic / working-paper evidence

### 2.1 Holmberg, Lönnbark & Lundström (2013), *Finance Research Letters* 10(1):27–33, "Assessing the profitability of intraday opening range breakout strategies" [A, abstract/snippets only]
URLs: https://www.sciencedirect.com/science/article/abs/pii/S1544612312000438 ; WP: http://www.econ.umu.se/ueslpnr/ues845.pdf ; https://ideas.repec.org/p/hhs/umnees/0845.html
- Instrument: US crude oil futures, 1983–2011 (daily OHLC-based "volatility ORB": trade when price moves beyond the open by a predetermined threshold expressed as a fraction of a volatility measure/ATR; hold to close). Tests whether the *success rate* (probability the day closes beyond the entry in the trade direction) rises with the threshold — i.e. intraday momentum after large moves.
- Result (snippets): the volatility ORB was significantly profitable, **but profits were concentrated in 2000–2011**; success rate increases with the threshold (larger initial move → higher continuation probability), which is the theoretical basis for conditioning on the size of the initial move relative to volatility. Exact success-rate-vs-threshold table not retrievable here.

### 2.2 Lundström (2017; WP 2014 "Day trading returns across volatility states", Umeå Economic Studies 861; also in thesis "On the Returns of Trend-Following Trading Strategies", UES 948) [A, abstract/snippets only]
URLs: https://www.diva-portal.org/smash/get/diva2:732318/FULLTEXT02.pdf (blocked here); https://econpapers.repec.org/paper/hhsumnees/0861.htm ; https://www.usbe.umu.se/digitalAssets/195/195397_ues948.pdf
- Extends 2.1 to **both long and short ORB trades with stop-loss orders**; instruments: crude oil and **S&P 500 futures**, long daily series (S&P period reported in snippets as covering at least 2001-10-12 to 2011-01-26 for the "significantly positive" window).
- Volatility states: days are sorted into states τ by the level of (ATR-type) volatility of the underlying; ORB average daily return is computed per state.
- Result: **average daily ORB return in the highest volatility state exceeds the lowest state by ≈150 bp/day for S&P 500 (≈200 bp/day for crude)**; returns are "significantly positive for the higher volatility states (τ ≥ 7)" and not significant in low-volatility states. Author's conclusion: long-run ORB profitability comes from infrequent, large trades in infrequent high-volatility periods. This is the strongest academic evidence for a realized-vol / ATR-regime filter on an index-futures ORB. Costs: paper states commissions/slippage are modest relative to the high-vol-state returns (exact figure not retrievable).
- Note the ORB here is a *daily* rule (open ± k·ATR trigger, exit at close), not a 5/15-min OR; the transferable finding is the sign and rough size of the volatility-state effect, not the parameters.

### 2.3 Syu, Wu et al. (2019), "Assessing the Profitability of Timely Opening Range Breakout on Index Futures Markets", IEEE Access [A, snippets]
URLs: https://ieeexplore.ieee.org/document/8641124/ ; PDF mirror https://scispace.com/pdf/assessing-the-profitability-of-timely-opening-range-breakout-1elg30dvq5.pdf
- 1-min data, 2003–2013, DJIA, S&P 500, NASDAQ, HSI, TAIEX index futures. "Timely ORB" = OR defined over a "probing time" after the cash open; entry on break, exit at close.
- Result: **> 8% annual return with p < 0.03 in all five markets** (best TAIEX 20.28%); the optimal probing (OR) time is *short* for US index futures and long for Asian markets. Supports short OR windows (5–15 min) for ES/NQ over 30–60 min ones, in contrast with the practitioner continuation-rate numbers (which are hit rates, not returns).

### 2.4 Mesfin (2026), "Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures: A Systematic Falsification Study", arXiv:2605.04004 [A (preprint), snippets]
URLs: https://arxiv.org/abs/2605.04004 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6709401
- 947 trading days of 5-min MNQ, 2021–2025; 14 signal families incl. ORB, gap, volume, cross-session momentum, liquidity grabs, volatility-conditioned classifiers, news-day strategies. Criteria: walk-forward OOS, t ≥ 2.0, ≥ 30 trades, positive net of a **fixed 2-point round-trip cost**, multi-year stability. Execution at next-bar open.
- Result: **no signal passes all criteria; gross edge 0.07–1.50 NQ points per trade** (best ORB variant: long breakout, 15-bar (75-min) horizon, t = 1.50). The paper is the most sober ES/NQ-relevant benchmark found: an unconditional 5-min-bar ORB on MNQ has a gross edge of roughly one tick to one point, below realistic costs.

### 2.5 Zarattini & Aziz (2023) / Zarattini, Barbon & Aziz (2024) — ORB on QQQ/TQQQ and on "Stocks in Play" [A (SSRN WP), snippets; equities not futures]
URLs: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4416622 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284
- QQQ 5-min ORB 2016–2023: direction = sign of first 5-min bar; enter at open of 2nd bar; stop = low/high of first bar (floored at ~10% of 14-day ATR); **target 10R, else exit at close**; 1% risk per trade; reported +1,484% (leveraged) vs +169% QQQ B&H. Win rate is low (paper reports roughly a quarter of trades win; profit comes from the right tail) — an explicit "small win rate, big winners" exit design.
- 7,000 US stocks 2016–2023: the plain ORB is weak; **conditioning on opening relative volume ("Stocks in Play", first-5-min volume vs 14-day average) does almost all the work**; top-20 relative-volume portfolio +1,600% net, Sharpe 2.81, alpha 36%/yr. Relevant to ES/NQ only by analogy: relative volume in the first 5–15 min is the strongest conditioning variable in the academic ORB literature, but it is a cross-sectional selector there, whereas on a single futures contract it can only be a time-series filter.

### 2.6 Zarattini, Aziz & Barbon (2024) "Beat the Market" (SPY) + Maróy (2025) exits + Quantitativo ES/NQ port [A/P, snippets]
URLs: https://www.sfi.ch/en/publications/n-24-97-beat-the-market-an-effective-intraday-momentum-strategy-for-s-p500-etf-spy ; https://papers.ssrn.com/sol3/Delivery.cfm/5095349.pdf?abstractid=5095349 ; https://www.quantitativo.com/p/intraday-momentum-for-es-and-nq
- "Noise area" = open × (1 ± average |move from open to minute t| over last 14 days), shifted by the overnight gap; enter on break of the band (a volatility-scaled, time-of-day-scaled ORB), **stop/trail = opposite band or VWAP, exit at close**, vol-targeted sizing. SPY 2007–2024: +1,985% net, 19.6%/yr, Sharpe 1.33.
- Maróy (2025): re-optimizing and replacing the band stop with **VWAP / VWAP+ladder / ladder exits raises Sharpe to > 3.0 and returns > 50%/yr** (in-sample optimization; treat as upper bound). Quantitativo port to futures: NQ 24.3%/yr, Sharpe 1.67, MaxDD 24%; ES+NQ portfolio 22.4%/yr, Sharpe 1.57, MaxDD 15% (costs assumptions not visible in snippet).
- Take-away for exit design: on index futures the academically better-documented exit is *hold to close with a volatility-scaled trailing stop (band or VWAP)*, not a fixed R-multiple target.

### 2.7 GitHub repos with ES/NQ ORB numbers (2024–2026) [P]
- **jalv92/LatigoBreak** (https://github.com/jalv92/LatigoBreak) — NQ/MNQ, ORB on the 18:00 ET Globex reopen (30-second OR; also tests 09:30, 10:00, 11:00 windows), entry at OR ± 0.25×range, **stop 2×ATR, target 2×ATR**, NinjaTrader 8 tick-resolution fills, 203 sessions, pre-registered kill gates. Result: oracle (perfect-foresight) ceiling +$236/trade, **causal detector: all 24 grid cells negative, best −$110/trade**; entries arrive "~20 NQ points late". Useful as a template for kill-gate pre-registration and as evidence that 30-second ORs are pure noise.
- **LinusWeigand/ttf-natural-gas-intraday-breakout-strategy** (https://github.com/LinusWeigand/ttf-natural-gas-intraday-breakout-strategy) — not ES, but the cleanest exit-design methodology found: levels ranked by volatility-normalised path asymmetry (median MFE − median MAE), exits validated by MFE/MAE diagnostics rather than P&L. 1-min, 2019–2024, 486 trades, **win rate 27.2%, Sharpe 1.16, no costs**. Key transferable finding: **conditioning on first-hour realised σ above its median materially improved asymmetry and cut 90th-percentile adverse excursion by ~0.75σ**; a "structure-failure" stop (price back 0.1σ inside within 30 min) separated bad paths (asymmetry −0.52) from good ones (+0.88).
- jasonalanis1/nq-research-platform (https://github.com/jasonalanis1/nq-research-platform): ORB is a placeholder, no results. Other hits (Koestas/micro-futures-analyzer, IamNotSuperior/futures-bot) have code but no reported statistics.

---

## 3. Conditioning variables — what the sources say

| Variable | Source(s) | Effect direction / size | Sample | Credibility |
|---|---|---|---|---|
| **Prior-day compression (NR4/NR7/ID)** | Crabel (1990) via help.bigshort.com & tradingstrategiesdaily (snippets); quantifiedstrategies NR7 on SPY | Crabel: ID→ORB (enter at open, exit at close) 68% winners on S&P 1982–87; NR4/NR7 setups 60–76% win. Independent daily test: NR7 next-day drift +0.27%/trade (924 trades), i.e. small positive but not a large edge. edgeful: inside days break prior high/low 81–88% (6 months) — a range-expansion, not direction, statistic. | Crabel: pre-1990 S&P pit data; QS: SPY 1993–2023 | Crabel [?] (own tests, 35 y old); QS [P]; edgeful [P, snippet] |
| **Overnight range vs ATR** | crosstrade/forextester snippets only | Only qualitative rules ("skip if gap > 0.5%", "OR > 25 pts = news already hit"). No statistics found. | — | [?] |
| **Gap size / direction** | tradingstats ORB research; tradingstats gap-fill | Gap *direction*: no effect on continuation (15-min 58.6% vs 61.1%; 30-min 64.9% vs 65.1%). Gap *size/location*: gap inside prior range fills 77.8% (fade dominates first 30 min); gap outside prior range fills 8.2% (trend continuation). | ES/NQ 2014–2026 (6,142 d); NQ 2015–2025 (2,791 d) | [P, snippet] |
| **OR length** | tradingstats; orbsetups (stocks); Syu et al. 2019; Mesfin 2026 | Hit-rate rises with OR length (ES 58.6/59.6/64.6%, NQ 59.0/63.0/67.0% for 5/15/30 min; IB 60-min broken 97–98% of days). But *returns* favour short probing times on US index futures (Syu). Cross-sectional stocks: win rate falls with OR length (53.8→49.4%). 5-min OR: both sides breached 74.3% of days on ES/NQ. | as above | [P]/[A] |
| **Relative volume first 5–30 min** | Zarattini-Barbon-Aziz 2024 (stocks); tradingstats (ES "5-min surge 2.0× 20-day avg" threshold used in dashboards) | Strongest conditioning variable in stock ORB literature (Sharpe 2.81 top-20 RV names); no ES/NQ time-series test with numbers found. | 7,000 stocks 2016–23 | [A] for stocks; [?] for ES/NQ |
| **Realised vol / VIX regime** | Lundström 2014/2017; Zarattini "Beat the Market"; tradingstats; TTF repo | Lundström: ORB return highest−lowest vol state ≈ +150 bp/day on S&P futures; significant only for τ ≥ 7 (upper ~30–40% of vol states). Beat-the-Market: better when VIX > 20, non-linear. tradingstats: *continuation hit-rate* flat across ATR regimes (within 1.7 pp) — i.e. vol changes the payoff size, not the hit rate. | S&P futures multi-decade; SPY 2007–24; ES/NQ 2014–26 | [A] strong; [P] |
| **Trend alignment with daily MA / VWAP** | forextester/luxalgo-type snippets | Claimed win rate 40% → 55% with HTF trend + VWAP filter; no verifiable sample. tradingstats "ORB internal direction" (OR closes in upper/lower half) shifts continuation by "a few pp". | — | [?] |
| **Day of week** | edgeful; tradingstats; orbsetups (207k stock trades) | edgeful ES 5-min ORB: Tuesday underperforms (removing it improved a 115-trade sample). tradingstats: Monday lowest breakout rate (96.1% ES / 94.9% NQ) and smallest range; Wednesday highest ES double-break rate (36.8%); Friday continuation 68.2% ES / 72.0% NQ (30-min). orbsetups (stocks): Monday shorts worst cell (48.9% win), Thursday best. | 6 months / 12 years / 2 years | [P]; small effects, likely noise except Monday range compression |
| **FOMC / CPI / NFP days** | Mesfin 2026 (news-driven family fails), tradedisciple, proptradingvibes | Qualitative consensus: exclude (false breakouts, range exhausted by 08:30 data). Mesfin: news-event directional signals fail t ≥ 2 on MNQ. No ES/NQ number showing ORB is *worse* on event days with a sample. | MNQ 2021–25 | [A] weak / [?] |
| **Time-of-day of breakout** | tradingstats | 52.7% of 30-min-OR breaks occur 10:00–10:05; days still inside the OR at 11:00 (8%) escape < 50% after 11:30 and 24–31% after 14:00. Late breakouts should be skipped or treated as range-day fades. | ES/NQ 12 y | [P, snippet] |
| **ORB size filter (OR / ATR or OR / price)** | edgeful (max 0.55% of price); tradingstats tiers (<0.3, 0.3–0.6, >0.6 ×ATR14); orbsetups U-curve (stocks) | edgeful: capping OR at 0.55% of price improved 5-min ES results (sample 115). orbsetups: tight OR (<0.5% of price) wins most (54.8%) but pays least; wide (>4%) pays most (+36.6 bp); middle bucket weakest (51.1%, +3.6 bp). Practitioner ES rule: 30-min OR < 5 pts → false breaks, > 15 pts → move spent. | 6 mo / 12 y / 105k stock trades | [P] |
| **Confirmation (close outside vs touch)** | tradingstats; tradethatswing | 5-min close outside the 30-min OR: ES continuation 64.6% → 70.7%; NQ → 71.5%. Costs a worse entry price (not quantified). | ES/NQ 12 y | [P, snippet] |

---

## 4. Exit design — what the sources report

- **Stop at opposite side of OR** (edgeful, orbsetups, tradingstats MAE work): simplest, but on a 5-min OR the opposite side is hit on ~74% of ES/NQ days (tradingstats), so only a sub-1R target (edgeful 0.5×OR, 72% win, PF 1.62, n=115) or a much longer OR makes it viable. Wide OR → wide stop → dollar risk scales with volatility (tradingstats: "size for volatility, don't change the strategy").
- **Stop at OR midpoint** (tradethatswing): halves risk, requires close-outside confirmation; live results broke down in March 2025 — no robust numbers.
- **ATR / σ stops** (LatigoBreak 2×ATR; TTF repo 1.25σ hard stop + 0.1σ structure-failure stop; Zarattini stop floor 10% of ATR14): the TTF diagnostic shows the *structure-failure* stop (snap back inside the range within 30 min) is the informative one; a hard ATR stop mostly catches trades that were already bad (asymmetry −1.60 vs +1.26).
- **Fixed R targets**: orbsetups target ladder (100,569 identical 15-min stock entries): **1×OR ("full range") target beat 0.5×, 1.5×, 2×, 3× on both expectancy (+0.049 pts) and total profit**; hit-rate falls monotonically with target size and expectancy only partially recovers at 2–3×. edgeful ES: 0.5×OR best on a 6-month sample; 1–1.5× "loses a lot more trades". tradingstats MAE/MFE (ES 5-min): median MFE 5.5 pts vs median MAE 10.25 pts — a stop-at-MAE/target-at-MFE design is roughly break-even at the medians.
- **Hold to close**: the academic ORB literature (Holmberg et al., Lundström, Syu et al., Zarattini QQQ 10R/EoD) uniformly holds to close; profits come from the right tail on high-volatility days (Lundström: "infrequent trades of large magnitude"). Zarattini QQQ: ~25% win rate with 10R cap.
- **Trailing (band or VWAP)**: Beat-the-Market uses the opposite noise band / VWAP as trailing stop with EoD exit; Maróy's re-optimisation says VWAP / ladder trailing exits raise Sharpe from 1.33 to > 3 (in-sample). Practitioner snippet: "the trail is what turns ORB from a coin-flip into a positive-expectancy system"; static targets + breakeven stops give near-zero expectancy.
- **Breakeven stop**: no source with numbers; only the arithmetic reminder that a 2R/1R design breaks even at 33% wins before costs.

---

## 5. Condition → effect → evidence strength (summary)

| Condition | Effect on ORB (ES/NQ) | Evidence strength |
|---|---|---|
| High realised-vol / ATR regime (upper ~third) | Large positive effect on *return per trade* (+150 bp/day top vs bottom state); hit rate unchanged | **Strong** [A] Lundström + [P] tradingstats + TTF repo |
| Late breakout (after ~11:00 ET) | Continuation probability collapses (<50% by 11:30, 24–31% by 14:00) | Moderate [P] |
| Close-outside confirmation vs touch | +6 pp continuation (64.6 → 70.7% ES 30-min) | Moderate [P] |
| OR length 5 vs 30 min | Hit rate +6–8 pp for 30-min; return evidence favours short OR (Syu); 5-min OR double-breaks 74% of days | Moderate, conflicting |
| Gap outside prior range vs inside | Inside-range gaps fill 78% (fade first 30 min); outside-range gaps fill 8% (trend) | Moderate [P] |
| Gap direction | None (≤2.5 pp) | Moderate (null) [P] |
| ORB size relative to ATR/price | Non-monotonic (U-curve in stocks); cap at 0.55% price helped a 115-trade ES sample | Weak–moderate |
| Relative volume first 5–15 min | Dominant in stock ORB [A]; untested for ES/NQ | Weak for futures |
| NR4/NR7/inside day | Crabel 60–76% (1980s); modern daily NR7 drift only +0.27%; ID = range expansion 81–88% but no direction | Weak |
| Day of week | Monday smallest range/lowest breakout rate; Tuesday under-performance (n=115) | Weak |
| FOMC/CPI/NFP | Consensus to exclude; no quantified ES/NQ ORB degradation with sample | Weak (prior only) |
| Trend alignment daily MA/VWAP | Claimed +15 pp win rate, unverified | Very weak |
| Exit: full-OR target vs 0.5/1.5/2/3× | Full-OR best expectancy (stocks, 100k trades); 0.5×OR best on ES 6-month sample | Moderate (stocks) / weak (ES) |
| Exit: hold-to-close + trailing (band/VWAP) | Basis of every positive academic result; Sharpe 1.3–1.7 on SPY/ES/NQ | Moderate–strong [A]/[P] |
| Unconditional 5-min-bar ORB on MNQ, next-bar-open fills, 2-pt cost | Gross edge 0.07–1.5 pts/trade, fails t ≥ 2 | Strong (null) [A] |

## 6. Synthesis — which conditional ORB specs deserve pre-registration (ES/NQ 1-min)

The evidence divides cleanly. Hit-rate statistics (tradingstats, edgeful, orbsetups) show that context filters move continuation by only a few percentage points and that gap direction, day of week and ATR regime barely change *whether* the first break continues. Return-based evidence (Lundström, Zarattini, TTF repo, Mesfin) shows that what changes is the *size* of the move: ORB P&L is a right-tail phenomenon concentrated in high-volatility sessions, and an unconditional 5-min ORB on MNQ has a gross edge below one round-trip of costs. Filters should therefore target payoff size and path quality, not win rate, and exits should let the tail run.

Three specs worth pre-registering (fills at the breakout level + 1 tick slippage, 2-pt ES / 4-pt NQ round-trip cost, RTH only, no FOMC/CPI/NFP days):

1. **Vol-state ORB, hold-to-close.** 15-min OR (09:30–09:45 ET); trade only when ATR14 (daily) is in the top tercile of its trailing 1-year distribution *and* first-15-min realised σ ≥ its 60-day median; stop-entry at OR high/low; structure-failure stop = close back inside the OR within 30 min, else hard stop 1.0×ATR14-scaled (≈ opposite OR side capped at 0.6×ATR); trail at session VWAP after +1×OR MFE; exit 15:55 ET. Hypothesis: expectancy ≥ +0.25R, t ≥ 2 on ≥ 150 trades.
2. **Early-only 30-min ORB with close confirmation.** OR 09:30–10:00; entry on first 1-min close ≥ 1 tick outside the OR, only if it occurs before 11:00 ET; skip if OR > 0.6×ATR14 or < 0.15×ATR14; stop opposite side; target 1.0×OR (orbsetups ladder result) with the remainder held to close; hypothesis: continuation ≥ 65% and PF ≥ 1.3 after costs.
3. **Gap-outside-range continuation ORB.** Trade only sessions where the RTH open is outside yesterday's RTH range (gap-fill probability ≈ 8%) and only in the gap direction; 5-min OR; entry at OR break; stop = OR midpoint; no target, VWAP trail, exit at close; kill gate: expectancy < 0 after 100 trades.

Explicitly *not* pre-registering: day-of-week, gap-direction, trend-MA and NR7 filters (null or unverifiable).

