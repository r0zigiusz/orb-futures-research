# 14 — Test wariantu „ORB30 / SL na przeciwną stronę / TP = pół ORB / flat 15:00 ET"

> **Korekta po audycie:** 53,5% zdawalności i wyliczone na tej podstawie EV nie są wiarygodną estymacją; model łączy TP 0,5R z ruchem po wyjściu. Kontrolne wyniki sygnałów i szczegóły: [audyt 18](18_independent_audit.md). Poniżej zachowano historyczną analizę.

> **Nowe obliczenia:** [ORB v3 — poprawki i pełny raport](19_validated_analysis.md). Ten dokument zachowuje dawne wyniki; nie używać ich do prognoz wypłat.

Kod: [`research/orb_variants.py`](../research/orb_variants.py), kontrola czasu: [`research/dst_check.py`](../research/dst_check.py).
Dane: NQ1! i ES1! 5-min XI 2021 → IX 2026 (prawdziwe, TradingView) + proxy NAS100/SPX500 1-min 2005–2020.
Wszystko netto: NQ 3 ticki RT, ES 2.5 ticka RT. Wypełnienia intrabar **pesymistycznie** (stop przed targetem).

## 0. Zmiana czasu — sprawdzone, jest OK, ale „21:00" to pułapka

Dane są indeksowane w strefie `America/New_York`, więc DST jest obsłużony automatycznie: **1193 z 1239 sesji
ma dokładnie 78 świec 5-min**, pierwsza zawsze 09:30 ET, ostatnia 15:55 ET; 45 pozostałych to półdniówki
świąteczne (42 świece, koniec 12:55 ET). W oknach przełączania czasu w USA (marzec, listopad) liczba świec
się nie zmienia — czyli żadna sesja nie jest przesunięta.

**Ale „21:00" czasu polskiego nie jest stałą godziną:**

| data | 15:00 ET (godzina przed zamknięciem) = w Polsce | zamknięcie 16:00 ET = w Polsce |
|---|---|---|
| styczeń, czerwiec, grudzień | **21:00** | 22:00 |
| 10–29 marca (USA już po zmianie, Europa jeszcze nie) | **20:00** | 21:00 |
| 25 X – 1 XI (Europa już po zmianie, USA jeszcze nie) | **20:00** | 21:00 |

Przez ~5 tygodni w roku różnica wynosi godzinę. Dlatego w Pine wszystko jest zakotwiczone w **czasie
giełdowym (ET)**, nigdy w polskim. W backteście to samo. Gdybyśmy kodowali „21:00 Warszawa", te 5 tygodni
handlowalibyśmy godzinę za wcześnie albo za późno.

## 1. Specyfikacja wyjściowa na NQ 2022–2026 (1 168 trade'ów, ~1 dziennie)

| | wynik |
|---|---|
| E netto | **+3.11 pkt = +0.032R** (≈ $62 na NQ, $6.2 na MNQ) |
| t-stat | +1.67 |
| Win rate | **66.3 %** |
| Wyjścia | TP 62 % / stop 25 % / czas 13 % |
| Średni R (szerokość ORB) | 127 pkt = $2 540 na NQ, $254 na MNQ |
| Lata dodatnie | 5/6 (2026 −0.022R) |

**Skąd bierze się zysk:** stosunek TP do stopów wynosi 62:25 = 2.48:1, a przy TP 0.5R i SL 1R wystarczy
2:1. Wyjścia czasowe są netto stratne (średnio −0.17R), więc cały edge siedzi w tym, że wybicie ORB
częściej dochodzi do połowy zakresu niż wraca na drugą stronę.

## 2. Ale każde poluzowanie TP daje więcej (NQ, te same 1 168 dni)

| TP | E (R) | t | WR | E/σ |
|---|---|---|---|---|
| 0.25R | +0.008 | 0.58 | 79 % | 0.017 |
| **0.5R (Twój)** | **+0.032** | 1.67 | **66 %** | 0.049 |
| 0.75R | +0.050 | 2.24 | 59 % | 0.065 |
| 1.0R | +0.063 | 2.51 | 55 % | 0.073 |
| 1.5R | +0.069 | 2.43 | 50 % | 0.071 |
| 2.0R | +0.071 | 2.35 | 49 % | 0.069 |
| **brak TP, flat 15:55** | **+0.093** | **2.73** | 47 % | **0.080** |

TP = 0.5R kosztuje **2/3 expectancy**. I to nie jest przypadek jednego okresu: na wszystkich czterech
zbiorach (NQ, ES, proxy NAS, proxy SPX) wersja bez TP ma wyższe E niż wersja z TP 0.5R.

Inne parametry na specyfikacji wyjściowej:
* **flat 15:00 ET jest dobrym wyborem** — 15:30 daje +0.037R, 15:55 +0.034R, 14:00 tylko +0.025R. Różnice małe.
* **OR 30 min bije OR 15 min** (+0.032 vs +0.015R). OR 60 min z TP 0.5R: +0.041R, t 2.45 — wart testu.
* **Breakeven po +0.25R niszczy strategię**: E spada do +0.010R, WR z 66 % na 41 %. Nie dodawać.
* **Filtr trendu 20-dniowego podwaja edge**: tylko wybicia zgodne z trendem +0.061R (t 2.29, WR 70 %),
  przeciw trendowi −0.003R. Ten sam filtr wygrał w hold-oucie z doc 13.

## 3. Dlaczego mimo to wyjściowa intuicja jest trafna — ale tylko dla ewaluacji

Policzyłem programowaniem dynamicznym P(zdanie w ≤ 5 dni) przy 1 trade/dzień i sizingu od poduszki:

| Wariant NQ | sygnał/dzień | E (R) | WR | **P(pass ≤ 5 d)** | Wartość konta funded 12 mies. |
|---|---|---|---|---|---|
| **SPEC: TP 0.5R, flat 15:00** | 98 % | +0.032 | 66 % | **53.5 %** | $1 461 |
| TP 1R, flat 15:00 | 98 % | +0.063 | 55 % | 46.6 % | $2 319 |
| bez TP, flat 15:55 | 98 % | +0.093 | 47 % | 40.4 % | **$2 756** |
| TP 1R + filtr trendu | 49 % | +0.114 | 59 % | 39.7 % | $2 551 (71 % kont dochodzi do wypłaty) |

**Specyfikacja wyjściowa jest najlepsza do zdania konta (53.5 % w 5 dni, o 13 punktów procentowych więcej niż
wersja bez TP) i najgorsza do zarabiania na funded.** Wysoki WR przy małych wygranych lepiej się składa
pod barierą i terminem; duże wygrane przy 47 % WR częściej zabijają konto, zanim dowiozą target.

To dokładnie ta dwufazowość, o którą prosiłeś. Zalecenie:
* **ewaluacja:** ORB30, SL przeciwna strona, **TP 0.5R**, flat 15:00 ET, sizing od poduszki — Twój wariant bez zmian;
* **funded:** ORB30, SL przeciwna strona, **TP 1R + filtr trendu 20-d** (albo bez TP), flat 15:55, R = D/6.

EV na próbę = 0.535 × $2 551 − $120 fee ≈ **+$1 245** (przy geometrii T/D = 1.2 nawet +$1 440).

## 4. Czego ten test NIE potwierdza — i to jest najważniejsze

Ta sama specyfikacja na czterech próbach:

| próba | okres | n | E (R) | t | WR | lata > 0 |
|---|---|---|---|---|---|---|
| **NQ (prawdziwe)** | 2021-11 → 2026-09 | 1 168 | **+0.032** | +1.67 | 66 % | 5/6 |
| ES (prawdziwe) | 2021-11 → 2026-09 | 1 173 | +0.000 | +0.00 | 67 % | 2/6 |
| NAS proxy | 2005-01 → 2020-05 | 3 742 | **−0.040** | **−3.74** | 64 % | 4/16 |
| SPX proxy | 2005-01 → 2020-05 | 3 613 | **−0.095** | **−8.47** | 66 % | 2/16 |

Dwie rzeczy naraz:

1. **Win rate 64–67 % jest strukturalnie stabilny** przez 15 lat i 4 zbiory. To własność geometrii
   (TP = połowa zakresu, SL = cały zakres), nie edge'u. Na to można liczyć.
2. **Sam edge istnieje tylko na NQ po 2021.** Na 15 latach proxy ta strategia traci, i to istotnie.
   Wersja bez TP na proxy też traci — więc to nie wina TP, tylko tego, że wybicia ORB na indeksach
   nie zarabiały w latach 2005–2020, a zaczęły na NQ po 2021.

Konsekwencja dla EV konta (P(pass) × wartość funded − fee):

| próba | P(pass ≤ 5 d) | wartość funded | EV/próbę |
|---|---|---|---|
| NQ 2022–26 | 53.5 % | $2 807 | **+$1 380** |
| ES 2022–26 | 55.9 % | $2 037 | +$1 018 |
| NAS proxy 2005–20 | 57.6 % | $384 | +$101 |
| SPX proxy 2005–20 | 56.8 % | $287 | +$43 |

**P(pass) jest prawie niezależne od edge'u** (54–58 % wszędzie, nawet przy E < 0) — bo wynika z geometrii
bariery i sizingu, nie z przewagi. Cała wartość siedzi w koncie funded, a ta zmienia się 10-krotnie
w zależności od tego, czy edge jest prawdziwy. Innymi słowy: **zdawanie kont będzie działać niezależnie
od tego, czy mamy przewagę; zarabianie na nich — nie.**

## 5. Wniosek (historyczny, przed audytem)

Specyfikacja wyjściowa nadaje się do ewaluacji na NQ, ale **należy traktować 2026 (−0.022R) i ujemne
proxy jako realne ryzyko, że edge na funded jest bliski zeru**. Dlatego:
* nie skalować na wiele kont przed 2 cyklami wypłat,
* na funded użyć wariantu z filtrem trendu (71 % kont dochodzi do wypłaty vs 47–60 % bez filtra),
* forward test na demo przez 20+ sesji porównać z tabelą z §1 (oczekiwane: WR 64–68 %, TP ~62 %, stop ~25 %).
