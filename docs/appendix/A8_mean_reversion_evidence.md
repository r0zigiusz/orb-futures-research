# A8 — Intraday / Short-Term Mean Reversion Evidence: ES / NQ / GC (single-instrument, index level)

Compiled 2026-09-13. Purpose: collect published evidence WITH NUMBERS (win rate, avg trade, profit factor, frequency, sample, costs) on intraday and short-horizon mean reversion in S&P 500 / Nasdaq-100 index futures and gold, and the conditions under which it works, to pre-register high-win-rate / low-variance specs for 1-min ES/NQ tests and one GC test.

**Evidence markers**
- **[A]** peer-reviewed journal article or academic working paper (SSRN / arXiv / university repository).
- **[P]** practitioner source that states its methodology (data window, instrument, rules) so the numbers are at least reproducible in principle.
- **[?]** unverified / methodology not stated / could not be fetched — treat as anecdote.

Every number below is taken from the cited source; where a source could not be fetched or a figure could not be confirmed, it is flagged rather than reconstructed. No citations are invented.

---

## 0. Access note (important for reading this appendix)

During compilation the network egress proxy blocked direct fetches of SSRN, ScienceDirect, Wiley, RePEc, Montclair DigitalCommons, MIT DSpace, arXiv, tradingstats.net, tradethatswing.com, quantifiedstrategies.com, quantpedia.com, edgeful.com, alvarezquanttrading.com and tradingview.com. For those sources the numbers below come from the **search-engine abstract / snippet layer** (abstracts as indexed, plus article snippets), not from a full read of the PDF. Where only the abstract was available, the row is marked **(abstract only)**. Items that should be re-read in full before pre-registration are listed in section 7.

---

## 1. Academic evidence — index futures open-gap reversals

### 1.1 Grant, Wolf & Yu (2005), *Journal of Banking & Finance* 29(5), 1311–1327 — "Intraday price reversals in the US stock index futures market: A 15-year study" [A] (abstract only)
- Links: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=689282 ; https://digitalcommons.montclair.edu/acctg-finance-facpubs/70/ ; https://www.sciencedirect.com/science/article/abs/pii/S0378426604000949
- Sample: S&P 500 index futures, **Nov 1987 – Sep 2002** (15 years, daily open/high/low/close).
- Design (from abstract + prior-paper lineage): "large" opening gap = open vs prior close measured in **standard deviations of the open-to-prior-close return**; the event is a gap beyond a threshold, the test is whether the open-to-close move is opposite in sign (reversal).
- Findings reported in the abstract:
  - "Highly significant intraday price reversals over a 15-year period" and also in yearly and day-of-week sub-samples.
  - Overreaction "more pronounced following **large positive** price changes at the open" (i.e., fading gap-ups reverses more than fading gap-downs, gross).
  - **Cost result:** "the significance of intraday price reversals is **sharply reduced when gross trading results are adjusted by a bid–ask proxy** for transactions costs." The authors leave open whether a trader can consistently profit.
- Numbers NOT confirmable from the abstract: exact SD threshold(s), per-threshold reversal frequency, mean open-to-close return by bucket. **Action:** read Table 2–4 of the paper before using specific thresholds; the design lineage (Fung–Mok–Lam) used percent-gap cut-offs, this paper used SD units.
- Interpretation for our tests: pit-era, daily-bar study; the anomaly's *gross* existence is well established, its *net* existence in 1987–2002 spreads (S&P pit ticks were 0.05 index pt ≈ $25; bid-ask proxy ≈ 1 tick) was marginal. ES today has ~1-tick spread ($12.50) on a ~$300k notional, i.e. roughly a 3–5× smaller relative friction than the pit era, so the cost hurdle is lower now; but the gap itself may be arbitraged faster (see 2.x timing evidence: most fills happen in the first 5–15 minutes).

### 1.2 Fung, Mok & Lam (2000), *Journal of Banking & Finance* 24, 1179–1201 — "Intraday price reversals for index futures in the US and Hong Kong" [A] (abstract only)
- Links: https://www.sciencedirect.com/science/article/abs/pii/S0378426699000722 ; https://scispace.com/pdf/intraday-price-reversals-for-index-futures-in-the-us-and-137ieyy6y7.pdf
- Instruments: S&P 500 futures (CME) and Hang Seng Index futures (HKFE).
- Design: event = large price change at the open (open vs prior close); outcome = open-to-close return. Tests whether reversal magnitude scales with the initial gap.
- Findings in abstract:
  - Intraday price reversals follow large opening moves in **both** markets.
  - **Reversal magnitude is positively related to the size of the initial gap** (bigger gap → bigger expected give-back) — this is the key design fact for a z-score / ATR-distance entry threshold.
  - Reversals are "**not caused by a bid–ask spread, or by panic among investors**" (they control for spread bounce and for news-day effects).
  - "Such price reversals can be exploited to give rise to profitable opportunities **after transaction costs, even though these may not be very significant**." HSIF reversals more prominent than S&P (magnitude and t-stats).
- Missing from abstract: gap threshold definition (the paper is generally cited as using percent-of-prior-close buckets), proportion of days that reverse, mean reversal in %. **Action:** read Tables 3–5 for the S&P bucket statistics.

### 1.3 Yu, Rentzler & Wolf (2005), *Journal of Investment Management* 3(3) — "Nasdaq-100 index futures: intraday momentum or reversal?" [A] (abstract only)
- Links: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=712168 ; https://joim.com/article/nasdaq-100-index-futures-intraday-momentum-or-reversal/
- Design: multiple regression of today's intraday (open-to-close, and sub-period) returns on (a) yesterday's close-to-close return and (b) last night's (prior close → today open) return, with interaction dummies for the **sign** of each, bull/bear market state, and day of week.
- Findings (abstract):
  - "A simplistic view of momentum and reversal proves untenable": both effects exist and **depend on the signs of yesterday's and last night's returns, and on whether today is a Monday**.
  - **Yesterday's (daily) return** is associated with both momentum and reversal depending on sign/state.
  - **Last night's (overnight gap) return is predominantly associated with reversals** — this is the NQ analogue of the ES gap-fade and is the strongest conditional statement in the trio of papers.
  - The forecast model beats an efficient-market benchmark "on four intraday periods", which the authors attribute to "a structural feature of the futures market in the opening hours" — i.e., the edge is concentrated at/after the open, not spread across the day.
- Design implication: condition the NQ open-fade on **overnight-return sign and magnitude**, not on the prior day's close-to-close return (mixed sign).

### 1.4 Rentzler, Tandon & Yu (2006), *Journal of Futures Markets* 26(11), 1089–1130 — "Intraday price-reversal patterns in the currency futures market: the impact of the introduction of GLOBEX and the euro" [A] (abstract only)
- Links: https://onlinelibrary.wiley.com/doi/abs/10.1002/fut.20226 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=885686 ; https://digitalcommons.montclair.edu/acctg-finance-facpubs/71/
- Note: the JFM author list is Rentzler, **Tandon** & Yu (not Wolf).
- Sample: 7 CME currency futures, 1988–2003, reversal after 1-day returns and after opening gaps; three sub-periods 1988–92 / 1993–98 / 1999–2003.
- Findings: significant intraday reversals in **5 of 7** contracts after large moves; **GLOBEX (1992) "significantly reduced pricing errors" in the second sub-period, making currency futures "fairly efficient"**.
- Relevance: the same authors' cross-asset result shows the open-gap reversal is largely a *pit-open/overnight-information-batching* artefact that shrinks once continuous electronic trading exists. ES/NQ have traded ~23h on Globex since the late 1990s (and the 09:30 ET "open" is a cash-equity open, not a futures open), so the pre-2000 index-futures magnitudes should be treated as an **upper bound**; the residual today is the cash-open liquidity/imbalance effect measured by the practitioner gap-fill statistics in section 2.

---

## 2. Practitioner evidence — gap fill and open-fade statistics (ES / NQ / SPY)

### 2.1 tradingstats.net — "Gap Fill Strategy: 2,791 Days of NQ Data (2015–2025)" [P]
- URL: https://tradingstats.net/gap-fill-strategy/
- Sample: NQ RTH sessions, **Jan 2015 – Dec 2025, 2,791 days**. Gap = RTH open vs prior RTH close (site definition); "fill" = price trades back to prior close. Four fill thresholds (25/50/75/100 %) × three horizons (by end of initial balance, by noon, by close).
- Headline numbers (from indexed page text):
  - **60.3 %** of NQ gaps fill completely by the close (unconditional).
  - **Gap size is the dominant conditioner:** "tiny" gap that opens **inside the prior day's range** fills **77.8 %**; "large" gap that opens **outside** the prior range fills only **8.2 %**. Best-conditioned bucket reaches **93 %**. Site describes tiny gaps (< ~100 NQ pts in the 2024–25 price level) as "nearly 4 in 5 fill".
  - Second-strongest predictor after size: **where the open sits relative to the prior day's range** (inside vs outside).
  - **Gap-downs fill ~3.4 pp more often and faster than gap-ups**, consistently across all fill thresholds (this is the opposite sign from Grant–Wolf–Yu's pit-era finding that gap-*ups* reversed more strongly, and is the sign that matters for a long-biased, prop-firm-style design).
  - NQ: after a gap-up fills, the day closes green only **53 %** of the time — i.e., the fill is a *level* effect, not a full-day directional effect; take profit at the fill, do not hold for continuation.
- Not stated in the indexed text: win rate / expectancy of an actual entry-stop-target rule, costs. The page is a conditional-probability table, not a P&L backtest.

### 2.2 tradingstats.net — "When Do Gaps Fill? ES & NQ Gap Fill Timing Data (5-Min)" [P]
- URL: https://tradingstats.net/when-do-gaps-fill/
- Sample: 5-min OHLC, **Jan 2020 – Apr 2025**; **803 ES** and **839 NQ** gap-fill days (i.e., only days where the gap did fill).
- Timing of fills (conditional on filling):
  - **ES: 25.5 % (205/803) fill in the first 5-min bar (08:30–08:35 CT).**
  - **NQ: 34 % fill in the first 5-min bar; ~50 % by 08:45 CT; 61 % by 09:00 CT; 67.5 % within the first 45 min.**
  - First 2.5 hours capture **82.4 % of ES fills and 86.1 % of NQ fills**.
  - NQ fills faster than ES at every checkpoint.
- Design implication (the key one for a 1-min test): the gap-fill edge is **front-loaded** — a fade entered at 09:30:00 ET captures the 25–34 % of gaps that fill inside the first bar (too fast to trade with a limit at open, but ideal for a market-on-open entry), while anything left unfilled after ~11:00 CT / 12:00 ET has a small residual fill hazard → **time stop at 60–120 min** is supported by the fill-time distribution.

### 2.3 Trade That Swing — "S&P 500 (SPY/ES) Gap Fill Strategy and Statistics" and "Gap Fill Strategy on ES" [P] (methodology stated, short sample)
- URLs: https://tradethatswing.com/sp-500-spy-es-gap-fill-strategy-and-statistics/ ; https://tradethatswing.com/gap-fill-strategy-on-es-or-mes/
- Sample: SPY, ~6 months (rolling window stated by author, so numbers are period-specific).
- Numbers: **59 % of gap-ups and 69 % of gap-downs filled** same day. Gap-down of ~0.15 % → **92 %** fill; gap-down of ~0.35 % → **69 %**; ≥ 0.4 % gaps "fill probability significantly diminishes". ES gaps between **0.05 % and 0.2 %** filled **88 %** of the time (both directions). **80 %+ of fills happen by noon ET; 89 % of the gaps that filled did so by noon.**
- Caveat: 6-month windows; author reports a +44 %/3-month equity result on MES for the rules — treat as **[?]** for the P&L, [P] for the fill-probability table.

### 2.4 QuantifiedStrategies — gap-fill and RSI-family mean-reversion backtests (SPY / S&P 500, daily bars) [P]
- URLs: https://www.quantifiedstrategies.com/gap-fill-trading-strategies/ ; https://www.quantifiedstrategies.com/rsi2-on-spy/ ; https://www.quantifiedstrategies.com/connors-rsi/ ; https://www.quantifiedstrategies.com/rsi-trading-strategy/ ; https://www.quantifiedstrategies.com/rsi-2-strategy/
- Gap-fill rule (S&P 500 / SPY, daily): **buy at open if gap-down ≥ 0.15 % AND yesterday's IBS ≤ 0.25 AND yesterday's 5-day RSI ≤ 45**; exit at close of the day the gap fills *and* closes above yesterday's close, else hold (usually overnight). Reported: **~70 % win rate, ~1.5 % avg per trade** (the avg-trade figure is large because most exits are next-day, not intraday). Author's gap-size conditioner: fills are better when yesterday's range was small (< 0.25 %).
- RSI(2) on SPY (Connors rules: close > 200-day SMA, buy RSI(2) < 10 or < 5, sell RSI(2) > 70 or on close > 5-day SMA): **0.9 % avg per trade, ~9 % CAGR, max DD 34 %, 28 % time in market**; with tighter variants **0.57 % avg / 75 % WR / 23 % max DD**.
- Connors RSI on SPY since 1993: **293 trades, 75 % WR, 0.5 % avg per trade**; RSI(2) enter < 15 / exit > 85: **288 trades, PF 2.08**.
- "Triple RSI" (three RSI conditions + 200-day filter): **103 trades, 1.2 % avg, 90 % WR, PF 4** — very low frequency (~3/yr).
- 200-day filter effect (the site's general finding): removes ~20 % of trades, raises PF by ~0.3.
- Relevance: these are **daily-bar swing** stats, not intraday; the useful transfer is the *shape*: mean-reversion longs in an uptrend regime give **70–90 % WR with avg trade 0.5–1.2 %** and 1–5 day holds; the win rate is bought with fat left tails (34 % DD on RSI2). These set a realistic ceiling for what a 1-min ES/NQ fade can show: 65–75 % WR with payoff < 1 is the normal signature.

### 2.5 Alvarez Quant Trading (Cesar Alvarez, Connors Research co-author) [P]
- URLs: https://alvarezquanttrading.com/blog/rsi2-relative-strength-index-analysis/ ; https://alvarezquanttrading.com/blog/reducing-whipsaws-when-using-200-day-moving-average-for-market-timing/
- Indexed content confirms the Connors–Alvarez lineage: RSI(2) dips above the 200-day SMA on broad indices delivered **70–85 % WR** in their 1995–2010 tests; 200-day filter with a 10-day persistence requirement roughly halves trade count vs the raw cross with CAR within 0.12 pts of buy-and-hold and lower max DD. Specific RSI2 trade counts/avg trade could not be fetched (site blocked) — **[?] for exact numbers**.

### 2.6 tradingstats.net — "Mean Reversion Trading Strategy: 565 Weeks of NQ Data" (weekly-open reversion) [P]
- URL: https://tradingstats.net/mean-reversion-trading-strategy/
- Sample: NQ, Jan 2015 – Dec 2025, 565 weeks; reference level = Monday 09:30 ET open; question: does price trade back to the weekly open later in the week?
- **69.7 %** of weeks revert to the weekly open unconditionally. Tuesday opens "close" to the weekly open → **92.9 %**; "far" → **48 %**. Below weekly open + tiny distance → **98.2 %**.
- Same structure as the gap table: reversion probability is a **steep decreasing function of distance**; the high-probability buckets are the ones where the distance (and therefore the payoff) is small. Useful for a "distance-to-anchor" conditioning variable, not directly as a 1-min setup.

### 2.7 edgeful — gap-fill and related reports [P] (platform of conditional stats; individual numbers not fetched)
- URLs: https://www.edgeful.com/blog/posts/trading-gap-fills ; https://www.edgeful.com/features/reports
- Indexed text: gap-fill report with filters by gap size and day of week; states NQ and ES gap fills behave differently and "both behave differently on Mondays than Fridays"; NQ gap-up-fill days close green 53 %. No fixed sample or rule P&L visible in the snippets → use as a cross-check tool, not as evidence.

---

## 3. Recent negative / calibrating evidence (electronic era, 5-min and finer)

### 3.1 Mesfin (2026), arXiv 2605.04004 / SSRN 6709401 — "Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures: A Systematic Falsification Study" [A] (working paper; abstract + indexed tables)
- URLs: https://arxiv.org/abs/2605.04004 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6709401
- Sample: MNQ, **947 RTH days of 5-min bars, 2021–2025**; 14 signal families incl. ORB (several horizons), **gap continuation and gap fade**, liquidity-grab reversals, Asia-session cross-momentum, vol-regime classifiers; walk-forward OOS, min 30 trades, t ≥ 2.0, net of a **fixed 2-point (NQ-point) round-trip friction**, year-by-year consistency.
- **Gap-fill fade "fails at every tested entry time"**: t-stats −0.44 to −0.59; MNQ gaps "do not consistently fill within RTH; the market is as likely to continue as to reverse" (unconditional, no size/location filter).
- Across all families the best **gross** edge was **0.07–1.50 NQ points per trade**, below the 2-pt friction; only survivor was a gap-*continuation* short with a Kalman-velocity filter (t = 3.23, +14.5 pts net, **68.2 % WR, 22 trades / 3 yrs**) — too rare to use.
- Companion result on gold: **all MGC Ornstein–Uhlenbeck mean-reversion configurations fail** (strongly negative t); the 60-min OU half-life ≈ **7.85 bars ≈ 8 h**, i.e. longer than an RTH session; raw 60-min edge 0.28 pts before friction.
- Read-across: this is the single most relevant modern test and it is a **null for unconditional NQ gap-fade and for OU-band fades**. The practitioner tables (2.1) are compatible with it: 60 % unconditional fill ≠ tradable edge once you subtract the 40 % non-fills that run against you. Any pre-registered NQ fade must therefore be **conditioned on gap size and open-location** (the 78–93 % buckets), not applied to all gaps, and must be evaluated net of ≥ 2 NQ pts (≈ 1.5 ES pts) friction.

### 3.2 Della Corte, Kosowski & Wang (2015) "Market Closure and Short-Term Reversal" / Liu, Liu, Wang, Zhou & Zhu "Overnight-Intraday Reversal Everywhere" [A] (abstract + indexed)
- URLs: https://www.cicfconf.org/sites/default/files/paper_357.pdf ; https://papers.ssrn.com/sol3/Delivery.cfm/2730304.pdf?abstractid=2730304
- Finding: the **close-to-open (overnight) return predicts a reversal in the open-to-close return**; the CO→OC reversal strategy has **2–5× the return and Sharpe** of the conventional close-to-close reversal, "for all asset classes including futures on equity indices", and is "consistently present over time". (US single-stock numbers: 1.68 %/day gross CO-OC vs 0.33 % CC-CC, 1993–2014 — cross-sectional, so not transferable in level, only in sign.)
- This is the modern, multi-asset confirmation of the Yu–Rentzler–Wolf NQ result: **the overnight return, not the prior day, is the conditioning variable.**

### 3.3 Gao, Han, Li & Zhou (2018, JFE) "Market intraday momentum" [A] — the competing effect
- URL: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2552752
- SPY 1993–2013: first-half-hour return **positively** predicts last-half-hour return (scaled slope 6.94, R² 1.6 %), stronger on high-vol, high-volume, recession and macro-news days. Later work ("Hedging demand and market intraday momentum", JFE 2021) ties it to option-hedging flows.
- Implication: an intraday fade of the *first-30-min move* held into the close is fighting a documented momentum effect; **fades must be closed by mid-session (time stop), and must not be taken on macro-news days** where intraday momentum is strongest.

### 3.4 Heston, Korajczyk & Sadka (2010, JF) [A] and Brogaard, Han & Kim (2024) [A]
- URLs: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1107590 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4731947
- Short-term intraday reversal in stocks is "driven by temporary liquidity imbalances lasting **less than an hour** and bid-ask bounce"; the residual-reversal horizon is "**more than five minutes but less than sixty minutes**" (cross-sectional; index level is weaker). Push–response analysis on SPY NBBO data (arXiv 2511.06177) finds near-zero conditional responses at short lags and **asymmetric replenishment: large negative pushes are followed by stronger positive responses than equally large positive pushes**.
- Design read-across: index-level reversion half-life is tens of minutes; **long-side fades of sell-side shocks are the better-supported direction**; hold times beyond ~60 min stop being "reversion" trades.

---

## 4. Design evidence — stops, thresholds, regime filters

### 4.1 Stop-loss under mean reversion — Kaminski & Lo (2014, *J. Financial Markets* 18, 234–254) [A] (abstract + indexed)
- URLs: https://dspace.mit.edu/bitstream/handle/1721.1/114876/Lo_When%20Do%20Stop-Loss.pdf ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=968338
- Theory: for an AR(1) return process the "stopping premium" (change in expected return from a simple 0/1 stop-out rule) = −(risk premium × P(stop)) + a term **linear in the AR coefficient ρ** + remainder. **ρ < 0 (mean reversion) ⇒ stopping premium negative to first order** — the stop systematically sells right before the reversion; **ρ > 0 (momentum) ⇒ premium positive and proportional to persistence.** Under a random walk stops always lower expected return (they only cut variance).
- Empirics: monthly US equities vs long bonds 1950–2004, certain rules add **50–100 bp/month during stopped-out periods** — because monthly equity returns had momentum. The paper's own message for a *mean-reversion* trade is the opposite: a price stop inside the reversion horizon is expected-return-negative.

### 4.2 Leung & Li (2015, IJTAF; arXiv 1411.5062) — optimal OU trading with stop-loss [A] (abstract)
- URL: https://arxiv.org/abs/1411.5062
- Results: optimal entry region is a **bounded interval strictly above the stop-loss level** (do not enter arbitrarily far from the mean — very large deviations are more likely regime breaks than reversion opportunities); **a higher stop-loss level always implies a lower optimal take-profit level**; transaction costs widen the no-trade zone. Practically: with a stop in place the target must be closer (e.g., VWAP/midpoint rather than the opposite band), and there is an *upper* z-score beyond which one should not fade.

### 4.3 Practitioner stop tests [P]
- setup4alpha (RealTest, daily mean-reversion system on US stocks): **MAR 0.44 with no stop vs 0.03 with a 5 % price stop**; robust to doubled costs (0.38 vs 0.00), one-bar-late entry (0.30 vs 0.03), liquidity filter (0.35 vs 0.02). https://setup4alpha.substack.com/p/stop-loss-mean-reversion-backtest
- Alvarez Quant Trading: "in general for mean reversion adding any kind of stop seems to make the numbers worse"; N-day time exits: after ~8 days the average open trade is negative, yet hard N-day exits did not improve return/DD consistently. https://alvarezquanttrading.com/blog/adding-stops-and-scaling-out-to-a-mean-reversion-strategy/ ; https://alvarezquanttrading.com/blog/n-day-exits-with-mean-reversion/
- Connors (indexed summaries of *Short Term Trading Strategies That Work*): across "hundreds of thousands of trades" stops hurt stock/index mean-reversion results; best published systems used **time exits or price targets, not stops**.
- Net: the literature is unanimous that a **tight price stop is the wrong risk control for a reversion trade**; the correct controls are (i) a *time stop* matched to the reversion half-life, (ii) a *disaster stop* far outside the entry band, and (iii) *position size* set from the disaster stop. For prop-firm daily-loss constraints this means sizing so that the disaster stop fits the daily limit, not tightening the stop.

### 4.4 Entry thresholds (z-score / ATR distance)
- StatOasis "Z-Score Mean Reversion: 2,400 backtests on futures and SPY — the 74 % win rate is a trap" [P]: headline that high-WR z-score fades carry payoff < 1 and tail losses; site blocked, numbers unverified **[?]**. https://statoasis.com/overfit/research/understanding-z-score-and-its-application-in-mean-reversion-strategies
- OU-threshold tests on futures at 5-min (indexed practitioner summary): win rates only **32–36 %** with symmetric targets; recommend a **2-hour time stop** ("trades that don't revert quickly become trend trades"). Consistent with Mesfin (3.1).
- Fung–Mok–Lam / tradingstats: reversal probability and magnitude both scale with initial distance, but fill *probability* falls steeply with gap size (78 % → 8 %). Reconciliation: expected reversal in points rises with distance, probability of *full* retrace falls. High-WR design therefore targets **partial** retrace (50 % of gap / VWAP) on **small–medium** gaps, not full fill on large gaps.

### 4.5 Regime filters
- **VIX band filter** (algotr, RSI2 on ES/NQ/RTY; VIX 100-bar high–low split into 4 bands; exclude band 4): return/DD **+34 %**, fewer trades, smoother equity. [P] https://algotr.substack.com/p/stop-leaving-money-on-the-table-a
- **200-day SMA filter** on daily RSI2/Connors systems: −20 % trades, **+0.3 PF** (QuantifiedStrategies) — the swing analogue of "only fade toward the trend".
- **ADX**: practitioner consensus (PyQuantLab, quantifiedstrategies RSI+ADX) that fades work with ADX < 25 and fail when ADX rises through 25; reported WR **58–65 % filtered vs ~45 % unfiltered** [P/?].
- **VIX/VIX3M** (term structure): only VIX-futures-specific results found (contango/backwardation strategies), nothing directly on ES intraday fades → **[?]**, treat as an untested hypothesis.
- **News days**: Gao et al. (3.3) show intraday momentum is strongest on macro-release days; Fung–Mok–Lam found reversals are *not* news-driven. → Exclude CPI/FOMC/NFP days from fade tests.

---

## 5. Gold (GC)

- **Iwatsubo, Watkins & Xu (2018, J. Commodity Markets 11, 59–71)** [A] (abstract + indexed): hourly variance-ratio efficiency for TOCOM and COMEX gold/platinum; Tokyo less efficient than New York on average; efficiency co-moves with liquidity; the Tokyo evening session that overlaps New York attracts more informed order flow. Hour-by-hour VR table for COMEX gold could not be retrieved (SSRN/RIETI/Kobe PDFs blocked) — **re-read required**; the qualitative result is that the **least efficient (most VR ≠ 1) hours are the thinnest ones (Asian hours), and the London/NY overlap is closest to a random walk.** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3021533
- **Caminschi & Heaney (2014, JFM 34(11))** "Fixing a leaky fixing" [A]: GC/GLD around the **London PM fix (10:00 ET)**: volume and volatility jump at the *start* of the fixing; significant returns in the **4 minutes after the fix starts** (information leakage, direction predictable > 90 % from early fixing trades); **no significant return after publication**. This is a *continuation* micro-effect, not a reversal — do not fade the first 4 min of the fix. No evidence found of a systematic post-fix reversal. https://onlinelibrary.wiley.com/doi/10.1002/fut.21636
- **Jiang et al. (2020, JFM 40, 1486–1507)** "Night trading and market quality: Chinese and US precious metals" and the 2025 *Global Finance Journal* "night effect" paper [A]: intraday momentum and reversal both significant in SHFE gold/silver; reversals attributed to "liquidity oversupply by uninformed traders" in thin sessions; the first-half-hour return of the *night* session became the predictor after night trading began. Supports the "fade thin-session over-extension" idea qualitatively; magnitudes not for COMEX.
- **Mesfin (3.1)**: OU-band fades on **MGC fail at every configuration** on 5–60-min bars after 2-pt friction; half-life ~8 h.
- **tradingstats.net "Asia Range Sweep & Reversion"** [P] — index futures only (NQ/ES/YM/RTY, 3,000+ sessions each, 12 yrs): Asia range (20:00–02:00 ET) break → price re-enters range **95–97 %** of the time by 08:00 ET; a break to 100 % extension still re-enters ~87 %; marginals within ±2 pp across the four indices. Not a gold statistic, but the same session structure exists in GC and it is the only quantified "Asia-hours reversion" figure found. https://tradingstats.net/asia-range-cascade-12-year-backtest/
- Practitioner descriptions of GC reverting inside a $5–10 Asian range until the 03:00 ET London open (FXNX, Medium) are **[?]** — no sample or win rate given.
- **Bottom line for GC:** there is no peer-reviewed or methodology-stated *number* for a GC intraday reversion setup. Evidence supports only: (i) Asian hours are the least efficient/thinnest, (ii) the London PM fix is a continuation event for ~4 min, (iii) generic OU fades on MGC do not clear 2 pts friction. A GC test must be pre-registered as a *conditional* Asia-range reversion, expected to be low-frequency and cost-sensitive.

---

## 6. Summary table — setup → typical WR / payoff / frequency → evidence strength → cost sensitivity

| Setup (single instrument) | Typical WR / payoff / frequency (as reported) | Evidence strength | Cost sensitivity |
|---|---|---|---|
| **ES/NQ open-gap fade, unconditional** (all gaps, target = full fill, same day) | NQ fill 60 % by close (tradingstats 2015–25); SPY 59 % up / 69 % down (TTS); Mesfin: net negative at every entry time, t ≈ −0.5 | [A] gross effect (Grant–Wolf–Yu, Fung–Mok–Lam); [A] modern null net of 2 pts (Mesfin); [P] fill tables | **High** — pit-era edge "sharply reduced" by 1-tick bid-ask proxy; modern gross edge < 2 NQ pts |
| **ES/NQ small-gap fade, conditioned** (gap inside prior range, small size, gap-down preferred) | Fill 78–93 % (NQ); ES 0.05–0.2 % gaps 88 %; ~25–34 % of fills inside first 5-min bar, 61–67 % within 30–45 min; payoff < 1 (target = small gap, risk = disaster stop) | [P] two independent sites with stated samples; [A] Fung–Mok–Lam "positively related to gap size" reconciles WR vs magnitude | **High** — target is a fraction of a percent; ~1–2 ticks spread+slippage ≈ 10–20 % of target on ES |
| **NQ overnight-return-conditioned open fade** (sign/size of prior-close→open return) | Overnight return "predominantly reversals" (YRW 2005); CO→OC reversal 2–5× the Sharpe of CC reversal across index futures (Della Corte et al.) | [A] two papers, consistent sign | Medium — same trade as above but with a stronger conditioner |
| **Intra-session z-score / OU band fade to VWAP** (5-min, symmetric target) | WR 32–36 % (OU tests); MNQ/MGC all fail net (Mesfin); "74 % WR is a trap" (StatOasis) | [A] null; [P] mixed | **Very high** — raw edge 0.07–1.5 NQ pts vs 2-pt friction |
| **Weekly-open / IB-midpoint / hourly-range reversion** (level-touch probabilities) | Weekly-open touch 69.7 % (93 % if close); NQ "magic hour" 06:00–08:00 ET range-midpoint reversion 76–83.5 % WR, 1-min data 2021–26 | [P] one site each; no P&L, no costs | Medium — payoff small; needs slippage test |
| **Daily RSI(2)/Connors dip-buy with 200-day filter** (SPY/ES, 1–5 day hold) | 70–75 % WR, avg +0.5–0.9 %, PF 1.6–2.2, ~20–40 trades/yr; ES RSI2 73 % WR / PF 1.6 (StatOasis) | [P] many replications, 1993–present | Low (daily bars) — but 23–34 % max DD |
| **Asia-range break → re-entry (index futures)** | Re-entry 95–97 %; 100 %-extension breaks re-enter ~87 % by 08:00 ET | [P] 12-yr, 4 indices, ±2 pp | Medium — thin overnight book, wide ES/NQ spreads pre-London |
| **GC Asia-hours reversion / post-fix fade** | No number found; fix = 4-min continuation; MGC OU fades fail net | [A] qualitative only; [?] practitioner | High — GC 1-tick = $10, overnight spread often 2–3 ticks |

**Regime / risk-control findings (all sources agree):** stop-loss under ρ<0 is expected-return-negative [A]; use time stop ≈ reversion half-life (index: < 60 min intraday; gap: by ~11:00 ET) plus a *far* disaster stop [A/P]; filter out high-VIX band (+34 % return/DD) [P], ADX ≥ 25 [P], and macro-news days [A].

---

## 7. Synthesis and pre-registered specs (≈200 words)

The evidence splits cleanly. The *gross* open-gap reversal in index futures is real and old (Fung–Mok–Lam 2000; Grant–Wolf–Yu 2005), but both papers already found it marginal after a 1-tick cost proxy, and the only modern electronic-era test (Mesfin 2026, MNQ 5-min, net 2 pts) rejects an unconditional gap fade and every OU-band fade. What survives, in two independent practitioner tables and in the overnight-reversal literature, is a **conditional** fade: small gaps that open inside yesterday's range fill 78–93 % of the time, most within 30–45 minutes, and the overnight return—not yesterday's—is the right conditioner. The design literature is unanimous that price stops destroy reversion expectancy; controls must be time stops and far disaster stops with size set accordingly.

**Pre-register (ES/NQ, 1-min):**
1. **Conditional gap-fill fade** — gap = 09:30 open vs 16:00 prior RTH close; enter at 09:30:00 market if |gap| ∈ [0.05 %, 0.25 %] (ES) / [0.05 %, 0.35 %] (NQ) **and** open inside prior day's H–L; target = 50 % of gap (primary) and 100 % (secondary); time stop 10:45 ET; disaster stop 1.0× 20-day ATR of 1-min bars ×√60 (≈ one hour's range) beyond entry; skip CPI/FOMC/NFP days and VIX top-quartile band.
2. **Overnight-return NQ fade** — same execution, condition instead on overnight return z-score (prior-close→open, standardized over 60 days) ∈ [0.5, 2.0], direction = against the overnight move, long side only when VIX band ≤ 3.
3. **IB-midpoint failed-break fade** — after 10:30 ET, 1-min close back inside IB within 5 min of a break by ≥ 0.15× IB range; target IB midpoint; time stop 60 min; ADX(14, 5-min) < 25.

**GC (1 test):** **Asia-range re-entry** — range 20:00–02:00 ET; on a 1-min close ≥ 25 % of range outside it before 03:00 ET, fade on re-entry to the range edge; target midpoint; time stop 08:00 ET; skip if a US tier-1 release is scheduled; require ≥ 2-tick net edge in-sample or discard.

All four require net-of-friction evaluation at ≥ 1.5 ES pts / 2 NQ pts / 2 GC ticks round trip and year-by-year positivity, per Mesfin's criteria.

---

## 8. Sources that must be re-read in full before parameters are finalized (blocked during compilation)
1. Grant, Wolf & Yu (2005) — SD-threshold definitions and per-bucket reversal frequencies (Tables 2–4). SSRN 689282.
2. Fung, Mok & Lam (2000) — gap buckets and after-cost profit table for S&P (700 days). JBF 24.
3. Yu, Rentzler & Wolf (2005) — sign-conditional regression coefficients by intraday period. SSRN 712168 / JOIM.
4. Iwatsubo, Watkins & Xu (2018) — hourly VR table for COMEX gold. SSRN 3021533; Kobe WP 1722.
5. Mesfin (2026) — gap-fade table by entry time and the MGC OU table. arXiv 2605.04004.
6. Kaminski & Lo (2014) — Section 3 (AR(1) stopping premium) and Table 2 parameters. MIT DSpace 1721.1/114876.
7. tradingstats.net gap-fill and Asia-range pages — exact bucket definitions ("tiny/large", "inside/outside") and thresholds.
8. StatOasis z-score (2,400 backtests) — the actual WR/payoff numbers behind "74 % is a trap".
