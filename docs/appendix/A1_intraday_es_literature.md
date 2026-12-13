# Appendix A1 — Simple, non-HFT intraday strategies on ES/NQ/SPY/QQQ: a skeptical literature summary

*Raw research report (English), retrieved 2026-09-12. Method note: every citation was located via search (SSRN ID, DOI, journal volume/pages, or arXiv ID). The session's network proxy blocked SSRN, ScienceDirect, arXiv, Wiley, OUP, NY Fed, RePEc and most practitioner blogs, so numbers come from abstracts, publisher metadata and secondary summaries except where marked **[full text read]**. Numbers not confirmed from the paper itself are marked **[abstract/secondary]**.*

## 1. Opening Range Breakout (ORB)

### Zarattini & Aziz (2023), "Can Day Trading Really Be Profitable?" — SSRN working paper
- Link: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4416622
- **Rules [abstract/secondary + replication]:** 5-minute opening range (09:30–09:35 ET) on QQQ; enter at the 09:35 open in the direction of the first candle; stop at the opposite extreme of the first candle (1R); target 10R, else exit at the close; 1% of equity risked per trade; leverage capped at 4x. TQQQ used to obtain effective leverage.
- **Key numbers:** Jan 2016–Feb 2023. TQQQ-implemented ORB: +1,484% total vs +169% QQQ buy-and-hold; annualized alpha 33% "net of commissions"; Sharpe ≈1.12 (secondary). A variant with stop = 5% of 14-day ATR and no target reports +9,350% and 93% alpha — a red flag for parameter sensitivity. Commissions included; **slippage assumed zero** (per the replication below).
- **Independent replication [full text read]:** Brusco, https://github.com/giovannibrusco/zarattini-2023-orb-qqq. Reproduces the QQQ result (1,775 trades, gross $0.070/share, Sharpe 1.06). ~75% of trades stop out, 2–3% hit 10R, ~22% exit at close. **Net P&L crosses zero at ~2.2¢/share of slippage** — inside/near QQQ's ~1¢ spread. Adding an NQ 09:25 direction filter raises the per-trade edge (t = 2.05) but **76% of that P&L comes from 2022 alone**; the filter loses in 2017, 2020, early 2023. Bootstrap Sharpe CI (0.77, [0.05, 1.41]) overlaps buy-and-hold. Author's verdict: "mostly a 2022 phenomenon", a volatility-regime effect rather than a structural one.
- **Implications for ES/NQ:** With a 1R stop and 10R target the strategy is a long-volatility, low-hit-rate bet whose gross edge is a few cents per share (~0.03% of price). On ES/NQ the round-trip cost is smaller in bps than QQQ slippage, which helps, but the edge itself is small and concentrated in high-VIX years.

### Zarattini, Barbon & Aziz (2024, rev. Apr 2025), "A Profitable Day Trading Strategy for the U.S. Equity Market" — SSRN / SFI RP 24-98
- Links: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284 ; https://www.sfi.ch/en/publications/n-24-98-a-profitable-day-trading-strategy-for-the-u.s.-equity-market
- **Summary [abstract/secondary]:** 5-min ORB over 7,000+ US stocks, 2016–2023, restricted to "Stocks in Play" (abnormal opening relative volume). Filters: price > $5, 14-day avg dollar volume > $1M, 14-day ATR > $0.50; top 20 by relative volume each day. ATR-based stop with EoD exit.
- **Key numbers:** +1,637% total, 41.6% annualized, Sharpe 2.81, alpha 36%, near-zero beta, stated to hold after transaction costs.
- **Implications:** A **cross-sectional stock-selection** result. Unfiltered ORB on the broad universe is weak — the alpha comes from the relative-volume filter. No analogue for a single index future; closest transfer is "only trade ORB on days with abnormal opening volume/vol".

### Holmberg, Lönnbark & Lundström (2013), "Assessing the profitability of intraday opening range breakout strategies" — *Finance Research Letters* 10(1), 27–33, DOI 10.1016/j.frl.2012.09.001
- Link: https://www.sciencedirect.com/science/article/abs/pii/S1544612312000438
- **Summary [abstract]:** Peer-reviewed. Derives ORB thresholds from a normal-returns model on **crude oil futures**; finds returns significantly above zero and a success rate above a fair game. Not an equity-index study.

### Lundström (2017), "Day trading returns across volatility states" — Umeå Economic Studies WP 861 / PhD thesis chapter
- Links: https://swopec.hhs.se/umnees/abs/umnees0861.htm ; https://www.usbe.umu.se/digitalAssets/195/195397_ues948.pdf
- **Summary [abstract]:** ORB applied to long histories of **crude oil and S&P 500 futures**, average daily ORB returns per volatility state. Gap between highest and lowest volatility state ≈ 200 bp/day (crude) and **≈ 150 bp/day (S&P 500)**. Working paper/thesis only.
- **Implications:** The only academic ORB result on S&P futures verified; message is conditional: ORB is roughly a bet on realized-vol regime.

### "Assessing the Profitability of Timely Opening Range Breakout on Index Futures Markets" — *IEEE Access* (2019), doc 8641124
- Link: https://ieeexplore.ieee.org/document/8641124/
- **Summary [abstract]:** "TORB" on DJIA, S&P 500, NASDAQ index futures, 2003–2013; >8% annual return with p < 3%. Authors and cost treatment not verified. Not a finance journal; weak evidence.

### Mesfin (2026), "Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures: A Systematic Falsification Study" — arXiv 2605.04004 / SSRN 6709401 (preprint)
- Link: https://arxiv.org/abs/2605.04004
- **Summary [abstract/secondary]:** 14 signal families (incl. 09:30–09:55 ORB, VWAP reversion, morning momentum) on **MNQ**, 947 RTH days of 5-min data, 2021–2025. Criteria: walk-forward OOS, t ≥ 2, ≥ 30 trades, positive net after a **2-point round-trip friction**, year-by-year consistency. **None passed.** Max gross edge 0.07–1.50 NQ points per trade. Companion (arXiv 2605.11423): ~4.4% of days with morning drift then late-day reversal, best config t = 1.46, fails year-stability.
- **Caveat:** 2 NQ points (8 ticks) is a conservative friction; but gross edges are so small that even 0.5 pt would not rescue them.

## 2. Intraday momentum

### Gao, Han, Li & Zhou (2018), "Market intraday momentum" — *JFE* 129(2), 394–414
- Links: https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301351 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866
- **Summary [abstract]:** SPY 1993–2013, half-hour bars. First half-hour return (prior close → 10:00) predicts the last half-hour (15:30–16:00); the 12th half-hour also predicts it. **Stronger on high-volatility days, high-volume days, recession days, and macro-announcement days**. Present in 10 other liquid ETFs. Explanations: late-informed traders and infrequent rebalancing.
- **Implications:** Simple rule (sign of r1 → position for the last 30 min). Two round trips a day. Essentially a high-vol/high-volume phenomenon.

### Baltussen, Da, Lammers & Martens (2021), "Hedging demand and market intraday momentum" — *JFE* 142(1), 377–403
- Links: https://www.sciencedirect.com/science/article/abs/pii/S0304405X21001598 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3760365
- **Summary [abstract]:** 60+ futures (equities incl. S&P 500, bonds, commodities, FX), 1974–2020. Return in the last 30 minutes is positively predicted by the return from the previous close to 15:30. Highly significant, and **reverts over the following days**. Mechanism: gamma-hedging demand of option market makers and leveraged-ETF rebalancing — stronger when net gamma is short.
- **Implications:** Directly relevant ES paper. Rule: long/short ES at 15:30 in direction of the day's move, flat at 16:00. Do not carry overnight. Post-2021 0DTE/dealer positioning shifts may have changed the late-day gamma signature.

### Zarattini, Aziz & Barbon (2024), "Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)" — SSRN 4824172 / SFI RP 24-97
- Links: https://dx.doi.org/10.2139/ssrn.4824172
- **Rules [abstract/secondary]:** SPY 1-min, May 2007–Apr 2024. "Noise area" = open × (1 ± average absolute move to that minute over the last 14 days), gap-shifted; at each HH:00/HH:30 check, long above upper band / short below lower band; dynamic trailing stop; vol-targeted sizing with leverage cap. Costs: $0.0035/share commission + $0.001/share slippage.
- **Key numbers:** +1,985% total, 19.6% annualized, Sharpe 1.33, net of the above costs.
- **Follow-ups:** Maróy (2025), SSRN 5095349, Sharpe > 3 with VWAP/"ladder" exits — treat as overfit. Practitioner test (dev.to, 1,085 SPX sessions Apr 2022–Aug 2026) reports the classical rest-of-day → last-30-min regression flat in every year — suggestive of decay, not citable. Rosa (2022, JFM, DOI 10.1002/fut.22375) "Understanding intraday momentum strategies" exists, not read.
- **Implications:** Many degrees of freedom vs Gao/Baltussen two-parameter rule; the incremental Sharpe is the part most likely in-sample.

## 3. Overnight vs intraday returns / the overnight drift

### Boyarchenko, Larsen & Whelan (2023), "The Overnight Drift" — *RFS* 36(9), 3502–3547; NY Fed SR 917; SSRN 3546173
- Links: https://academic.oup.com/rfs/article-abstract/36/9/3502/7076616 ; https://www.newyorkfed.org/research/staff_reports/sr917
- **Summary:** E-mini S&P 500, 1998–2019. Large positive returns during **European market-opening hours; 02:00–03:00 ET alone ≈3.6–3.7% annualized**. Related to **order imbalances at the prior US close**; asymmetric — sell-offs generate robust positive overnight reversals.
- **Update — Boyarchenko, Larsen & Whelan (2026), "The Disappearing Overnight Drift"**, SSRN 7035838 / Liberty Street Economics (July 2026): **the 02:00–03:00 return has averaged ≈zero since 2021.** Links: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7035838 ; https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/

### Bondarenko & Muravyev (2023), "Market Return Around the Clock: A Puzzle" — *JFQA* 58(3), 939–967
- **Summary:** ES 2006–2018. **The ~4 hours around the European open account for the entire average market return**, Sharpe ≈1.6 after costs; **average returns are a "noisy zero" in the remaining 20 hours** (incl. all of RTH). VIX futures fall around the European open.

### Cooper, Cliff & Gulen (2008/2011), "Return Differences between Trading and Non-Trading Hours: Like Night and Day" — SSRN 1004081; *J. Asset Management* (2011)
- US equity premium accrues entirely overnight; daytime returns ≈ zero or negative; holds for indexes and index futures.

### Lou, Polk & Skouras (2019), "A tug of war: Overnight versus intraday expected returns" — *JFE* 134(1), 192–213
- Cross-sectional: anomaly strategies earn profits either entirely overnight or entirely intraday, usually opposite signs. Index-level message: intraday and overnight are different "clienteles".

### Knuteson (2019, 2020) — arXiv 1912.01708, 2010.01727 (unrefereed); Glasserman et al. (arXiv 2507.04481)
- Strongly positive overnight vs negative intraday cumulative returns for major indices; manipulation hypothesis contested. Glasserman et al. quantify the S&P 500 stock-level overnight-minus-intraday gap at ≈2.75 bp/day since 2000.

**Where the drift concentrates and whether it reverses:** two independent ES studies agree the positive drift sits in **~02:00–05:00 ET (peak 02:00–03:00)**, tied to prior-close imbalances; RTH is on average flat or slightly negative. No evidence of a systematic intraday give-back; late-day momentum reverts over subsequent days (Baltussen). Per the 2026 NY Fed update, **the 02:00–03:00 effect has been ≈0 since 2021.**

## 4. Intraday mean reversion at the index level; U-shape; end-of-day

- **Grant, Wolf & Yu (2005), "Intraday price reversals in the US stock index futures market: A 15-year study"** — *J. Banking & Finance* 29(5), 1311–1327. S&P 500 futures 1987–2002: significant reversal after large opening price changes, stronger after large positive opens; **significance "sharply reduced" once a bid–ask cost proxy is applied**.
- **Della Corte, Kosowski & Rapanos, "Market Closure and Short-Term Reversal"** — WP. Close-to-open → open-to-close reversal strategy; appears across equity-index futures incl. S&P 500. Cross-sectional, 100% daily turnover — cost-fragile.
- **Baltussen, Da & Soebhag, "End-of-Day Reversal"** (WP 2024): sharp **cross-sectional** reversal in the last 30 minutes among individual stocks; explicitly distinct from market-level intraday momentum.
- **Bogousslavsky & Muravyev (2023), "Who trades at the close?"** — *J. Financial Markets*. Closing auctions 7.5% of volume (2018); auction price deviations revert quickly. No index-level MOC-imbalance timing result.
- **Bogousslavsky (2016)** *J. Finance* 71: infrequent rebalancing → intraday autocorrelation that flips sign at the rebalancing horizon. **Heston, Korajczyk & Sadka (2010)** *J. Finance* 65: return continuation at half-hour lags at multiples of a day (cross-sectional).
- **U-shape:** Wood, McInish & Ord (1985) *JF* 40; Harris (1986) *JFE* 16; Admati & Pfleiderer (1988) *RFS* 1; Lockwood & Linn (1990) *JF*. Andersen, Bondarenko, Kyle & Obizhaeva (SSRN 2693810) for ES.
- **RSI(2) / previous-close reversion on the index:** **no peer-reviewed paper** found; only practitioner backtests. Mesfin's MNQ study: VWAP/OU mean reversion strongly negative net of friction.

## 5. Time-of-day patterns in ES
- Average ES return is earned in the European-open window (02:00–05:00 ET); RTH ≈ zero on average.
- First 30 min: highest volatility/volume; its signed return is the Gao predictor, not itself a drift.
- Lunch: lowest variance; no documented directional edge.
- Last 30 min: market-level momentum coexists with stock-level end-of-day reversal; closing-auction growth is the plumbing.

## What replicates / what decayed / what is likely overfit
**Replicates:** intraday U-shape; overnight > intraday at the index level (tradability contested); **market intraday momentum** (two JFE papers, 60+ futures, 45 years, plausible mechanism).
**Decayed / regime-dependent:** 02:00–03:00 ET overnight drift (≈0 since 2021); intraday momentum post-2021 (blog-level evidence of flattening; mechanism changed by 0DTE); ORB on QQQ/NQ (≈zero after slippage, 2022 supplies most P&L; Lundström: ORB ≈ long realized vol).
**Likely overfit / weak:** Zarattini ORB variants; Stocks-in-Play Sharpe 2.81 (not transferable); "Beat the Market" incremental features and Maróy exits; IEEE Access TORB; index-level RSI(2)/VWAP reversion (no academic support).

**Bottom line:** the only candidate with peer-reviewed support, a mechanism and low turnover is the **conditional last-30-minute momentum trade** (position at 15:30 in the direction of the close-to-15:30 move, flat at the close, only on high-vol/high-volume days); expect a modest, regime-dependent edge that may have weakened after 2021. ORB and overnight-hold rules are volatility-regime bets, not structural alpha.

**Unverifiable in this session:** exact regression coefficients/Sharpe from Gao et al. and Baltussen et al.; ATR fraction in SSRN 4729284; authors of the IEEE TORB paper; Rosa (2022); a search-snippet claim of −0.06 full-sample Sharpe (2010–2026) for a Zarattini strategy.
