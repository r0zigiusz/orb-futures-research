# 04 — Plan badań i kamienie milowe

> **Stan po doc 10:** strategia v0.1 = G1 (ES+NQ) z wyjściem BE@+1R + hold to close, Pine gotowy
> (`pine/g1_gap_and_go_orb.pine`). Następny krok: hold-out 2021–2026 na danych CME, potem test zgodności
> Pine vs Python i forward na demo.
>
> **Stan po doc 09:** pre-testy na darmowych danych CFD 2005–2020 zrobione; lista kandydatów to G1–G5 z
> doc 09 §7 (MR-1/MR-2/ORB-1/ORB-4/IB/small-gap odrzucone). Hold-out = 2021–2026 na danych CME.

## Faza 0 — infrastruktura (tydzień 1)

- [ ] **Dane 1-min ES, NQ (i GC), 2010–2026, z wolumenem.** Rekomendacja: **Databento** —
  125 $ darmowego kredytu na nowe konto wystarcza na OHLCV-1m dla trzech symboli (GLBX.MDP3,
  kontrakt ciągły po wolumenie). Alternatywa: FirstRate Data (paczki), Kibot, PortaraCQG.
  Dane dzienne VIX i VIX3M: CBOE (darmowe CSV).
- [ ] Loader + budowa kontraktu ciągłego **po wolumenie** (nie po dacie wygaśnięcia),
  back-adjust addytywny; to samo, co B-ADJ w TradingView, żeby wyniki się zgadzały.
- [ ] Silnik backtestu w Pythonie odtwarzający semantykę Pine: sygnał na close baru,
  fill na open następnego, stop/target intrabar z wariantem pesymistycznym, koszty
  2.5 ticka RT ES / 3 ticki GC.
- [ ] Rejestr prób (`research/trials.csv`): każda uruchomiona specyfikacja z
  parametrami i wynikiem — wejście do deflated Sharpe.

## Faza 1 — prerejestracja (przed dotknięciem danych)

Dla każdego kandydata C1–C5 (doc 01 §3) spisujemy w `research/prereg/Cx.md`:
hipoteza + mechanizm, dokładna reguła, parametry **z literatury**, dozwolona siatka
(≤ 10 wariantów), metryki i próg akceptacji, podział danych.

**Podział danych (stały dla całego projektu):**
- in-sample: 2016-01 → 2021-12
- walk-forward: 2022-01 → 2024-12 (roczne okna, parametry z poprzednich 3 lat)
- hold-out: 2025-01 → 2026-08 — dotykany **raz**, na końcu

**Prerejestrowane specyfikacje:** ORB-1/2/3 i MR-1/2/3 z doc 06 (parametry z literatury),
C1 late-day momentum z doc 01, wyjścia i sizing z doc 07 §5. Siatka ≤ 10 wariantów na kandydata.

**Próg akceptacji (wszystkie naraz):**
1. E ≥ +1 tick netto/trade (ES, R = 20 ticków → +0.05R) po kosztach z doc 03, na walk-forward; cel +2 ticki (doc 08 §3 pkt 2)
2. t-stat expectancy ≥ 3.0 (Harvey–Liu–Zhu) lub Deflated Sharpe p < 0.05 przy
   zalogowanej liczbie prób
3. dodatni wynik w ≥ 4 z 5 lat walk-forward + hold-out
4. Sharpe na trade E/σ ≥ 0.15 i WR ≥ 55 % (profil prop, doc 02)
5. ≥ 400 trade'ów w próbie
6. wynik nie zależy od pojedynczego roku (żaden rok > 50 % P&L)

## Faza 2 — testy (tygodnie 2–4)

| Krok | Co | Wynik |
|---|---|---|
| 2.1 | C1 late-day momentum ES: replikacja Gao/Baltussen na naszych danych, cały okres, bez filtrów | czy efekt w ogóle jest po 2021 |
| 2.2 | C1 + filtr zmienności (górny tercyl RV_{t−1} / ATR > k·koszt) | E, WR, t per reżim |
| 2.3 | C2 opening-move reversal ES: replikacja Grant–Wolf–Yu | jw. |
| 2.4 | O1 overlay vol-target na C1/C2 | zmiana E/σ i max DD |
| 2.5 | C4 TOM jako filtr kierunku | inkrement E |
| 2.6 | C3 ORB jako benchmark „anty-prop" | porównanie profilu |
| 2.7 | C5 GC session-trend | czy dokłada trade'y/dzień bez psucia E/σ |
| 2.8 | Monte Carlo (doc 02) na **empirycznym** rozkładzie trade'ów zwycięzcy | P(pass), dobór R i liczby kontraktów pod konkretną firmę |
| 2.9 | Ten sam zestaw (C1, C2/MR-1, C3/ORB-1) na **NQ** i **GC** z ich kosztami (doc 05) | E/σ na $ drawdownu per instrument; czy NQ dokłada, czy psuje |
| 2.10 | **Profil dryfu** każdego kandydata: średnia ścieżka P&L po wejściu (kosze 5-min), MFE/MAE | wybór rodziny wyjść wg doc 07 §3.3 |
| 2.11 | Reguły wyjścia na danych: time exit vs BE@+1R vs trailing 1R vs target (siatka z doc 07 §5) | E/σ, P(pass) przez MC z empirycznego rozkładu |
| 2.12a | **EV konta** (doc 08) na empirycznym rozkładzie trade'ów i prawdziwych regułach wybranej firmy; decyzja „grać / nie grać" wg progu q > 38 % | EV, p5, liczba prób/rok |
| 2.12 | Sizing: cushion vs stały vs ½-do-bufora na empirycznym rozkładzie, dla geometrii 2–3 firm (limit czasu / DLL / consistency) | wybór firmy + reguły sizingu |

## Faza 3 — Pine i weryfikacja zgodności (tydzień 5)

- Implementacja zwycięzcy w `pine/` na szablonie `template_propfirm_guards.pine`.
- Test zgodności: lista trade'ów Python vs TradingView (Deep Backtesting, B-ADJ on,
  Bar Magnifier) — akceptacja, gdy ≥ 95 % trade'ów zgodnych co do kierunku i dnia,
  a różnica P&L < 5 %.
- Paper trading przez webhook na koncie demo Tradovate ≥ 20 sesji, porównanie
  fill'i live vs backtest (realny slippage).

## Faza 4 — prop (po fazie 3)

- Wybór firmy wg doc 03 §1–2, pisemne potwierdzenie polityki automatów.
- Ewaluacja 50K z R dobranym z kroku 2.8 (start: R ≈ 4–5 % drawdownu).
- Log P&L per dzień, kontrola consistency rule, decyzja o skalowaniu po 1. wypłacie.

## Otwarte decyzje projektowe (stan na początek badania)

1. **Źródło danych 1-min** (Databento vs FirstRate) — bez tego faza 1 się nie zaczyna.
2. **Plan TradingView** — Premium jest praktycznie wymagany (Bar Magnifier, Deep
   Backtesting, webhooki). Alternatywa: cały backtest w Pythonie, Pine tylko do
   egzekucji.
3. **Archetyp firmy** — wpływa na geometrię (typ DD, DLL, consistency), którą
   wstawiamy do Monte Carlo w kroku 2.8.
4. **ES sam vs ES + GC** — GC dokłada częstotliwość (doc 02 pkt 3), ale dokłada też
   ryzyko eventowe i depozytowe.
