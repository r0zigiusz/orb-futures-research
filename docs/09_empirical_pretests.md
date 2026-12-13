# 09 — Empiryczne pre-testy kandydatów na 15 latach danych 1-min (2005–2020)

Kod: [`research/data_loader.py`](../research/data_loader.py), [`research/pretests.py`](../research/pretests.py).
Pełne wyniki: `research/results_pretests_{SPX500_USD, NAS100_USD, XAU_USD, SPXUSD_hist}.md`.
Aneksy literaturowe do tej rundy: [A7 ORB warunkowy](appendix/A7_orb_conditional_evidence.md),
[A8 mean reversion](appendix/A8_mean_reversion_evidence.md), [A9 inne edge'e intraday](appendix/A9_other_intraday_edges.md).

## 1. Dane i metoda

| Zbiór | Instrument (proxy) | Okres | Sesje | Źródło |
|---|---|---|---|---|
| SPX (Oanda) | CFD SPX500_USD ≈ ES | 2005-01 → 2020-05 | 3 661 | FutureSharks/financial-data, UTC, tick-volume |
| NAS (Oanda) | CFD NAS100_USD ≈ NQ | 2005-01 → 2020-05 | 3 803 | jw. |
| XAU (Oanda) | CFD XAU_USD ≈ GC | 2006-03 → 2020-05 | 3 526 | jw. |
| SPX (HistData) | CFD SPXUSD ≈ ES | 2010-11 → 2018-12 | 1 923 | HistData, EST bez DST, bez wolumenu |

* Sesja RTH 09:30–16:00 ET; `prev_close` = ostatni close RTH; ATR = 14-dniowy true range (znany na otwarciu);
  reżim zmienności = tercyle 20-dniowej średniej zakresu (`RV`).
* **Wszystko netto** kosztu RT ES/NQ/GC (prowizja + 1 tick slippage/stronę): SPX 0.625 pkt, NAS 0.75 pkt, XAU 0.30 $.
* Stopy wypełniane po cenie po przebiciu (pesymistycznie), targety po limicie; sygnały na close baru.
* **Liczba prób:** ~90 wariantów reguł × 4 zbiory. To jest **eksploracja**, nie test prerejestrowany —
  każdy „ocalały" musi przejść hold-out na prawdziwych danych CME 2021–2026 (§6).

## 2. Tabela zbiorcza (średnia netto w pkt / t / lata dodatnie)

| Reguła | SPX (Oanda) | NAS (Oanda) | XAU (Oanda) | SPX (HistData) |
|---|---|---|---|---|
| T1 late-day momentum, bezwarunkowo | −0.18 (t −1.7, 4/16) | +0.04 (t 0.1, 5/16) | −0.25 (t −8.2, 0/15) | −0.33 (t −3.6, 2/9) |
| T1 … tylko \|ruch\| > 0.5·ATR | +0.30 (t 1.5, 9/16) | +0.72 (t 1.4, 6/16) | −0.23 (t −4.4, 1/15) | −0.11 (t −0.8, 3/9) |
| T1 … tylko górny tercyl RV | +0.33 (t 1.2, 7/15) | **+1.31 (t 1.8, 10/14)** | −0.18 (t −2.6) | −0.20 (t −0.9) |
| T2 fade ruchu 10:00 (k = 0.6, MR-1) | **−1.16 (t −3.3, 4/16)** | **−2.47 (t −2.4, 2/16)** | −0.44 (t −2.6, 4/15) | −0.69 (t −1.7, 2/8) |
| T3 fade gapu 0.25–0.5·ATR (MR-2) | −0.22 (t −1.2, 7/16) | −0.19 (t −0.4, 7/16) | −0.26 (t −2.0, 5/15) | −0.40 (t −2.2, 2/9) |
| T3 fade gapu > 0.75·ATR | +1.66 (t 2.5, 9/16) | +7.66 (t 3.3, 10/16) | −0.37 (t −1.9, 6/15) | −0.74 (t −1.6, 3/8) |
| T3 … > 0.75·ATR i górny tercyl RV | **+5.60 (t 3.2, 6/12)** | **+17.9 (t 3.0, 7/12)** | −0.03 (t −0.1) | −0.67 (t −1.0, 2/7) |
| T4 ORB 15 min, bezwarunkowo | −0.54 (t −3.1, 2/16) | −0.48 (t −1.0, 6/16) | +0.10 (t 0.9, 9/15) | −0.51 (t −2.6, 1/9) |
| T4 ORB 30 min, bezwarunkowo | −0.48 (t −2.6, 3/16) | −0.63 (t −1.3, 5/16) | +0.05 (t 0.4, 8/15) | −0.42 (t −2.0, 1/9) |
| T4 ORB 30 min, gap > 0.5·ATR w kierunku gapu (ORB-3) | **+1.22 (t 2.0, 11/16)** | +2.55 (t 1.3, 11/16) | +0.55 (t 1.8, 9/15) | +0.19 (t 0.3, 4/8) |
| T4 ORB 5 min, szerokość OR ≥ 0.25·ATR | +1.89 (t 1.9, 11/16) | −0.52 (t −0.4, 5/16) | +0.45 (t 0.6, 8/15) | +1.22 (t 0.9, 5/8) |
| T4 ORB 90 min intraday-only (ORB-4) | +0.01 (t 0.1, 7/16) | +0.14 (t 0.3, 7/16) | +0.10 (t 0.9, 9/15) | −0.16 (t −0.7, 1/9) |
| T8 kontynuacja ruchu 10:00 (k = 0.4, do 15:59) | +0.53 (t 1.4, 9/16) | **+2.09 (t 2.0, 11/16)** | −0.00 (t 0.0, 7/15) | −0.25 (t −0.6, 3/8) |
| T8 … k = 0.6, do 15:30 | +0.42 (t 0.8, 11/16) | +1.28 (t 1.0, 11/16) | +0.14 (t 0.6, 8/15) | −0.53 (t −1.0, 4/8) |
| T9 initial balance single-break, hold | **−0.82 (t −4.4, 2/16)** | −1.34 (t −2.6, 0/16) | −0.11 (t −0.9, 6/15) | −0.45 (t −2.0, 1/9) |
| T9 … tylko w stronę open vs ON-midpoint | −0.40 (t −1.5, 4/16) | −0.68 (t −1.0, 4/16) | −0.02 (t −0.1, 8/15) | +0.03 (t 0.1, 4/9) |
| T10 wypełnienie małego gapu wewnątrz zakresu | **−0.43 (t −3.5, 1/16)** | −0.24 (t −0.8, 8/16) | −0.26 (t −2.9, 2/15) | −0.32 (t −2.1, 1/9) |

Statystyki gapów (SPX Oanda, |gap|/ATR → P(wypełnienie do 10:30 / do close)): 0.1–0.25: 55 % / 77 %;
0.25–0.5: 23 % / 52 %; 0.5–0.75: 6 % / 33 %; 0.75–1.0: 3 % / 18 %; > 1.0: 1 % / 9 %. Zgodne z
practitionerskimi 78–88 % dla małych gapów — **ale wysokie fill rate nie daje expectancy** (T10),
bo straty na stopie 1×gap przewyższają małe zyski, a koszt zjada resztę.

## 3. Co zostało sfalsyfikowane (na proxy, 4 zbiory)

1. **Fade ruchu otwarcia o 10:00 (MR-1, Grant–Wolf–Yu)** — ujemne we wszystkich czterech zbiorach
   (t od −1.7 do −3.3). Ścieżki (T6) pokazują, że po ruchu 0.6–1.0·ATR do 10:00 cena **kontynuuje**
   o +0.06…+0.09·ATR do zamknięcia. Efekt z lat 1987–2002 nie istnieje w erze Globex — zgodnie z
   Rentzler–Yu–Wolf (2006) o zaniku odwróceń po wprowadzeniu Globex. **Usuwamy.**
2. **Fade małych/średnich gapów (MR-2, „small-gap fill")** — brutto ≈ 0, netto ujemne wszędzie. **Usuwamy.**
3. **Initial-balance single-break continuation** (ulubieniec practitionerów, A9) — ujemne wszędzie;
   filtr ON-midpoint zmniejsza stratę, nie tworzy zysku. **Usuwamy.**
4. **ORB bezwarunkowy 5/15/30 min** — ujemne (t −2…−3) na indeksach, jak w literaturze. 90-min
   intraday-only ≈ 0: edge z repliki Brusco (ORB-4) pochodził najpewniej z trzymania longów przez noc.
5. **Late-day momentum bezwarunkowo** — brutto dodatnie (+0.4…+0.8 pkt), netto ujemne. Zgodne z A9
   (Rosa 2022: znika OOS; firmtape 2022–26: płasko).
6. **Złoto (XAU)** — żadna reguła nie przebija kosztów; T1 na XAU: t −8. **GC wypada z listy
   intraday**; zostaje ewentualnie jako trend na horyzoncie dni (TSMOM).
7. **NR7 / inside day** jako filtr ORB: usuwa ujemny dryf (≈ 0), nie tworzy zysku. Zgodne z A7.

## 4. Co przeżyło (eksploracyjnie; wymaga hold-outu)

Wspólny mianownik: **każdy ocalały efekt to kontynuacja/ekspansja warunkowana zmiennością na
indeksach**, nie mean reversion i nie wysoki WR. Dokładnie to, co przewidywała literatura (doc 01 pkt 2–3).

| Kandydat | Wynik | Zastrzeżenia |
|---|---|---|
| **G1 „gap-and-go" ORB** (gap > 0.5·ATR, wybicie OR 30 min w kierunku gapu, stop = przeciwna strona OR, exit close) | SPX +1.22 (t 2.0, 11/16 lat), NAS +2.55 (11/16), XAU +0.55 (9/15), Hist +0.19 (4/8) | ~23 sygnały/rok/instrument; skoncentrowane w latach wysokiej vol (2008, 2020); WR 42–54 % |
| **G2 kontynuacja ruchu otwarcia** (\|10:00 − prev close\| > 0.4·ATR, wejście z ruchem, stop 0.5·ATR, exit 15:59) | NAS +2.09 (t 2.0, 11/16), SPX +0.53 (t 1.4, 9/16), Hist −0.25 | ~85 sygnałów/rok; na SPX Hist ujemne → nierozstrzygnięte; WR ~50 % |
| **G3 fade bardzo dużego gapu w reżimie wysokiej vol** (\|gap\| > 0.75·ATR, tercyl 2 RV, target prev close, stop 1×gap, exit 10:30) | SPX +5.6 (t 3.2), NAS +17.9 (t 3.0) | ~6–8 sygnałów/rok; P&L z 2008 i 2020; Hist ujemne; to jest Nagel (reversal w stresie) — wysoka wariancja, tylko małą pozycją |
| **G4 late-day momentum w wysokiej vol** (pozycja 15:30→15:59 w kierunku dnia, tylko górny tercyl RV lub \|ruch\| > 0.5·ATR) | NAS +1.31 (t 1.8, 10/14), SPX +0.30 (t 1.5, 9/16) | 1 trade/dzień w ~1/3 dni; A9: efekt osłabł po 2022 (0DTE) → prawdopodobnie martwy |
| G5 ORB 5 min przy szerokim OR (≥ 0.25·ATR) | SPX +1.89 (t 1.9, 11/16), Hist +1.22 (5/8), NAS ujemne | ~17/rok; niespójne między instrumentami |

**Uwaga o wariancji:** G1–G3 mają WR 40–55 % i prawy ogon. Wg doc 07 wyjścia = time exit / breakeven
po +1R, **nie** ciasne targety. Wg doc 08 przy E ≈ +0.05–0.10R EV konta jest dodatnie, ale
częstotliwość jest niska: portfel G1+G2+G3 na ES+NQ daje ~250 sygnałów/rok ≈ 1/dzień — poniżej
optimum 2–3/dzień z doc 02, więc czas do passu wydłuża się (wybór firmy bez limitu czasu).

## 5. Granica rozdzielczości danych: dwa źródła SPX się nie zgadzają

Na wspólnych latach 2011–2018 Oanda i HistData dają dla tych samych reguł różnice średniej ok.
**0.5–0.6 pkt/trade** (np. late-day \|ruch\| > 0.5: Oanda +0.53, +0.18, +0.32, −0.20, +0.27, −0.59,
−0.56, +0.47 vs HistData −0.64, −0.48, −0.24, −0.72, +0.44, −0.51, −1.06, +2.05). To ~4 błędy
standardowe. Wniosek: **na CFD nie da się rozstrzygnąć efektów rzędu 1–2 ticków ES**, a to
jest dokładnie skala, o którą gramy (doc 08: próg +0.05R = 1 tick). Wszystko w §4 z t < 3 jest w
granicach szumu danych.

## 6. Co dalej — konkretnie

1. **Dane CME.** Databento daje nowym kontom 125 $ kredytu ([databento.com/futures](https://databento.com/futures));
   1-min OHLCV dla ES, NQ, GC z GLBX.MDP3 (kontrakt ciągły po wolumenie, np. `ES.v.0`) za 2010–2026
   mieści się w tym kredycie. To odblokowuje: (a) prawdziwe ceny futures z wolumenem, (b) **2021–2026
   jako hold-out** dla G1–G5, których tu nie widzieliśmy, (c) roll po wolumenie jak u Brusco.
2. **Prerejestracja na hold-out** (zanim spojrzymy na 2021–2026): G1 (30-min OR, gap > 0.5·ATR),
   G2 (k = 0.4, stop 0.5·ATR, exit 15:59), G3 (tylko tercyl 2), z parametrami jak wyżej, bez siatki.
   Próg: E ≥ +0.05R netto, t ≥ 2 na hold-out, ≥ 3 z 5 lat dodatnie. Wszystko inne z §4 = odrzucone.
3. **Profil dryfu** G1/G2 na prawdziwych danych → wybór wyjścia wg doc 07 §3.3.
4. **EV konta** (doc 08) z empirycznym rozkładem G1+G2 na ES+NQ, dla firm bez limitu czasu.

## 7. Aktualizacja listy kandydatów (zastępuje §3 w doc 01 i specyfikacje MR-1/MR-2/ORB-1/ORB-4 w doc 06)

| Status | Kandydat |
|---|---|
| **Aktywne (hold-out 2021–26)** | G1 gap-and-go ORB 30 min · G2 kontynuacja ruchu otwarcia · G3 fade dużego gapu w wysokiej vol (mała pozycja) |
| Warunkowo | G4 late-day momentum w wysokiej vol (prawdopodobnie martwy po 2022) · G5 ORB 5 min szeroki OR |
| Filtry | vol-target ∝ 1/RV · brak wejść FOMC/CPI/NFP · TOM bias long |
| **Odrzucone** | MR-1 fade 10:00 · MR-2 / small-gap fill · IB single-break · ORB bezwarunkowy · ORB-1 NR7 · ORB-4 90-min intraday · late-day bezwarunkowo · wszystko na GC intraday · MR-3 GC |
