# Appendix A5 — NQ/MNQ vs ES/MES (vs GC) as the primary vehicle

*Raw research report (English), retrieved 2026-09-12/13. The egress proxy blocked arXiv, SSRN, ScienceDirect, Cboe, CME, TradingView, NY Fed and most vendor blogs; facts come from search snippets **[snippet]**, GitHub raw files (fully read) or own arithmetic **[calc]**. Levels used for % conversions: NQ ≈ 29,300, ES ≈ 7,650, GC ≈ $4,450/oz (mid-Sep 2026).*

## 1. Statistical profile 2019–2026

| Instrument | Typical daily range (points) | $ per contract | Source / caveat |
|---|---|---|---|
| ES | 14-day ATR 40–65 pts "normal 2024–25"; by VIX regime: 12–15 → 15–25 pts, 16–22 → 25–45, 23–30 → 45–70, 30+ → 70–120+ | ≈ $2,000–3,250 | Volatility Box [snippet]; edgeful ES daily range ≈ $1,815 [snippet] |
| NQ | 14-day ATR ≈ 264 pts; "200–350 pts typical session", "200–450 active"; NY-session ATR ≈ 449 (6-month window) | ≈ $4,000–7,000 | futureshive, edgeful, tradingsim [snippets] |
| GC | 2025: $15–40/oz typical, FOMC days $50–100/oz; Aug 2026 ATR ≈ 1.9 % of price ≈ $85/oz | $1,500–4,000 (2025), ≈ $8,500 (Aug 2026) | fortraders / stockmarketwatch; 30 Jan 2026 was a −11.4 % day (PortfoliosLab) |

Realized/implied vol: NDX 2025 annualized vol 22.9 % vs SPX 20.1 %; 18-year avg gap ≈ +2.9 pts; daily correlation 93 % (Nasdaq Q4-2025 factsheet). VXN–VIX spread +11.8 in 2026, 90th percentile since 2001, driven by correlation among AI/semis names (NVDA ≈ 8.7 % of NDX, top-5 ≈ 30 %) (SpotGamma).
Volume: ES ≈ 2M+ contracts/day vs NQ ≈ 600k; ES one tick wide almost all RTH; NQ mostly one tick in RTH, wider overnight.

**Intraday autocorrelation / "does NQ trend more?"** — thin and mixed:
- Mesfin 2026 (arXiv 2605.04004): MNQ Hurst ≈ 0.59 vs MGC ≈ 0.5 on 5-min data.
- TradingStats.net (practitioner, 6,142 days 2014–Jan 2026): 30-min ORB "continuation to close" 64.6 % ES vs 67.0 % NQ; NQ 1.0× range extension by close 58.5 % up / 57.0 % down. Methodology not auditable.
- Gao et al. 2018: QQQ has the *lowest* out-of-sample R² (0.70 %) among the ten non-SPY ETFs for first-half-hour → last-half-hour momentum (via QuantConnect summary).
- Yu, Rentzler & Wolf 2005 (JOIM, SSRN 712168): NQ futures show momentum or reversal depending on the sign of prior-day and overnight returns; overnight return mostly reverses.

**ES–NQ correlation / lead–lag:** daily 0.85–0.95; Hasbrouck 2003 (JF 58) puts NDX price discovery in the NQ E-mini; no academic ES-vs-NQ information-share study found. Brusco's replication: the 09:25 NQ bar direction adds information to a QQQ ORB (t = 2.05) whereas QQQ's own pre-market bar does not (t = 1.27).

**Event sensitivity:** NQ gapped ≈ +1.1 % vs ES +0.5 % on NVDA's Aug 2026 print; "NQ can gap 100+ pts on NVDA/AI news while ES barely reacts" (edgeful).

## 2. Cost-to-range ratio [calc]

| Contract | Cost RT | Cost in ticks | Daily range $ | Cost / range | Cost in bp notional | Range in ticks |
|---|---|---|---|---|---|---|
| ES | $30 | 2.4 | $2,500 | **1.2 %** | 0.78 bp | 200 |
| MES | $4 | 3.2 | $250 | **1.6 %** | 1.05 bp | 200 |
| NQ | $15 | 3.0 | $5,000 | **0.30 %** | 0.26 bp | 1,000 |
| MNQ | $2.50 | 5.0 | $500 | **0.50 %** | 0.43 bp | 1,000 |
| GC | $25 | 2.5 | $5,000 | **0.50 %** | 0.56 bp | 500 |
| MGC | $3.50 | 3.5 | $500 | **0.70 %** | 0.79 bp | 500 |

- In ticks NQ is the most expensive (3–5 ticks RT) because its tick is only $5; "+2 ticks net" is $25 on ES but $10 on NQ (0.17 bp vs 0.65 bp of notional).
- In bp / share of range NQ is 3–4× cheaper than ES. For +2 ticks net at 60 % WR with 1:1 brackets, break-even target size ≈ 22 ticks on ES (5.5 pts = 11 % of daily range) vs ≈ 25 ticks on NQ (6.25 pts = 2.5 % of daily range).
- Mesfin's friction benchmark: 2 pts RT on MNQ = 8 ticks = $4 — 60 % harsher than $2.50; his best families (≈ 1.5 pts gross) would net ≈ +0.9 pt at $2.50, still T ≈ 1.5.

## 3. NQ / NDX / QQQ-specific evidence

- **Gao, Han, Li, Zhou (2018) JFE 129** — QQQ included; OOS R² lowest for QQQ (0.70 %). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866
- **Baltussen, Da, Lammers, Martens (2021) JFE 142** — 17 equity index futures incl. 6 North American; NQ coefficient not extractable (unverified). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3760365
- **Zarattini & Aziz (2023)** SSRN 4416622 — QQQ ORB, WR ≈ 24 %.
- **Brusco replication** https://github.com/giovannibrusco/zarattini-2023-orb-qqq — gross $0.070/share; net zero at ≈ 2.2¢ slippage; NQ 09:25 filter: $0.125/share, t = 2.05, but 76 % of P&L from 2022. Companion https://github.com/giovannibrusco/zarattini-2024-momentum-spy — "Beat the Market" on SPY 2020–26 Sharpe 1.11 (t = 2.85); **ES validation May 2024–Jul 2026: +2 bp/trade, 36 % WR, payoff 2.1; 2025 Sharpe ≈ 0.**
- **Mesfin (2026a)** arXiv 2605.04004 — 947 RTH days 5-min MNQ 2021–2025, 14 families, none pass (T ≥ 2, ≥ 30 trades, 2-pt friction, year-stability); closest: long ORB at 15-bar horizon T = 1.50; fade-the-open T = 0.86; MGC OU reversion half-life ≈ 8 h. **(2026b)** arXiv 2605.11423 — classifier-positive days show morning drift then late reversal, best T = 1.46, +7.80 pts, fails year-stability. **(2026c)** arXiv 2605.17724 — LSTM/GBM on MNQ: OOS accuracy 50.0–50.9 %.
- **Boyarchenko, Larsen & Whelan** — overnight drift "same pattern holds in NQ and YM"; ≈ 0 since 2021.
- **Hasbrouck (2003) JF 58** — price discovery in E-minis.
- **Quantitativo (practitioner)** https://www.quantitativo.com/p/intraday-momentum-for-es-and-nq — noise-area breakout on NQ: 24.3 %/yr, Sharpe 1.67, MDD 24 %, +6 bp/trade, 38 % WR, payoff 2.25; costs unclear.
- **0DTE:** Cboe research (gammasqueezes.pdf) — MM net gamma negligible, no uptick in last-hour moves; Dim, Eraker & Vilkov (2024) SSRN 4692190 — 0DTE gamma does not propagate to volatility. No NDX-specific 0DTE study found.

## 4. Prop-firm angle [snippet]
- Firm A 50K: DLL $1,000, MLL $2,000 EOD trailing; 5 minis / 50 micros; ES/MES, NQ/MNQ, GC/MGC allowed.
- Firm B 50K: $2,500 real-time trailing (stops at $50,100), no DLL in eval, 4–6 contracts; hard-stop bracket enforcement since Mar 2026.
- Firm E 50K: 4 minis / 40 micros; Firm G 50K Core: 1 NQ needs a 75-pt adverse move to breach a $1,500 buffer.
- "As of June 2026 every major futures prop firm supports micros."
- Sizing vs $1,000 DLL: 1 NQ with a 20-pt stop = $400 = 40 % of DLL; 1 NQ's typical range ($4,000+) = 2× the trailing DD. MNQ ($2/pt): 25-pt stop = $50 → ≤ 10 % of DLL per trade → **2 MNQ**; ≤ 20 % → **4 MNQ**.

## 5. TradingView data [snippet]
- `CME_MINI:NQ1!`, `CME_MINI:MNQ1!`, `NQ2!`; `CME_MINI:ES1!`, `MES1!`; `COMEX:GC1!`, `MGC1!`.
- Roll rule = volume (1! switches when next-contract daily volume exceeds current), differs from NinjaTrader/Sierra rolls.
- Back-adjustment OFF by default; unadjusted NQ1! shows roll gaps of tens of points → phantom ATR/gap/ORB signals on roll days.
- MNQ1! history only from May 2019; use NQ1! and scale by 1/10.

## Comparison table

| Dimension | ES / MES | NQ / MNQ | GC / MGC |
|---|---|---|---|
| Typical daily range | 40–65 pts ≈ $2,000–3,250 | 200–350 pts ≈ $4,000–7,000 | $15–40/oz (2025) → $1,500–4,000; ≈ $85/oz Aug 2026 |
| Range as % of price | ≈ 0.65 % | ≈ 0.85 % | 1–2 % |
| Realized vol (2025) | 20.1 % | 22.9 % | ≈ 29 % |
| Tick value | $12.50 / $1.25 | $5 / $0.50 | $10 / $1 |
| Cost/range | 1.2 % / 1.6 % | **0.30 % / 0.50 %** | 0.5 % / 0.7 % |
| Trendiness evidence | intraday momentum documented; ES +2 bp/trade 2024–26, ≈ 0 in 2025 | mild: Hurst 0.59, ORB continuation 67 % vs 64.6 %; QQQ weakest OOS in Gao; Mesfin: all fail | Hurst ≈ 0.5; event-driven |
| Event sensitivity | macro | macro + mega-cap earnings; gaps ~2× ES on tech news | rates/USD/geopolitics; −11.4 % day Jan 2026 |
| Prop-friendliness (50K, $1k DLL) | 1 ES at 5-pt stop = $250; MES trivial | 1 NQ too large; 2–4 MNQ workable | 1 GC at 20-tick stop = $200; MGC fine |

## Verdict
For a rule that needs +2 ticks net at ≥ 60 % WR, NQ is not better in the metric that matters and is arguably worse: two ticks on NQ is $10 (0.17 bp), on ES $25 (0.65 bp). NQ's lower cost-to-range ratio gives the *same rule* more room to clear friction, but MNQ's 5-tick round trip and 2× larger $ swing per contract mean the same tick target buys a smaller share of a bigger, noisier day. The only rigorous NQ-specific work (Mesfin ×3) finds no OHLCV family clearing 2 pts with T ≥ 2; Gao's QQQ shows the weakest OOS intraday momentum; Brusco's NQ filter is a 2022 artefact. Hurst 0.59 and 67 % vs 64.6 % ORB continuation hint NQ trends slightly more — unproven at realistic friction.
**Test, don't assume:** identical rule on ES, NQ, MNQ, MES, GC over 2019–2026 with the cost model; compare E/σ in $ per unit of trailing drawdown, not ticks; T ≥ 2 and positive net every calendar year; roll-adjusted vs unadjusted check on NQ1!; one stop ≤ 10 % of the $1,000 DLL (≈ 2 MNQ at 25 pts, 1 MES at 20 pts).

Sources: Volatility Box ES/NQ; edgeful; Nasdaq Q4-2025 factsheet; SpotGamma; QuantConnect Gao summary; Brusco repos; Mesfin arXiv 2605.04004 / 2605.11423 / 2605.17724; Yu/Rentzler/Wolf SSRN 712168; NY Fed SR 917 and Liberty Street 2026/07; Hasbrouck 2003; Quantitativo; Cboe 0DTE; Dim/Eraker/Vilkov SSRN 4692190; TradingStats ORB; Firm A help (MLL, DLL); quantvps; TradeDisciple; Firm E; TradingView help (1!/2!, roll rule, back-adjust); Sierra Chart forum.
