# Appendix A3 — Gold futures (GC/MGC) evidence and contract/cost model

*Raw research report (English), retrieved 2026-09-12. cmegroup.com, tradingview.com and most journal sites were blocked by the session proxy; specs and paper details come from search-index abstracts and secondary mirrors. Derived numbers (exchange fees, current dollar margins) are labelled estimates.*

## PART 1 — Evidence on simple, non-HFT GC strategies

### London fix / LBMA auction
- **Caminschi & Heaney (2014), "Fixing a Leaky Fixing", *J. Futures Markets* 34(11), 1003–1039.** https://onlinelibrary.wiley.com/doi/abs/10.1002/fut.21636 — GC and GLD show elevated volume/volatility immediately after the PM fix *starts* (10:00 ET), before results are published; direction of early trades predicts the published fix. Pre-2015 leakage edge; post-reform use the fix window as a volatility event only.
- **Crain, Hoelscher & Jones (2020), "Fixing the Fix for Silver and Gold."** https://bearworks.missouristate.edu/articles-cob/566/ — reform (Mar 2015) changed behaviour around the fix. Post-2015: 10:00 ET and 05:30 ET are scheduled liquidity/volatility spikes, no directional edge.

### US macro announcements
- **Elder, Miao & Ramchander (2012), *JBF* 36(1), 51–65.** Intraday GC/SI/HG 2002–2008: swift, significant response; 8:30 ET releases matter most; positive growth surprises push gold down.
- **Hess, Huang & Niessen (2008), *FMPM* 22, 127–146.** Response is state-dependent (recession vs expansion). Do not hard-code "good news = gold down".
- **Awartani, Hussain & Virk (2024), *IRFA* 95, 103486.** 5-min data around FOMC: gold more sensitive to easing; post-FOMC volatility rises 3–4× and decays slowly. Exclude FOMC days for a low-variance mandate.
- **Sobti, Sehgal & Ilango (2021), *IRFA* 78.** NY futures lead (56% information share); London/NY overlap most informative. Confine execution to ~08:00–12:00 ET.

### Seasonality
- **Baur (2013), "The autumn effect of gold", *RIBF* 27(1).** 1980–2010: Sep and Nov positive/significant. **Potrykus & Augustynowicz (2024), *IJME* 60(3)**: autumn effect reversed/replaced on later data (AMH). Do not build on it.
- **Blose & Gondhalekar (2013), *Accounting & Finance* 53(3)**: weekend returns lower in bear markets only. **Qadan & Idilbi-Bayaa (2021), *Resources Policy* 71**: Monday jump in gold implied vol. Day-of-week effects in gold are regime-dependent, mostly a volatility story.

### Momentum, mean reversion, breakouts, safe haven
- **Moskowitz, Ooi & Pedersen (2012), *JFE* 104(2)**; **Hurst, Ooi & Pedersen (2017), *JPM* 44(1)**: gold is a legitimate trend instrument at the 1–12 month horizon; bias filter, not intraday signal.
- **Sönnert (2015), Umeå bachelor thesis**: narrow-threshold ORB on GC beat buy-and-hold; GARCH thresholds did not help. Weak evidence; only direct GC ORB study found. http://www.diva-portal.org/smash/get/diva2:845497/FULLTEXT01.pdf
- **Chinese gold/silver "night effect" (*Global Finance Journal* 64, 2025)**: first-half-hour returns predict rest of session; reversals strongest in high-realized-vol subsets. **Iwatsubo, Watkins & Xu (2018)**: NY sessions informed trading, Tokyo liquidity trading; volatility L-shaped, volume U-shaped.
- **Safe haven: Baur & Lucey (2010) *Financial Review* 45; Baur & McDermott (2010) *JBF* 34(8)**: safe haven only in extreme equity selloffs, short-lived (~15 days). Newer: gold fell 4.9% on 12 Mar 2020; crisis correlation with stocks turned positive after 2005 ("The diminishing lustre", 2025); gold–VIX correlation ≈0.06. *Implication:* VIX is a weak conditioning variable for gold; "high VIX = long gold" not supported.

### GC intraday liquidity profile
- CME note: best bid-ask consistently 1 tick ($0.10); depth highest in US hours; ~20 lots in Asia hours without impact. https://www.cmegroup.com/education/articles-and-reports/liquidity-of-comex-gold-and-silver-is-excellent-during-asia-hours.html
- Structural times: LBMA auctions 05:30/10:00 ET; legacy pit open 08:20 ET; 08:30 ET data; settlement VWAP 13:29:00–13:30:00 ET (window narrowed from 13:25 effective 11 Jan 2026, CME SER-9637).
- Volume: metals complex record 2,829,666 contracts 17 Oct 2025; gold futures ~$100 bn notional/day 2025, record $125 bn/day 2026; GC ~270k contracts/day; **MGC** 2025 ADV ~300–325k, Q1 2026 ADV 598,556 (CME micro metals updates Jan/Apr 2026). MGC trades more contracts than GC; GC dominates notional.

## PART 2 — Contract specs and cost model (2025–2026)

| | ES | MES | NQ | MNQ | GC | MGC |
|---|---|---|---|---|---|---|
| Multiplier | $50 × S&P | $5 × S&P | $20 × NDX | $2 × NDX | 100 oz | 10 oz |
| Tick / value | 0.25 / $12.50 | 0.25 / $1.25 | 0.25 / $5.00 | 0.25 / $0.50 | $0.10 / $10 | $0.10 / $1 |
| Point value | $50 | $5 | $20 | $2 | $100 | $10 |
| Globex hours | Sun 5:00 pm–Fri 4:00 pm CT; halt 4:00–5:00 pm CT daily | same | same | same | same | same |
| Daily settlement | VWAP 14:59:30–15:00:00 CT | same | same | same | VWAP 13:29:00–13:30:00 ET | tracks GC |
| RTH convention | 8:30 am–3:00 pm CT | same | same | same | 8:20 am–1:30 pm ET (legacy pit) | same |
| Months | H, M, U, Z | same | same | same | G, J, M, Q, Z active (+V) | same |
| Exchange+clearing/side (est.) | ~$1.40 | ~$0.35 | ~$1.40 | ~$0.35 | ~$1.65 | ~$0.55 |
| NFA/side | $0.01–0.02 | " | " | " | " | " |
| Retail commission/side (Tradovate free tier) | $1.29 | $0.39 | $1.29 | $0.39 | $1.29 | $0.39 |
| **All-in round trip, fees only** | **$5.42** | **$1.52** | **$5.42** | **$1.52** | **$5.92** | **$1.92** |
| + 1 tick slippage/side | $25.00 | $2.50 | $10.00 | $1.00 | $20.00 | $2.00 |
| **All-in RT incl. slippage** | **$30.42 ≈ 2.4 ticks** | **$4.02 ≈ 3.2 ticks** | **$15.42 ≈ 3.1 ticks** | **$2.52 ≈ 5.0 ticks** | **$25.92 ≈ 2.6 ticks** | **$3.92 ≈ 3.9 ticks** |

Fee provenance: exchange+clearing per side derived from Firm A (ES $3.80 RT, MES $1.24 RT; (firm documentation, 2026)) and Firm B/Tradovate ($1.55/side minis, $0.52/side micros, GC $1.77/side; (firm documentation, 2026)). CME raised metals fees $0.05–0.10/side on 20 Jul 2026; verify with the CME Fee Finder. Tradovate tiers $1.29/$0.39 (free), $0.99/$0.29, $0.59/$0.09 (lifetime). NFA $0.01/side (→ $0.02 on 1 Jul 2027).

**Margins.** CME: ES ~$13,200 / $12,000, MES $1,320 / $1,200 (Jan 2026). Gold moved to percent-of-notional margining 13 Jan 2026: 8% → 9% (Feb 2026), then **5% / 5.5%** from 30 May 2026; at ~$4,300 gold ≈ $21,500 per GC, $2,150 per MGC. Prop-firm intraday margins typically ~$500 per mini, ~$50 per micro. **Firm B suspended all metals 1 Mar 2026 and restored them May 2026** — metals availability on prop accounts is not guaranteed.

**Rolls.** Equity index roll date = Monday before the third Friday of Mar/Jun/Sep/Dec (https://www.cmegroup.com/trading/equity-index/rolldates.html). GC: active months Feb/Apr/Jun/Aug/Dec; first notice = last business day of the month preceding the contract month; volume rolls ~4 weeks before expiry. TradingView: `ES1!`/`GC1!` = front, `2!` = next (analysis only); back-adjustment **off by default**, toggled via "B-ADJ"; coefficient = close(new) − close(old) at the switch (https://www.tradingview.com/support/solutions/43000685266-how-can-i-enable-backadjustment-for-continuous-futures/). Pine: `syminfo.root`, `syminfo.mintick`, `syminfo.pointvalue`, `syminfo.session`, `syminfo.current_contract` (since Jul 2025). GC1! can track a thinning contract for weeks after first notice.

## Assessment (GC vs ES)
Costs equivalent (1-tick spread, ~2.4–2.6 ticks RT all-in). GC's information-rich window is short (08:00–13:30 ET) and bracketed by scheduled shocks (08:30 data, 10:00 fix, 13:30 settlement); macro response flips sign by regime; calendar anomalies decayed; safe-haven behaviour episodic, so a VIX filter buys little. Prop friction: percent-of-notional margins that jumped 6% → 9% within a month, the 2026 Firm B metals suspension, physical-delivery roll mechanics. GC offers trendiness at the daily-to-monthly horizon. **Verdict: GC (via MGC) is a defensible second market; ES is the better primary candidate for low variance.**
