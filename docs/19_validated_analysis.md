# ORB v3 — poprawiony model, analiza i wykresy

Raport z 13 września 2026, dane TradingView do 11 września 2026.

**[Otwórz pełny raport HTML](../reports/orb_v3/report.html)** — 10 wykresów, interaktywny wybór scenariusza, parametry, wyniki Monte Carlo, ograniczenia i literatura. [Wersja Markdown](../reports/orb_v3/report.md). Dane w folderze raportu są wynikami obliczeń, nie nowym źródłem notowań.

## Wynik i jego zakres

Na 778 transakcjach NQ ORB30 warianty HOLD, TP1 i TRAIL1 mają dodatnią średnią netto na całej próbie. Na 274 transakcjach od 2025 r. wszystkie ich przedziały bootstrap 95% obejmują zero. Wybrany według danych do 2024 r. TRAIL1 ma średnią −0,008R od 2025 r. Nie potwierdzono trwałego edge.

Hipotetyczny plan: pięć identycznie kopiowanych kont 150K, D=4500 USD, target=9000 USD, opłata eval=250 USD, aktywacja=150 USD, split=90%, budżet opłat=10000 USD na pięć kont. Pełne zasady są w [parametrach](../research/analysis_config.json); nie jest to zweryfikowana oferta konkretnej firmy.

| Polityka funded | EV netto pięciu kont / 250 sesji, pełna historia | EV przy blokach tylko od 2025 |
|---|---:|---:|
| Min(450 USD, 10% bufora po rezerwie) | −1657 USD | −4574 USD |
| Min(450 USD, cały bufor po rezerwie) — dodatkowy test | +1683 USD | −2155 USD |

Drugi wariant pokazuje miejsce na poprawę risk managementu, ale został zbadany dodatkowo, po selekcji. Nie jest potwierdzonym nowym zwycięzcą. Mediana jego wyniku na pełnej historii to −2000 USD mimo dodatniej średniej. Pięć kopii nie daje pięciu niezależnych szans: kopiuje również porażki i momenty opłat.

## Co naprawiono

Nowy `orb_engine.py` zapisuje uporządkowane ścieżki ceny do rzeczywistego wyjścia. `prop_engine.py` monitoruje je względem barier i prowadzi opłaty, pięciosesyjny limit, przejście do funded, wypłaty oraz sizing całkowitych micro. Nie używa cen po SL/TP do uzyskiwania pass. Nie myli aktualizacji HWM na koniec dnia z brakiem kontroli equity w trakcie pozycji.

Uwzględniono SL na świecy wejścia, luki, właściwe granice świec przy zamknięciu pozycji, cash calendar i DST, brak handlu przy q=0, dodatni lock floor, pełne odejmowanie wypłat od salda i zależność kopiowanych kont. Dni bez sygnału też zużywają limit pięciu sesji.

Dodatkowa jawna definicja v3: pierwszy dozwolony kierunek wybicia, stop-entry jeden tick poza OR i R=szerokość OR+tick. Starsze tabele używały innej selekcji pierwszego wybicia i innej konwencji filli. Zmiana liczby transakcji nie pochodzi wyłącznie z naprawy błędów. TP0,5R jest wariantem bliskim, lecz nie identycznym z dosłownym TP=pół szerokości OR.

Wyłączono niewiarygodne interfejsy oparte wyłącznie na P&L/MFE (`eval_dp`, `funded_opt`, `account_sizing`, `multi_account`, `exit_study`). Wywołanie ich starego modelu przerywa się z kierunkiem do v3. `orb_variants` jest adapterem silnika v3. Nie przebudowano wszystkich historycznych eksperymentów teoretycznych; ich raporty pozostają archiwum. [Audyt poprzedniej wersji](18_independent_audit.md) dokumentuje przyczyny, a nie stan obecnego kodu.

## Weryfikacja i pozostałe ograniczenia

- 27 testów regresji przechodzi: ścieżki, bariery, koszty, cashflow, kalendarz/DST, whole-micro sizing i wyłączenie wadliwych API.
- 24 scenariusze Monte Carlo po 4000 ścieżek; osobno wybór eval i funded oraz przedziały sygnałów. Bloki 5/20/60 sesji; pełna historia i od 2025 r.; horyzont 250/500/750 sesji.
- Bootstrap jest warunkowy na historii i zakłada powtarzalność bloków. Ocena od 2025 r. jest retrospektywna, nie świeżym holdoutem. Nie policzono formalnego Deflated Sharpe bez pełnego rejestru wcześniejszych prób.
- Zero zgonów funded w symulacji wynika między innymi z redukcji q do zera; bezczynność i utrata możliwości handlu wymagają osobnej oceny. Model nie stosuje firmowej kary za bezczynność.
- Nie przetestowano częściowych wyjść ani dokładania pozycji. Proponowany protokół dla całkowitych micro opisano w raporcie; nie przypisano mu nieistniejących wyników.
- [Pine v3](../pine/orb_nq_v3.pine) jest implementacją referencyjną po poprawkach statycznych. Brak potwierdzonej kompilacji w TradingView i porównania list transakcji. Nie uruchomiono handlu live, alertów ani rzeczywistego ledgeru prop.

## Odtworzenie

```bash
.venv/bin/python -m unittest discover -s research -p 'test_*.py'
.venv/bin/python research/run_validated_analysis.py
.venv/bin/python research/render_analysis.py
```

Zależności: [requirements.txt](../research/requirements.txt). Wymagane istniejące pliki TradingView `data/parquet/NQ1_tv5.parquet` i `ES1_tv5.parquet`. Hashe danych w [manifest.json](../reports/orb_v3/manifest.json). Kod nie pobiera danych z IB i nie odczytuje sekretów przy analizie.
