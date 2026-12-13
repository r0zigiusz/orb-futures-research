# ORB v3 — analiza sygnału i ekonomiki pięciu kont 150K

Data raportu: 13 września 2026. Dane do 11 września 2026.


## 1. Co wynika z badania

ORB ma dodatni wynik na całej badanej historii, ale nie mamy jeszcze potwierdzenia trwałej przewagi. Zamrożony wariant TRAIL 1R słabnie od 2025 r. Bazowy model pięciu kont daje ujemną średnią gotówkę netto po 250 sesjach. Utrzymywanie ryzyka do 450 USD poprawia wynik, lecz nie wystarcza w nowszym okresie. Regulamin jest hipotetyczny: nie wskazano konkretnej firmy i planu.


## 2. Gotówka z pięciu kont: podstawowy wynik

| Historia losowania | EV netto / 5 kont | Mediana | P(zysk netto) | P(jakakolwiek wypłata) | Przedział wyników 5–95% |
| --- | --- | --- | --- | --- | --- |
| Cała: XI 2021–IX 2026 | -1 657 USD | -3 250 USD | 22.4% | 31.2% | -10 000 USD → 15 855 USD |
| Nowsza: I 2025–IX 2026 | -4 574 USD | -4 500 USD | 7.4% | 11.9% | -10 000 USD → 2 211 USD |

![Bazowy sizing, 250 sesji, pięć dokładnych kopii.](figures/06_cash_fan.png)

Bazowy sizing, 250 sesji, pięć dokładnych kopii.

![Rozkład gotówki netto, pełny zakres.](figures/07_distribution.png)

Rozkład gotówki netto, pełny zakres.


## 3. Jawny kontrakt symulacji

| Parametr | Przyjęte znaczenie |
| --- | --- |
| Kontrakty i dane | Sygnały z NQ1! 5 min; wycena i całkowite sztuki MNQ. ES1! / MES jako osobne porównanie. |
| Nominał / realna geometria | 150 000 USD na konto; drawdown D=4 500 USD; target eval=9 000 USD. Nominał nie jest budżetem straty. |
| Limit konta | Floor=min(HWM−4 500, +100). HWM aktualizowany EOD; naruszenie floor sprawdzane również w trakcie pozycji. |
| Koszt handlu | MNQ 3,30 USD RT / sztukę: 0,65 USD prowizji na stronę i 2 ticki poślizgu na stronę. MES 6,30 USD RT. |
| Eval | Maks. 5 sesji; ryzyko 90% bufora po rezerwie 50 USD; po timeout nowa płatna próba. Jedna transakcja na sesję. |
| Funded | Od następnej sesji po pass. Ryzyko=min(450 USD, 10% bufora po rezerwie). Bez automatycznej zmiany sygnału. |
| Sizing | q=floor(budżet / (R punktowe × 2 USD + 3,30 USD)), maks. 150 MNQ na konto; q=0 oznacza brak wejścia. |
| Opłaty | Eval 250 USD, aktywacja 150 USD; budżet opłat 2 000 USD / konto, czyli 10 000 USD / pięć kopii. |
| Wypłaty | Bufor 4 600 USD ponad start; min. 500, maks. 2 500 USD brutto na wypłatę; trader otrzymuje 90%. |
| Dni i consistency | Co najmniej 5 dni z zyskiem ≥100 USD; najlepszy dzień ≤40% zysku cyklu. Reset licznika po wypłacie. |
| Brak modelowanych opłat / ograniczeń | Brak abonamentu, podatków, kosztów kopiarki, reguł news/inactivity ani opóźnienia zatwierdzania wypłat. Nie potwierdzono dopuszczalności automatyzacji czy limitu 150 MNQ w danej firmie. |

Wypłata odejmuje pełną kwotę brutto od salda; trader otrzymuje 90%. Zatrzymany bufor nie jest gotówką. Limit opłat jest założeniem modelu, nie deklaracją budżetu użytkownika.


## 4. Co dokładnie zostało przetestowane

OR: 09:30–10:00 America/New_York; stop-entry jeden tick poza OR; przeciwległy SL; R=szerokość OR+tick; jedno pierwsze dozwolone wybicie w [10:00,14:30). Eval bez filtra, flat 15:00 ET. Funded tylko kierunek poprzedniego close względem poprzednich 20 close, flat 15:55. TP 0,5R różni się o część ticka od dosłownego pół OR.

SL/TP działa także na świecy wejścia. Ścieżka nearest-extreme plus scenariusze HL/LH; luki po otwarciu; trailing od następnej świecy; MFE kończy się wraz z pozycją. OHLC nie daje rzeczywistej kolejności ticków.

TradingView: 340000 świec/instrument, 1204 sesje, 1203 kompletne, 1194 standardowe długości. Skrócone sesje aktualizują cechy i zegar eval, lecz nie handlują. Nie zweryfikowano roll-adjustment ani filli MNQ na podstawie NQ.

DST obsługuje America/New_York. 10 marca 2025 otwarcie w Warszawie 14:30, 31 marca 15:30. Flat 15:00 ET nie jest stale 21:00 PL.


## 5. Sygnały i odporność w czasie

| Wyjście | Cała historia | WR całość | Do 2024 | Od 2025 | 95% CI od 2025 | Transakcje od 2025 |
| --- | --- | --- | --- | --- | --- | --- |
| HOLD · bez TP | +0.096 R | 49.0% | +0.122 R | +0.048 R | [-0.081, +0.200] R | 274 |
| TP 1R | +0.070 R | 56.0% | +0.093 R | +0.029 R | [-0.079, +0.161] R | 274 |
| TRAIL 1R | +0.083 R | 55.0% | +0.132 R | -0.008 R | [-0.117, +0.136] R | 274 |

Żaden przedział od 2025 nie leży w całości powyżej zera. WR to nie edge; idealne +0,5R/−1R potrzebuje 66,7% wygranych przed kosztami.

![R netto, nie gotówka konta.](figures/01_signal.png)

R netto, nie gotówka konta.

![Przedziały bootstrap 95%, bez korekty selekcji.](figures/02_intervals.png)

Przedziały bootstrap 95%, bez korekty selekcji.

![Średnie roczne.](figures/03_years.png)

Średnie roczne.


## 6. Szybkie ewaluacje: bez fikcyjnego MFE

Wybór na danych do 2024: E2_account_target, ryzyko 90% bufora. Cel konta może zamknąć pozycję tylko przed jej rzeczywistym SL/TP/time-exit. Pięć sesji obejmuje także dni bez transakcji. Maksymalizacja pass nie jest globalną optymalizacją EV całego cyklu.

![P(pass jednej próby ≤5 sesji), 4000 symulacji na komórkę.](figures/04_evaluation.png)

P(pass jednej próby ≤5 sesji), 4000 symulacji na komórkę.


## 7. Risk engine: poprawa i jej cena

TRAIL 1R wybrano według wypłat na danych do 2024 przy 450 USD. Bazowy sizing=min(450,10% bufora po rezerwie 50). Dodatkowy wariant=min(450,cały bufor po rezerwie 50). Zero zgonów funded nie oznacza braku ryzyka: q może spaść do 0, a bezczynność nie jest karana przez model.

| Scenariusz | EV /5 kont | Mediana | P(zysk) | Transakcje funded/konto | Pominięte przez sizing | Funded bez trade ≥20 sesji |
| --- | --- | --- | --- | --- | --- | --- |
| all_block20 | -1 657 USD | -3 250 USD | 22.4% | 105.9 | 30.2 | 2.1% |
| recent_block20 | -4 574 USD | -4 500 USD | 7.4% | 66.8 | 56.9 | 8.7% |
| all_funded_fixed450 | 1 683 USD | -2 000 USD | 41.3% | 122.0 | 14.1 | 8.8% |
| recent_funded_fixed450 | -2 155 USD | -3 250 USD | 23.4% | 93.7 | 30.0 | 19.3% |

![Konto już funded, bez kosztu uzyskania.](figures/05_funded.png)

Konto już funded, bez kosztu uzyskania.

![Wrażliwość na sizing i długość symulacji.](figures/08_risk_horizon.png)

Wrażliwość na sizing i długość symulacji.

Średnie zatrzymane saldo zysku aktywnych 5 kont: 9 976 USD pełna historia, 1 996 USD nowsza. To nie jest otrzymana gotówka.


## 8. Koszty, ścieżka świecy i czas do wypłaty

Średnie wypłaty / opłaty pięciu kont: pełna historia 3 417 USD / 5 074 USD; nowsza 1 054 USD / 5 628 USD. Mediana do pierwszej wypłaty: 152.5 / 137.0 sesji, wyłącznie w ścieżkach, które ją otrzymały.

Przy bazowym sizingu EV 500/750 sesji: pełna historia 6 400 USD / 16 439 USD; nowsza -3 016 USD / -1 906 USD. Ujemny rok nie dowodzi ujemnego EV całego życia; dodatni długi bootstrap nie dowodzi trwałości edge.

![Wrażliwość pojedynczych parametrów; kreski to błąd MC, nie pewność rynku.](figures/09_sensitivity.png)

Wrażliwość pojedynczych parametrów; kreski to błąd MC, nie pewność rynku.


## 9. Co Monte Carlo potwierdza, a czego nie

4000 ścieżek/scenariusz. Bloki 5/20/60 sesji; eval i funded te same daty;5 kont to dokładne kopie. E[ΣX]=5E[X], SD=5σ, var=25σ²; kopiowanie nie zwiększa P(zysku).

Selekcja do 2024, ocena od 2025 retrospektywna — te dane były już oglądane. Przedziały nie korygują całej historii prób; Deflated Sharpe nie został obliczony bez pełnego rejestru. Bootstrap zakłada powtarzalność bloków, nie dowodzi przyszłego edge. Nie modeluje zmiany zasad, utraty edge, opóźnień wypłat ani wpływu750MNQ na fill. Całe koszty likwidacji są rezerwowane w equity przy wejściu. EV dotyczy otrzymanych wypłat minus opłaty.


## 10. ES jako drugie źródło sygnałów

Korelacja NQ/ES na tych samych datach dla TRAIL 1 wynosi0.579. To osobne sygnały, nie symulacja wspólnego konta.

| variant | mean_R | WR | CI_low | CI_high |
| --- | --- | --- | --- | --- |
| ES1_F0_hold | +0.009 | 45.7% | -0.126 | +0.157 |
| ES1_F1_tp1 | -0.085 | 49.5% | -0.191 | +0.025 |
| ES1_F2_trail1 | -0.086 | 47.8% | -0.183 | +0.031 |

![Wynik dzienny netto, całkowite micro.](figures/10_dependence.png)

Wynik dzienny netto, całkowite micro.


## 11. Poprawki kodu i status Pine

| Obszar | Zmiana |
| --- | --- |
| MFE po zamknięciu | Każda ścieżka kończy się w faktycznym SL/TP/time-exit; cele konta sprawdzane tylko wcześniej. |
| Bariera konta | Kontrola kolejności cen intraday, także gdy HWM aktualizuje się EOD. Późniejszy profit nie ratuje wcześniejszego breach. |
| Kontakty / instrumenty | Pięć kont = identyczne kopie; porównanieES / NQ po wspólnych datach. |
| Timing i luki | Flat na zamknięciu właściwej świecy, SL na świecy wejścia, gapfill po otwarciu, deadline wejść wyłączny. |
| Sizing i cashflow | Brak wymuszania1 micro; pełne fee/aktywacje,5 dni, wypłaty odejmowane od equity, dodatni lockfloor. |
| Stare modele | APIs DP oparte wyłącznie na MFE oraz stare symulatory kont wyłączone z błędem wskazującym v3. Historyczne raporty zachowane i oznaczone. |
| Pine | Bracket wraz ze zleceniem wejścia, OCA, anulowanie przed close_all, cash reset i kalendarz, brak wejścia przy q=0. |

27 testów regresji przechodzi. Pinev3: przegląd statyczny, brak potwierdzonej kompilacji / parytetu z Pythonem. Bez live i automatycznego ledgeru payoutów/resetów; jedna ewaluacja w trybie eval; kalendarz2021–2027. BarMagnifier, limity i luki mogą zmienić fille. To nie jest gotowy system handlu live.


## 12. Gdzie szukać kolejnej przewagi

| Priorytet | Obszar | Konkretny następny test |
| --- | --- | --- |
| 1 · wykonalność | Konkretny regulamin150K + rzeczywiste koszty | Zamrozić floor, consistency, limit micro, news, automatykę, inactivity, fee i wypłaty przed następnym wyborem strategii. |
| 2 · sygnał | ORB 30 bez dalszej siatki TP | HOLD, TP 1,TRAIL 1 zachować jako3 benchmarki. Zarejestrować proste filtry szerokośćOR / wcześniejszyATR oraz względny wolumen OR; progi wyłącznie na treningu. |
| 3 · risk | 450 USD vs część bufora | Dwa warianty już zbadane. Następny test: wymagane minimum bufora po wypłacie i zasada kończenia nieaktywnych kont. Nie podmieniać wyników po zobaczeniu oceny. |
| 4 · pozycja | BE / częściowy TP / trailing | Plan eksperymentu:BE przy +1R; realizacja części przy +1R i reszta TRAIL 1. Każda noga z całkowitymi micro i własnym kosztem; gdyq=1, osobna z góry ustalona reguła. Tych scale-outów tutaj nie przetestowano. |
| 5 · niezależna hipoteza | Momentum końcówki według Baltussen | Kierunek ruchu od poprzedniego close do 15:30, wejście po informacji, wyjście 15:55/16:00 zgodnie z firmą. Osobny model i koszty; brak wyników tej strategii w obecnym raporcie. |
| 6 · alternatywa | MR po nieudanym ORB / niska vol | Sygnał dopiero po zamknięciu z powrotem wOR; zmienność z wcześniejszych danych. Hipoteza badawcza, nie gotowy setup z literatury. Nie utożsamiać niskiego VIX z dodatnim EV. |
| 7 · potwierdzenie | Drobniejsze dane i nowy okres | Zweryfikować sporne fille na1 min / tick z TradingView, sprawdzić rolowanie, porównać listę transakcji Python/Pine. Następne niewidziane dane i papertrading; brak korzystnego wyniku ma kończyć próbę, nie uruchamiać nieskończony tuning. |

### Literatura i dokumentacja

- [Baltussen, Da, Lammers, Martens (2021), Hedging demand and market intraday momentum](https://academicweb.nd.edu/~zda/intramom.pdf) — Ponad 60 futures,1974–2020; ruch do ostatnich 30min przewiduje kierunek końcówki. Uzasadnia osobny test momentum 15:30–close, nie dowodzi naszego ORB 30. Wyjście15:55 byłoby adaptacją, nie wierną replikacją.

- [Lundström, ORB i stany zmienności](https://www.diva-portal.org/smash/get/diva2:732318/FULLTEXT02.pdf) — Rozróżnienie wyników według zmienności nie daje gotowego porannego filtra. Klasyfikacja przy użyciu zrealizowanego ruchu całego dnia jest ex post. Własny test musi korzystać z informacji dostępnej przed wejściem.

- [Grant, Wolf, Yu (2005), Intraday price reversals](https://researchwith.montclair.edu/en/publications/intraday-price-reversals-in-the-us-stock-index-futures-market-a-1/) — Badanie odwróceń na futures indeksowych wspiera hipotezę MR; koszty osłabiają ekonomiczną użyteczność. Nie przenosić dawnych wyników wprost na MNQ 2026.

- [Bailey i López de Prado, The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf) — Selekcja spośród wielu testów zawyża ocenę. Dlatego oddzielamy wybór od późniejszej oceny i nie prezentujemy najlepszego nowego parametru jako potwierdzonego edge.

- [TradingView: Strategies](https://www.tradingview.com/pine-script-docs/concepts/strategies/) — Oficjalna semantyka brokera testowego, zleceń, OCA, anulowania i BarMagnifier. Pomaga w implementacji; dokumentacja nie poświadcza rentowności.

- [CME: Micro E-mini Nasdaq-100 contract specs](https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html) — MNQ: 2 USD/punkt, tick 0,25punktu. Prowizja i poślizg w badaniu pozostają naszym założeniem, nie taryfą CME.


## 13. Odtworzenie i dane wynikowe

```bash
python3 -m venv .venv
.venv/bin/pip install -r research/requirements.txt
.venv/bin/python -m unittest discover -s research -p 'test_*.py'
.venv/bin/python research/run_validated_analysis.py
.venv/bin/python research/render_analysis.py
```

Wymagane istniejące daneTradingView w data/parquet. Seed wparameters.json, hashe danych wmanifest.json.

[parameters.json](parameters.json) · [manifest.json](manifest.json) · [selection.json](selection.json) · [signal_summary.csv](signal_summary.csv) · [yearly.csv](yearly.csv) · [evaluation.csv](evaluation.csv) · [funded.csv](funded.csv) · [monte_carlo.csv](monte_carlo.csv) · [stress.csv](stress.csv) · [paired_daily_pnl.csv](paired_daily_pnl.csv) · [historical_account_cash.csv](historical_account_cash.csv)
