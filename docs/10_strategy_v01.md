# 10 — Strategia v0.1: sygnały + silnik ryzyka (na podstawie danych, nie symulacji)

Wyniki źródłowe: [`research/results_exit_study_SPX500_USD.md`](../research/results_exit_study_SPX500_USD.md),
[`results_exit_study_NAS100_USD.md`](../research/results_exit_study_NAS100_USD.md),
[`results_g1_variants.md`](../research/results_g1_variants.md). Kod: `research/exit_study.py`, `research/g1_variants.py`.
Implementacja: [`pine/g1_gap_and_go_orb.pine`](../pine/g1_gap_and_go_orb.pine).

> Status: **in-sample na proxy CFD 2005–2020** (doc 09 §5: rozdzielczość ~0.5 pkt). Wszystkie parametry
> poniżej są zamrożone; hold-out = prawdziwe dane CME 2021–2026. Nie handlujemy przed hold-outem.

> **Aktualizacja (doc 13, hold-out 2022–26 na prawdziwych danych):** ES wypada (E ≈ 0), NQ zostaje; na NQ
> bezwarunkowy ORB30 (128 sygnałów/rok, +0.10R) daje więcej R rocznie niż G1 z filtrem gapu (29/rok, +0.13R).
> Wersja v0.2: tylko NQ, ORB30 bezwarunkowy na funded, ORB15/30 w ewaluacji (doc 11), wyjścia bez zmian.
>
> **Aktualizacja (doc 11):** ewaluację gramy w trybie bold play (hybryda G1/ORB15, cała poduszka, limit na
> poziomie zaliczenia, ≤ 5 dni); ten dokument opisuje tryb **funded** (spokojne G1) i wspólny silnik wyjść.

## 1. Odpowiedź na pytanie „czy mamy strategie?"

Tak: **jedna główna (G1, ES + NQ), jedna pomocnicza (G2, tylko NQ), jedna satelitarna (G3, mała
pozycja)**. Reszta kandydatów została odrzucona na danych (doc 09 §3). ORB — tak, ale tylko w wersji
„gap-and-go": bezwarunkowy ORB jest ujemny netto na 15 latach.

## 2. G1 — gap-and-go ORB (główna)

**Sygnał (decyzja o 09:00 CT / 10:00 ET, raz dziennie):**
```
gap      = (open RTH − poprzedni close RTH) / ATR14(true range RTH)
warunek  = |gap| ≥ 0.5           (NQ: dopuszczalne 0.3 — więcej sygnałów przy tej samej jakości)
OR       = high/low pierwszych 30 min RTH (08:30–09:00 CT); wymagane 0 < szerokość OR ≤ ATR
kierunek = znak gapu (tylko w stronę gapu)
wejście  = stop order na OR high (long) / OR low (short), ważny 09:00–13:30 CT; 1 trade/dzień
```

**Silnik ryzyka (wybrany na danych, tabela §4):**
```
stop początkowy  = przeciwna strona OR  → R = szerokość OR (średnio 8 pkt ES / 24 pkt NQ)
breakeven        = po +1R stop → cena wejścia
wyjście          = 14:59 CT (hold to close). BEZ targetu, BEZ scale-out, BEZ trailingu < 2R
```

**Statystyki (netto 2.5 ticka ES / 3 ticki NQ):**

| | ES (SPX proxy) | NQ (NAS proxy) |
|---|---|---|
| sygnałów / rok | 33 (k = 0.5) | 27 (k = 0.5) · 60 (k = 0.3) |
| E netto | +0.16R = 1.3 pkt | +0.21R = 3.1 pkt (k = 0.3: +0.205R) |
| WR / payoff | 41 % / ~1.9 | 47 % / ~1.6 |
| σ / E/σ | 1.45R / 0.11 | 1.29R / 0.17 |
| lata dodatnie | 12/16 | 14/16 (k = 0.3: 13/16) |
| P(pass) 50K EOD-trail, bootstrap | 61 % | 80 % |

Portfel ES (k = 0.5) + NQ (k = 0.5): **+176R w 16 lat ≈ +11R/rok, najgorszy rok −3.2R, 2008 = +62R
(35 % całości)**. Bez 2008: +7.6R/rok. Z NQ przy k = 0.3: ~+17–19R/rok przy ~95 trade'ach/rok.

## 3. Dlaczego akurat takie wyjścia — profil dryfu po wejściu (dane)

Średnia ścieżka po wejściu w G1 (w R):

| min po wejściu | 5 | 30 | 60 | 120 | 180 | 240 | 300 | 360 |
|---|---|---|---|---|---|---|---|---|
| ES | +0.07 | +0.07 | +0.09 | +0.12 | +0.15 | +0.17 | +0.22 | +0.28 |
| NQ | +0.05 | +0.07 | +0.11 | +0.14 | +0.11 | +0.16 | +0.18 | +0.18 |

Dryf **rośnie do końca sesji** (dzień trendowy po gapie). Wniosek: każdy wcześniejszy time exit
obcina edge (ES: exit 12:00 → +0.03R, 14:00 → +0.07R, 15:30 → +0.10R, 15:59 → +0.18R).
MFE ≥ 1R w 45–50 % trade'ów, MAE ≤ −1R w 34–40 % — stąd breakeven po +1R prawie nic nie kosztuje
(ES −0.02R E) i obniża σ; breakeven po +0.5R obniża WR do 31–37 %, ale daje najwyższe P(pass) na ES (67 %).

## 4. Co robi każda reguła zarządzania pozycją (dane, nie symulacja)

| Reguła | ES: E (R) / E/σ / P(pass) | NQ: E (R) / E/σ / P(pass) | Werdykt |
|---|---|---|---|
| stop 1R, hold do 15:59 | +0.182 / 0.121 / 62 % | +0.183 / 0.138 / 71 % | baza |
| **stop 1R, BE @+1R, hold** | +0.159 / 0.110 / 61 % | **+0.214 / 0.166 / 80 %** | **wybrana** |
| stop 1R, BE @+0.5R, hold | +0.152 / 0.114 / **67 %** | +0.175 / 0.151 / 80 % | alternatywa pod niższą σ |
| stop 0.5R (ciasny), hold | +0.129 / 0.102 / 62 % | +0.183 / 0.166 / 87 % | NQ: warto testować na hold-oucie |
| target 1R | +0.059 / 0.064 / 52 % | +0.089 / 0.100 / 64 % | **szkodzi** (obcina dzień trendowy) |
| target 3R | +0.128 / 0.098 / 56 % | +0.157 / 0.128 / 68 % | gorzej niż hold |
| trailing 0.5R | +0.020 / 0.025 / 36 % | +0.066 / 0.078 / 60 % | **szkodzi** |
| trailing 1R | +0.043 / 0.037 / 37 % | +0.160 / 0.142 / 75 % | ES: szkodzi; NQ: neutralne |
| trailing 2R | +0.160 / 0.112 / 60 % | +0.191 / 0.145 / 72 % | ≈ hold |
| scale-out ½ @+1R + BE, reszta hold | +0.085 / 0.077 / 52 % | +0.141 / 0.136 / 74 % | obniża E o 30–50 % |
| scale-out ½ @+2R, reszta trail 1.5R | +0.107 / 0.088 / 54 % | +0.150 / 0.129 / 70 % | gorzej niż hold |
| stop 2R (szeroki), hold | +0.170 / 0.100 / 53 % | +0.127 / 0.084 / 51 % | więcej pkt, gorsze E/σ |
| time exit 14:00 | +0.069 / 0.052 / 44 % | +0.118 / 0.097 / 58 % | szkodzi |

To jest dokładnie to, co przewidywał silnik syntetyczny (doc 07) dla profilu „mixture": **edge jest
w prawym ogonie i w popołudniu; zarządzanie pozycją ma go nie obcinać, a nie „dodawać".** Przewaga z
risk managementu, o którą pytasz, polega tu na trzech rzeczach: (1) nie brać targetu, (2) breakeven po
+1R (zamiast trailingu), (3) sizing i limity na poziomie konta (§6). Reszta „aktywnego" zarządzania
(scale-out, ciasny trailing, wcześniejsze zamykanie) kosztuje 30–90 % edge'u.

## 5. G2 i G3 (pomocnicze)

* **G2 kontynuacja ruchu otwarcia — tylko NQ.** |10:00 ET − prev close| ≥ 0.4·ATR → z ruchem o 10:00,
  stop 0.5·ATR, BE @+0.5R, hold do 15:59. ~85 sygnałów/rok, E +0.06R, WR 38–50 %, 10–11/16 lat.
  Na ES E +0.03R → nie handlujemy. Rola: częstotliwość (doc 02 pkt 3), ale tylko jeśli hold-out potwierdzi.
* **G3 fade bardzo dużego gapu w wysokiej vol — satelita.** |gap| > 0.75·ATR **i** RV w górnym tercylu:
  fade od 09:30 ET do prev close, stop 1×gap, exit 10:30. 6–8/rok, E +0.5–1R, ale 2008/2020 = większość
  zysku i drugie źródło SPX tego nie potwierdza. Pozycja ≤ ½ standardowej. Może zostać odrzucone.
* Dni FOMC/CPI/NFP: brak wejść G2/G3; G1 zostaje (gap po danych to często najlepsze dni — do sprawdzenia
  na hold-oucie, osobna kolumna w raporcie).

## 6. Silnik ryzyka na poziomie konta (z doc 07/08, skalibrowany pod G1)

```
R ($)             = min( 0.12 × DLL , D/8 )                     50K EOD-trail: min(120, 250) = 120 $ w ewaluacji
kontrakty         = floor( R / (R_pkt × wartość_pkt) )           ES: OR 8 pkt × 50 $ = 400 $/kontrakt → MES: 120/40 = 3 MES
                                                                  NQ: OR 24 pkt × 20 $ = 480 $ → MNQ: 120/48 = 2 MNQ
funded po locku   = R → D/6 … D/5 (330–400 $)                   doc 08: EV rośnie ~liniowo z R przy E > 0
dzienny limit     = brak nowych wejść po −0.6 × DLL; max 1 trade G1 + 1 trade G2 / instrument / dzień
consistency       = przy 1–2 trade'ach/dzień i R ≤ D/8 najlepszy dzień ≤ 3R ≪ 40 % × 12R  → bez ryzyka reguły
vol-target        = kontrakty × min(1, RV_target / RV_20d)  (opcjonalnie; G1 działa w każdym tercylu poza środkowym)
firma             = bez limitu czasu, EOD-trail (Firm C / Firm D / Firm A pod nadzorem) — G1 daje ~1 trade/2 dni,
                    więc firma z 30-dniowym zegarem (doc 08 archetyp B) jest wykluczona
```

Oczekiwany czas do passu (T = 12R, E ≈ +0.17R, ~95 trade'ów/rok ES+NQ): mediana ~8–9 miesięcy przy
R = D/8; przy R = D/6 ~6 miesięcy kosztem P(pass) (doc 02 pkt 4). Miesięczna opłata × 8 ≈ 400 $ — mieści
się w EV z doc 08 (E = +0.10–0.20R → +4–8 tys. $/rok), ale to jest wolna gra, nie szybka.

## 7. Czego jeszcze NIE wiemy (i jak to sprawdzimy)

1. **Czy G1 działa po 2020** (0DTE, inna mikrostruktura). Hold-out 2021–2026 na danych CME (Databento).
2. **Prawdziwe fill'e**: wejście stop-orderem na poziomie OR w dniu z gapem — slippage może być > 1 tick.
   Test: forward na demo Tradovate ≥ 20 sygnałów, porównanie z backtestem.
3. **Korelacja ES/NQ**: sygnały G1 padają w te same dni (gap indeksowy) → dwa konta/instrumenty to ~1.5
   niezależnego zakładu, nie 2. Sizing łączny liczyć jak dla jednego instrumentu × 1.5.
4. **Rozdzielczość danych**: różnica ~0.5 pkt między feedami (doc 09 §5) jest tego samego rzędu co E na ES
   (1.3 pkt). NQ (3.1 pkt) jest wyraźniej ponad szumem — dlatego **NQ jest instrumentem pierwszym dla G1**,
   wbrew wstępnej ocenie z doc 05.
