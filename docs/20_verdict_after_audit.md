# 20 — Werdykt po niezależnym audycie (docs 18–19, silniki v3/v4)

Sprawdziłem każdy zarzut z [doc 18](18_independent_audit.md) na kodzie z commitu `323668b`, uruchomiłem 34 testy
regresji audytu (przechodzą) i przeliczyłem wrażliwość na jego silniku
([`research/sensitivity_after_audit.py`](../research/sensitivity_after_audit.py)).

## 1. Zarzuty kodowe — wszystkie potwierdzone

| Zarzut audytu | Miejsce | Werdykt | Skutek |
|---|---|---|---|
| Ewaluacja łączyła P&L z TP 0,5R z ruchem ceny liczonym **bez stopu** i od ekstremum świecy wejścia (`_mfe_for`, `np.resize`) | `orb_variants.py:210–230`, `eval_dp.py` | **prawda** | **53,5 % zdawalności z doc 14 jest nieważne**; realna ścieżka daje 22–30 % (§3) |
| NQ i ES losowane niezależnie (korelacja dzienna 0,64 zignorowana) | `account_sizing.py`, `multi_account.py` | **prawda** | wariancja portfela zaniżona ~27 %; „dwa niezależne potwierdzenia filtra trendu" — nieuprawnione |
| Zdawalność kopiowanych kont losowana osobno per konto | `multi_account.py:59` | **prawda** | sztucznie rozsunięte starty; dół rozkładu (p5) zaniżony |
| „Zero edge" ≠ zero dolarów, bo ekspozycja zależy od szerokości OR | `multi_account.py` stress | **prawda** | „+3 277 $ przy braku przewagi" to artefakt, nie wypukłość |
| MFE dla shortów liczone z high (adverse zamiast favourable) | `exit_study.py:83` | **prawda** | tabele BE/trailing/scale-out w doc 10 i 13 są błędne dla shortów |
| Świeca wejścia pomijana w replayu | `exit_study.py`, `eval_dp.replay_paths` | **prawda** | stopy trafione w świecy wejścia były ignorowane |
| `signals_G1(gap_k=0)` nadal bierze kierunek gapu, mimo etykiety „unconditional" | `exit_study.py` | **prawda** | doc 13 §5 (DP) opisuje inną strategię niż nazwa |
| Tercyle RV z całej próby (look-ahead) | `pretests.prep` | prawda, ale użyte tylko opisowo | bez wpływu na rekomendacje |
| Pine: `close_all()` a zaraz po nim `cancel_all()` | `orb_nq_v2.pine:143` | prawda (odczyt statyczny) | możliwe anulowanie zamknięcia EOD; do poprawy |
| Pine: `max(1, …)` na funded łamie politykę „skip"; brak OCA; uzbrojenie OR o świecę za późno | `orb_nq_v2.pine` | prawda | v2 nie odtwarza Pythona 1:1 |

Dodatkowo, czego audyt nie wytknął, a co sam znalazłem przy weryfikacji: w doc 03 napisałem, że Firm A
Combine nie ma consistency rule. **Ma: „best day < 55 % of Profit Target"** (źródło: publiczny regulamin firmy, IX 2026).
Plan „pass w jeden duży dzień" u Firm A nie istnieje.

## 2. Co z tego przeżyło

| Twierdzenie | Status |
|---|---|
| NQ ORB30 z filtrem trendu ma dodatnią średnią na 2022–2026 | **stoi** — w obu silnikach: mój +0,152R (skip dnia po wybiciu przeciw trendowi), audyt +0,096R (czeka na dozwoloną stronę), t ≈ 2,2, CI +0,03…+0,18 |
| …ale od 2025 przewaga nie jest potwierdzona | **stoi, i to jest główny problem** — 2025–26: +0,02…+0,05R, CI obejmuje zero; TRAIL1 −0,008R |
| ES samodzielnie: bez edge'u | stoi (audyt: +0,010R przy wyższych kosztach; u mnie +0,066R bez filtra) |
| Late-day momentum, fade otwarcia: martwe | stoi (v4: oba ujemne, t −2…−5) |
| Kontynuacja z filtrem trendu > TP 1R > TP 0,5R (kolejność wg E) | stoi kierunkowo, ale sparowana różnica HOLD vs TP1 ma CI −0,03…+0,10 — **nie ustalono zwycięzcy** |
| Wyjścia: nie obcinać targetami, trailing < 1R szkodzi | stoi dla longów; dla shortów tabele do przeliczenia |
| DST: dane w ET, „21:00 Warszawa" to pułapka | stoi (audyt potwierdził niezależnie) |

## 3. Co upadło

| Twierdzenie | Status | Poprawna wartość (silnik audytu, realna ścieżka) |
|---|---|---|
| P(pass ≤ 5 dni) = 53,5 % (doc 14) | **upadło** | 22–30 % w zależności od T/D; niezależnie od kosztów 1,50 $ czy 3,22 $ na mikro |
| EV konta funded 50K: $3 219 → $3 053 (doc 15–16) | **upadło** | nieliczone poprawnie; wariant „stały R 450 $" na 5×150K: średnia +$1 683, **mediana −$2 000** |
| 5 × 150K: EV $35–50 tys./rok (wcześniejszy model wielu kont, wycofany) | **upadło** | pierwszy cykl (eval + pierwsza wypłata): **−$700…−$1 050 na 5 kont w każdej z 12 komórek wrażliwości** |
| „P(pass) niezależne od edge'u dzięki geometrii" | upadło w tej formie | prawdziwa ścieżka + consistency 55 % → ~25 %, nie 55 % |
| Firm A bez consistency w ewaluacji (doc 03) | **upadło** | 55 % best-day rule |

Wrażliwość na silniku audytu (HOLD, β = 1, NQ, plan Firm A 199 $ + 149 $):

| geometria | koszt/mikro RT | P(pass ≤ 5 sesji) | P(wypłata) | EV pierwszego cyklu, 5 kont |
|---|---|---|---|---|
| 150K, T/D 2,0 | 3,22 $ | 22 % | 22 % | −$811 |
| 150K, T/D 2,0 | 1,50 $ | 23 % | 23 % | −$801 |
| 150K, T/D 1,5 | 3,22 $ | 29 % | 28 % | −$709 |
| 50K-like, T/D 1,5 | 1,50 $ | 29 % | 24 % | −$1 046 |

Koszty nie mają znaczenia (±$30). Geometria daje +7 p.p. zdawalności. **Ujemny wynik pochodzi z samej
strategii w połączeniu z regułą consistency i pięciosesyjnym limitem, nie z założeń kosztowych.**

## 4. Odpowiedź na pytanie „czy audyt ma rację, że nie ma edge'u na propie"

Rozdzielam dwie rzeczy:

1. **Sygnał** ma mały, historycznie dodatni edge na NQ (t ≈ 2,2 za 2022–2026), którego **nie widać od
   2025 roku**. To nie jest „brak edge'u", to „edge nieudowodniony w aktualnym reżimie".
2. **Plan biznesowy** (5 × 150K, bold play, pass w tydzień, $35–50 tys. rocznie) **nie ma pokrycia**.
   Po naprawieniu ścieżki ceny, korelacji i reguł konta pierwszy cykl jest ujemny w każdym wariancie,
   a mediana wariantu funded ze stałym R to −$2 000. Tu audyt ma rację w całości, a moje trzy dokumenty
   (15–17) trzeba traktować jako archiwum, nie prognozę.

Innymi słowy: **przewaga rzędu +0,1R na trade z 1 sygnałem dziennie nie wystarcza, żeby pokryć koszt
ewaluacji przy ~25 % zdawalności i regule consistency.** Gdyby edge był na poziomie 2022–2024 (+0,12…+0,28R),
rachunek wyglądałby inaczej; przy 2025–2026 (+0,02…+0,05R) nie wygląda.

## 5. Co dalej — bez nowych siatek

1. **Silnik referencyjny = `orb_engine.py` + `prop_engine.py` audytu.** Moje symulatory zostały wyłączone
   (audyt zrobił to w kodzie) i nie wracają.
2. **Jedyna otwarta hipoteza sygnałowa:** ORB30 + trend + filtr wolumenu (`ORB_RELVOL`, +0,110R, jako
   jedyny wariant z wynikiem 2025–26 wyższym niż 2022–24, ale n = 355 i CI obejmuje zero). Do zarejestrowania
   jako jedna hipoteza i sprawdzenia na **danych po 11 IX 2026**, których nikt jeszcze nie widział.
3. **Forward test, nie backtest.** 2021–2026 było już wielokrotnie użyte do selekcji. Kolejne wnioski tylko
   z nowych sesji (skrypt `tv_download.js --mode live` dociąga bieżące dane).
4. **Konto pod ewaluację** musi być wybrane pod realny regulamin, a nie archetyp: bez consistency w
   ewaluacji (jeśli takie jeszcze istnieją w 2026), T/D ≤ 1,5, mikro. Dopiero wtedy P(pass) ma szansę
   przekroczyć 30 %.
5. **Pine v3** wymaga kompilacji w TradingView i porównania listy transakcji z `orb_engine` — dopóki to nie
   nastąpi, żaden Pine w tym repo nie jest gotowy do alertów.
