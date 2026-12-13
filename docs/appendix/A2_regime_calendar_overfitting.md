# Appendix A2 — Regime conditioning, calendar/event anomalies, backtest overfitting

*Raw research report (English), retrieved 2026-09-12. All citations verified against publisher/SSRN/NBER/RePEc pages; practitioner (non-peer-reviewed) evidence is labelled.*

## A. Regime conditioning on VIX / realized volatility

**Nagel (2012), "Evaporating Liquidity", *RFS* 25(7): 2005–2039.** https://academic.oup.com/rfs/article-abstract/25/7/2005/1602153 · https://www.nber.org/papers/w17653
Short-term reversal returns = compensation for liquidity provision. Expected reversal returns and conditional Sharpe ratios rise strongly with VIX; even industry-portfolio reversal becomes highly profitable when VIX is high. *Implication:* mean-reversion edge is *largest* in high-VIX states; per-trade variance also spikes → capture with reduced (vol-scaled) size, not by switching off.

**Daniel & Moskowitz (2016), "Momentum Crashes", *JFE* 122(2): 221–247.** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2371227
Momentum crashes occur in "panic" states (post-decline, high vol) and coincide with sharp rebounds; dynamic scaling by forecast mean/variance ≈ doubles Sharpe. *Implication:* high vol + prior drawdown is when trend/breakout systems get whipsawed.

**Avramov, Cheng & Hameed (2016), "Time-Varying Liquidity and Momentum Profits", *JFQA* 51(6): 1897–1923.** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2289745
Momentum profits markedly larger in *liquid* market states. *Implication:* momentum favours calm, liquid regimes; stressed states favour reversal — opposite of "breakout in high VIX".

**Cheng, Hameed, Subrahmanyam & Titman (2017), "Short-Term Reversals: The Effects of Past Returns and Institutional Exits", *JFQA* 52(1): 143–173.** Reversals stronger after price declines and institutional exits (thinned liquidity supply).

**Gao, Han, Li & Zhou (2018), "Market Intraday Momentum", *JFE* 129(2): 394–414.** SPY 1993–2013: first half-hour return predicts last half-hour; scaled slope 6.94, R² ≈ 1.6%. Stronger on volatile, high-volume, recession and macro-news days. *Implication:* tiny R²; economically meaningful only because ES cost is small relative to high-vol ranges.

**Ding, Mazouz & Wang (2021), *J. Empirical Finance* 63: 42–56.** VIX-conditioned cross-sectional strategies; VIX level is a legitimate conditioning variable, weak transfer to a single index future.

**Moreira & Muir (2017), "Volatility-Managed Portfolios", *JF* 72(4): 1611–1644.** https://www.nber.org/papers/w22208
Scaling exposure by 1/RV²(t−1) raises Sharpe and alpha (market alpha 4.9%/yr, Sharpe up ≈25%). *Implication:* the single most robust "regime" rule for a low-variance mandate; no directional forecast needed.

**Harvey, Hoyle, Korgaonkar, Rattray, Sargaison & Van Hemert (2018), "The Impact of Volatility Targeting", *JPM* 45(1): 14–33.** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3175538
Sharpe improves for equities/credit; negligible for bonds, FX, *commodities*; cuts left tails everywhere. *Implication:* for ES improves Sharpe and tails; for GC expect tail reduction only.

**Cederburg, O'Doherty, Wang & Yan (2020), *JFE* 138(1): 95–117.** Vol-managed versions do not systematically beat unmanaged in direct comparison; spanning alphas not implementable real-time. *Implication:* vol-scaling is variance control, not alpha; use a fixed target, do not fit in-sample.

**Hamilton (1989) *Econometrica*; Ang & Bekaert (2002) *RFS* 15(4); Kritzman, Page & Turkington (2012) *FAJ* 68(3).** Two-state (normal/bear) regimes capture most of what a VIX threshold captures with less boundary whipsaw. Keep states to two, thresholds fixed ex ante.

**Simon & Campasano (2014), *J. Derivatives* 21(3); Johnson (2017), *JFQA* 52(6); Fassas & Hourvouliades (2019), *JRFM* 12(3): 113.** VIX basis predicts VIX-futures returns; backwardation is followed on average by *positive* S&P returns (contrarian); contango carries no timing information; 2022's grinding bear stayed in contango. *Implication:* VIX/VIX3M > 1 marks a liquidity-stress state where reversal/rebound edges dominate; use as size/regime flag, not a direction call.

**Parkinson (1980); Garman & Klass (1980); Yang & Zhang (2000), *J. Business*.** Range estimators 5–8× more efficient than close-to-close; Yang–Zhang robust to opening jumps. *Implication:* scale stops, targets and size by a range measure over 10–20 days.

## B. Calendar / event anomalies relevant to ES

**Ariel (1987) *JFE* 18; Lakonishok & Smidt (1988) *RFS* 1(4); McConnell & Xu (2008) *FAJ* 64(2)** (https://papers.ssrn.com/sol3/papers.cfm?abstract_id=917884): 1926–2005 essentially no equity premium *except* at the turn of the month ([−1,+3]); 31 of 35 countries. **Etula, Rinne, Suominen & Vaittinen (2020), "Dash for Cash", *RFS* 33(1)**: month-end payment cycles as mechanism. **2026 NAJEF "Calendar anomalies: real patterns or data-mining artifacts?"** (https://www.sciencedirect.com/science/article/pii/S1062940826000756): economic relevance diminished. Practitioner backtests through 2024 (Quantpedia, QuantSeeker) still find TOM in S&P futures. *Implication:* long-bias filter in the [−1,+3] window, shrunken magnitude; not a stand-alone trade.

**Lucca & Moench (2015), *JF* 70(1): 329–371**: +49 bp in the 24h before FOMC (1994–2011). **Kurov, Wolfe & Gilbert (2021), *FRL* 40**: drift essentially disappeared after 2015. **Ignatieva & Ohashi (2025), *Applied Economics* 57(17)**: short-lived drift around press-conference meetings; **FEDS 2026-023** survey. Practitioner (QuantSeeker, through 2024) claims revival post-2020 — not peer-reviewed. *Implication:* "no new positions into 14:00 ET FOMC"; do not assume the 49 bp era.

**Cieslak, Morse & Vissing-Jorgensen (2019), *JF* 74(5)**: premium earned in even FOMC-cycle weeks; persistence questioned. High-degree-of-freedom calendar rule — require OOS confirmation.

**French (1980) *JFE* 8; Kohers et al. (2004) *AEL* 11(3); Olson et al. (2015)**: Monday effect faded in the 1990s. **Keloharju, Linnainmaa & Nyberg (2016) *JF* 71(4)**: cross-sectional seasonalities, not index-level. **Chong, Hudson, Keasey & Littler (2005)**: pre-holiday effect declined/reversed. *Implication:* do not encode day-of-week/holiday effects.

**OPEX / quarter-end:** no strong peer-reviewed index-level OPEX effect; Baltussen, Terstegge & Whelan "The Derivative Payoff Bias" (WP); Bikker, Broeders & de Dreu (2010) *IJCB*; Harvey et al. "Unintended Consequences of Rebalancing" (WP). *Implication:* elevated-noise days; widen stops or stand aside.

## C. Data snooping and backtest overfitting

- **Sullivan, Timmermann & White (1999), *JF* 54(5)**: 7,846 rules on 100 years of DJIA; best rule fails out-of-sample and on S&P 500 futures.
- **White (2000) *Econometrica* 68(5); Hansen (2005) *JBES* 23(4)**: Reality Check / SPA bootstrap tests.
- **Marshall, Cahan & Cahan (2008), *J. Empirical Finance* 15(2)**: 7,846 rules on 5-minute SPDR 2002–2003: none profitable after snooping adjustment.
- **Mesfin (2026), arXiv 2605.04004**: 14 signal families on 947 days of 5-min MNQ 2021–2025, walk-forward, t ≥ 2, 2-point RT friction: none passed.
- **Bailey, Borwein, López de Prado & Zhu (2014), *Notices AMS* 61(5)**: with 5 years of data, ≈45 configurations yield expected best in-sample Sharpe 1.0 under the null; MinBTL ≈ 2 ln N / SR*².
- **Bailey & López de Prado (2014), "The Deflated Sharpe Ratio", *JPM* 40(5)**.
- **Harvey & Liu (2015), "Backtesting", *JPM* 42(1)**: haircut Sharpe via Bonferroni/Holm/BHY; code https://people.duke.edu/~charvey/backtesting/
- **Harvey, Liu & Zhu (2016), *RFS* 29(1)**: new claims should clear t > 3.0.
- **López de Prado (2018), *Advances in Financial ML***: purged K-fold with embargo, CPCV, PBO.
- **Arnott, Harvey & Markowitz (2019), *JFDS* 1(1)**: seven-part protocol.

**Practical rules distilled:** (1) pre-register hypothesis with mechanism; log every variant N. (2) t > 3 on the pre-specified rule, or DSR p < 0.05 given N. (3) MinBTL check. (4) Walk-forward / CPCV with purging; hold out ≥30–40 % touched once. (5) Reality Check/SPA when the rule was chosen from a family. (6) Realistic frictions; trades per regime; year-by-year consistency.

## Honest assessment
The evidence does **not** support a clean "mean-reversion in low VIX, breakout in high VIX" dichotomy. Reversal edges are largest in high-VIX, illiquid states (Nagel; Cheng et al.); intraday momentum is also strongest on high-vol days (Gao et al.); cross-sectional momentum prefers calm liquid states (Avramov et al.); trend strategies crash in high-vol rebounds (Daniel–Moskowitz). Both reversal and continuation have gross edges that scale with the day's range while costs are fixed, so simple ES rules look better in high vol gross and unprofitable in low vol after costs (Marshall et al.; Mesfin). Volatility is best used as a *size and cost-hurdle* variable, not a direction switch. Surviving calendar effects: TOM and, weakened, pre-FOMC. Everything must pass a trial-adjusted hurdle before it is traded.
