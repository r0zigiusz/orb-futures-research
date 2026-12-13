# Audyt strategii ORB i modelu kont futures

**ORB30 na NQ pozostaje sensownym kandydatem badawczym. Dotychczasowe 53,5% zdawalności oraz prognozy 35–50 tys. USD rocznie z pięciu kont 150K nie są jednak wiarygodnie zweryfikowanymi wynikami.** Błędy dotyczą przede wszystkim połączenia transakcji z symulacją konta, modelowania zależności i wykonania Pine. Nie oznacza to automatycznie, że sama przewaga sygnału jest zerowa.

Najbardziej uzasadnione dalsze porównanie to NQ ORB30 zgodny z wcześniejszym trendem, w trzech wersjach: bez TP, z TP 1R i z trailingiem 1R. Nie ma obecnie podstaw do ogłoszenia jednej z nich „najlepszą na funded”. Ewaluację trzeba ocenić osobno, z rzeczywistą ścieżką ceny i horyzontem pięciu sesji.

## Zakres i status wyników

Audyt obejmuje kod repozytorium w stanie `323668b`, dokumenty 14–17, wcześniejszy silnik wyjść, silnik ewaluacji oraz `pine/orb_nq_v2.pine`. Obliczenia wykonano 13 września 2026 na lokalnych danych TradingView NQ1!/ES1!, po 340 000 świec 5-minutowych, od 23 listopada 2021 do 11 września 2026. Nie pobierano danych z IB ani nie korzystano z tokenów dostępowych.

Każdy zbiór ma 1193 sesje zakwalifikowane przez istniejący loader. Wszystkie te sesje mają po 78 świec RTH; nie wykryto powielonych znaczników czasu ani niespójności high/low względem open/close. To kontrola struktury danych, a nie niezależne potwierdzenie cen, wolumenu, rolowania czy sposobu back-adjustment. Skróty SHA-256 zapisano w wynikach, aby kolejne przebiegi porównywały ten sam zbiór.

Reprodukcja:

```bash
.venv/bin/python research/independent_audit.py
```

Skrypt zapisuje wyniki do `research/independent_audit/`: `evidence.json`, `summary.csv`, `years.csv`, transakcje i sparowane dzienne P&L. Historyczne silniki oraz wyniki pozostały zachowane. **Ten audyt nie naprawia całego backtestera ani Pine i nie wylicza nowej prognozy wypłat.**

## 1. Co zostało z przewagi sygnałów

Poniższe kontrolne przeliczenie poprawia granicę czasowego wyjścia oraz rozdzielenie transakcji według trendu. Wyjście o 15:55 ET wykorzystuje close świecy 15:50–15:55, a nie close świecy 15:55–16:00. Filtr stosowany jest jednolicie po ustaleniu pierwszego wybicia i pomija brak rozgrzanej MA20. Stop pozostaje po przeciwnej stronie OR, maksymalnie jedna transakcja dziennie, ostatnie wejście o 14:30 ET.

Pozostały oryginalne uproszczenia wykonania na świecach 5-minutowych, w tym fill na krawędzi OR, brak realistycznych filli przez luki i konserwatywne stop-first przy niejednoznacznej świecy. W dwustronnym wybiciu jednej świecy nadal arbitralnie przypisany jest long i strata; dlatego nawet poprawiony podział trendu nie usuwa całej niepewności. Trailing jest aktualizowany na końcu świecy i obowiązuje od kolejnej. **To analiza wrażliwości istniejącego modelu, a nie niezależny backtest o dokładności tickowej.**

Koszty bazowe to dotychczasowe 0,75 pkt round trip na NQ i 0,625 pkt na ES. Nie są to zweryfikowane taryfy MNQ/MES. R w tabeli to początkowa szerokość OR, przed kosztami.

| Instrument i wariant | Transakcje | Średnia netto R/trade | WR | 95% przedział bootstrap średniej |
|---|---:|---:|---:|---:|
| NQ: TP 0,5R, bez filtra, flat 15:00 | 1168 | +0,029 | 66,3% | −0,006 do +0,063 |
| NQ: trend, bez TP, flat 15:55 | 587 | +0,154 | 51,1% | +0,062 do +0,240 |
| NQ: trend, TP 1R, flat 15:55 | 587 | +0,119 | 58,4% | +0,051 do +0,185 |
| NQ: trend, bez TP, trailing 1R, flat 15:55 | 587 | +0,145 | 57,8% | +0,059 do +0,227 |
| ES: trend, bez TP, flat 15:55 | 602 | +0,119 | 44,2% | +0,008 do +0,225 |
| ES: trend, TP 1R, flat 15:55 | 602 | +0,008 | 52,2% | −0,067 do +0,081 |
| ES: trend, bez TP, trailing 1R, flat 15:55 | 602 | +0,047 | 51,3% | −0,039 do +0,132 |

Przedziały uzyskano przez 3000 losowań bloków po 20 sesji, z zachowaniem dni bez sygnału; estymowana jest średnia na transakcję. Nie uwzględniają selekcji strategii spośród wielu przetestowanych wariantów ani błędów wykonania. Nie są przedziałami przyszłego rocznego dochodu.

**Istotna różnica wobec poprzedniej rekomendacji:** na NQ brak TP ma wyższą średnią od TP 1R o +0,035R, ale przedział dla sparowanej różnicy wynosi −0,030 do +0,099R. Nie ustaliliśmy przekonująco, że brak TP ma wyższą prawdziwą średnią. Tym bardziej nie ustaliliśmy, że daje większe wypłaty przy barierze konta. Na ES TP 1R i trailing wyglądają znacznie słabiej; ustawień NQ nie należy automatycznie kopiować na ES.

### Trwałość i koszty

| Rok | NQ trend bez TP, średnia R/trade | Liczba transakcji |
|---|---:|---:|
| 2022 | +0,232 | 127 |
| 2023 | +0,166 | 130 |
| 2024 | +0,283 | 123 |
| 2025 | +0,054 | 124 |
| 2026 do 11 IX | −0,024 | 81 |

Łącznie w latach 2025–2026 średnia wynosi tylko +0,023R, wobec +0,154R w całej próbie. To ważniejszy problem badawczy niż strojenie TP z dokładnością do 0,1R. Nie wynika z tego jeszcze przyczyna: możliwe są zmiana zachowania rynku, losowość i dopasowanie do starszych lat. Przypisanie spadku konkretnie VIX-owi czy 0DTE wymaga dodatkowego testu.

Usunięcie dziesięciu najlepszych transakcji obniża średnią NQ bez TP z +0,154 do +0,080R, a ES z +0,119 do +0,026R. Nie jest to prognoza ani powód do usunięcia prawdziwych wygranych; pokazuje zależność od prawego ogona. Reguła częściowej realizacji może ograniczać właśnie ten składnik wyniku.

Przy całkowitym koszcie NQ 2 pkt RT średnia wariantu bez TP wynosi +0,142R, przy 3 pkt +0,132R. Na ES wzrost kosztu do 1 pkt daje +0,097R z przedziałem obejmującym zero; przy 2 pkt pozostaje +0,037R. Są to scenariusze kosztowe przy niezmienionych fillach, nie oferta brokera. W pierwszej kolejności warto badać NQ; ES wymaga szczególnej kontroli ekonomiki MES i wkładu w ryzyko portfela.

## 2. Błędy, które zmieniają interpretację badań

### 2.1. Ewaluacja wykorzystuje ruch po zakończeniu transakcji

W `research/orb_variants.py:210` wynik z TP 0,5R zostaje połączony z `_mfe_for`. Ta funkcja liczy korzystny ruch aż do końca dnia, bez przerwania na SL lub TP, i mierzy go od ekstremum świecy wejścia zamiast od właściwej ceny wejścia (`:225–230`). Dodatkowo szeregi łączone są przez pozycję w tablicy, a przy innej długości przez `np.resize`, zamiast przez jednoznaczny identyfikator transakcji.

`eval_dp.py` może potem zastąpić wynik transakcji wartością osiągającą target konta. Powstaje nieimplementowalna kombinacja: mały TP, gdy dalsza ścieżka nie pomaga, oraz dalszy ruch ceny, gdy pomógłby zdać konto. Po stopie również nie wolno korzystać z późniejszego odbicia bez nowego, rzeczywistego wejścia.

**Minimalna reprodukcja:** przy jednej transakcji dziennie, limicie ryzyka D, TP 0,5R i targetcie 1,5D zdanie pierwszego dnia jest niemożliwe. Podanie silnikowi P&L +0,5R i późniejszego MFE 2R daje jednak 100% zdawalności pierwszego dnia. Przy zachowaniu rzeczywistego stałego TP wynik wynosi 0%.

Samo zamknięcie na targetcie konta jest prawidłowym pomysłem do zbadania. Musi być osobną polityką wyjścia z własną pełną ścieżką wyników, a nie dołączonym późniejszym MFE. Z tego powodu historyczne 53,5% oraz zależne od niego wypłaty tracą status estymacji nadającej się do planowania.

### 2.2. Niezależność NQ i ES została założona zamiast zmierzona

`account_sizing.py` i `multi_account.py:69` osobno losują datę wyniku i wystąpienie sygnału dla każdego instrumentu. Nie zachowują ani wspólnych ruchów NQ/ES, ani serii sesji.

Na wspólnych datach, przy całkowitych mikro i limicie ryzyka 450 USD na instrument, korelacja dziennych dolarowych wyników kontrolnego wariantu funded wynosi **0,637**. Odchylenie standardowe sumy wynosi **667 USD/dzień**, wobec **526 USD**, gdy pomija się kowariancję. Rzeczywista w tej próbie zmienność jest około 27% większa od wartości wynikającej z niezależności. Nie należy z samej tej różnicy mechanicznie wyprowadzać procentowej korekty wypłat.

Następny model powinien losować wspólne bloki dat, zawierające oba instrumenty, brak transakcji i ścieżki intraday. Dwa zbliżone indeksy nie stanowią dwóch niezależnych potwierdzeń tego samego filtra trendu.

### 2.3. Kopiowane ewaluacje nie są kopiowane w symulacji

`multi_account.py:59` losuje pass/fail niezależnie dla każdego konta także przy `correlated=True`. Identyczne konta rozpoczęte razem, kopiujące sygnały i sizing, powinny w idealizacji bez różnic wykonania zdawać lub odpadać razem. Obecny kod sztucznie rozsuwa starty funded. Pozwala też rozpocząć handel funded już w dniu zakończenia pięciodniowej ewaluacji.

Reprodukcja z pięcioma identycznymi kontami, zerowymi transakcjami rynkowymi i aktywacją po 1 USD generuje częściowe opłaty aktywacyjne: kwartyle 2 i 3 USD. W modelu zsynchronizowanej kopii pojedynczy cykl powinien pobrać 0 albo 5 USD. To test samej logiki zależności, niezależny od prognozy rynku.

Przy dokładnym kopiowaniu i identycznych regułach `X_portfela = 5 X_konta`: średnia i odchylenie standardowe rosną pięciokrotnie, wariancja 25-krotnie. Prawdopodobieństwo dodatniego wyniku nie poprawia się wyłącznie przez zwiększenie liczby identycznych kont.

### 2.4. „Zero edge” nie oznaczało zera w dolarach

Historyczny stress test odejmuje średnią R, ale potem mnoży wynik przez liczbę mikro i szerokość OR. Gdy ekspozycja zależy od szerokości zakresu, wyzerowanie `E[R]` nie zeruje `E[USD]`.

Na kontrolnych transakcjach funded i limicie 450 USD tak wyzerowany szereg nadal ma **+7,84 USD/sygnał na NQ** oraz **+3,29 USD/sygnał na ES**, przed uwzględnieniem częstotliwości dni bez sygnału. Wynik „EV konta dodatnie bez przewagi” nie jest więc czystą demonstracją wypukłości payoffu. Należy budować null model zgodny z wykonaniem, kosztami i wielkością pozycji, a nie tylko przesunąć średnią R.

### 2.5. Wczesne testy zarządzania pozycją nie są symetryczne

W `exit_study.py:83` MFE aktualizuje się przez `side*(high-entry)` także dla shortów. Dla shorta korzystne ekstremum to low. Wpływa to na aktywację BE, trailing i scale-out. Lustrzane ścieżki przy zerowych kosztach dają w reprodukcji 0 pkt dla longa i +0,5 pkt dla shorta zamiast identycznych wyników.

Ponadto `exit_study.replay` i `eval_dp.replay_paths` pomijają świecę wejścia. W teście z wejściem na otwarciu świecy i stopem trafionym w tej samej świecy starszy replay kontynuuje pozycję i raportuje późniejszy zysk. W `exit_study` pomijanie transakcji bez świec do wyjścia może też przesunąć dopasowanie R i roku przez cięcie tablic do długości wyniku.

To dotyczy starszego silnika, nie oznacza, że każda tabela trailingowa ma błąd shortów: `orb_variants.trades` korzystne ekstremum shorta liczy prawidłowo. Dlatego rozróżniono historyczne źródła wyników zamiast odrzucać wszystkie naraz.

### 2.6. Niespójne definicje sygnału, reżimu i bariery

`signals_G1(..., gap_k=0)` nadal wybiera kierunek zgodny z gapem. Etykieta „unconditional first break either side” w starszych testach jest myląca. Inne funkcje najpierw wybierają pierwsze wybicie dowolnej strony, a potem odrzucają dzień niezgodny z filtrem. To różne strategie.

W `orb_variants.trades` dwustronne wybicie świecy jest zapisane przed filtrem trendu, przez co te same dni trafiają do „with” i „against”: 3 dni na NQ, 10 na ES. Parametr optimistic nie naprawia tej gałęzi, więc przedstawienie wyniku jako kompletnej górnej granicy jest nieuzasadnione.

`pretests.prep` wyznacza tercyle zmienności z całego zbioru. Nadają się do opisu historycznego, lecz użycie ich jako filtra w testach predykcyjnych wprowadza informację o przyszłym rozkładzie. Potrzebne są progi uczone na przeszłości. Odrzucanie krótkich sesji przed obliczeniem poprzedniego close zmienia też znaczenie gapu i MA po takich dniach.

Modele funded badają przekroczenie bariery dopiero po zsumowaniu dziennych wyników. EOD aktualizacji trailing floor nie należy mylić z prawem do naruszenia tej bariery w ciągu dnia. Realny plan może monitorować equity na bieżąco. Dodatkowo kod deklarujący lock +100 USD faktycznie ustawia zablokowaną podłogę na 0 USD. Zasady wypłat, dni kwalifikujących, limitów i fee są archetypem, nie implementacją zweryfikowanej oferty konkretnej firmy.

### 2.7. Pine nie realizuje tego samego systemu

Najpoważniejszy problem jest w `pine/orb_nq_v2.pine:142`: po `strategy.close_all()` natychmiast następuje `strategy.cancel_all()`. Według dokumentacji TradingView anulowanie w tym samym wykonaniu skryptu może anulować także świeżo wystawione zlecenie market. Przy obecnych ustawieniach sekwencja usuwa zlecenie czasowego zamknięcia, a także oczekujące bracket orders. To wniosek ze statycznego odczytu i udokumentowanych zasad emulatora; nie wykonywano skryptu w TradingView. [Dokumentacja strategii TradingView](https://www.tradingview.com/pine-script-docs/concepts/strategies/)

Pozostałe rozbieżności: uzbrojenie OR30 następuje dopiero przy zamknięciu świecy oznaczonej 10:00; bracket wystawiany jest po rozpoznaniu już otwartej pozycji; dwie strony wejścia nie mają wspólnej grupy OCA; minimalna pozycja funded wymuszona przez `max(1, ...)` przekracza limit ryzyka, gdy nawet jedno mikro się nie mieści. Reset sesji przez `inRTH and not inRTH[1]` zawodzi na wykresie zawierającym wyłącznie RTH. Filtr dzienny Pine wykorzystuje serię dzienną instrumentu, Python close RTH; ponadto Pine oczekuje wybicia dopuszczonej strony, podczas gdy Python może pominąć cały dzień po pierwszym wybiciu przeciw trendowi.

Skrypt wymaga porównania listy transakcji z silnikiem referencyjnym, poprawy zarządzania zleceniami i kontroli w Strategy Testerze. Sam wybór tych samych parametrów nie zapewnia zgodności.

## 3. Które optymalizacje mają największy sens

### A. Zarządzanie pozycją jako osobny eksperyment

Najpierw zamrozić sygnał NQ ORB30 + trend, a na identycznych wejściach porównać:

| Wariant | Reguła eksperymentalna | Co ma sprawdzić |
|---|---|---|
| F0 | SL po przeciwnej stronie, brak TP, flat 15:55 ET | Punkt odniesienia i wartość dużych wygranych |
| F1 | Ten sam SL, TP 1R, ten sam flat | Czy mniejsza wariancja i giveback poprawiają wypłaty |
| F2 | Brak TP, trailing 1R aktywny od następnej świecy po spełnieniu warunku | Czy można zachować część ogona i ograniczyć oddawanie zysku |
| F3 | Zamknięcie po 60 min, jeżeli zamknięta świeca wróciła do OR; inaczej F0 | Czy nieudane wybicie ma ujemną dalszą wartość |
| F4 | Połowa na +1R, reszta F0, bez automatycznego BE | Czy częściowa realizacja pomaga na poziomie konta |

F3 i F4 są hipotezami do testu, nie wynikami niniejszego audytu. Nie dobierać równocześnie pięciu czasów i dziesięciu progów. Jeśli badamy więcej ustawień, wszystkie muszą wejść do rejestru prób. Scale-out wymaga co najmniej dwóch mikro; wynik trzeba porównać na tej samej grupie dni i z tym samym ryzykiem początkowym, bez fikcyjnych połówek kontraktu.

W każdym wariancie mierzyć nie tylko końcowe R, ale też czas do TP/SL, MFE i MAE **przed rzeczywistym wyjściem**, equity podczas pozycji oraz kwotę oddaną od maksimum. Szczególnie dla intraday trail wynik +0,5R na zamknięciu nie dowodzi, że konto przeżyło całą transakcję.

BE nie jest uniwersalnym usprawnieniem ani uniwersalnym błędem. Badanie Kaminski i Lo dotyczy polityk ekspozycji po skumulowanych stratach oraz danych dziennych futures; nie dowodzi optymalności konkretnego BE na intraday NQ. [Kaminski i Lo, 2014, strona autora](https://alo.mit.edu/publications/page/13/)

### B. Wielkość pozycji z aktualnej odległości do bariery

Nominalne 150K nie jest kapitałem służącym do naliczania 1% ryzyka. Liczą się rzeczywisty dozwolony drawdown, aktualna podłoga, stan wypłat i limity kontraktów. Ogólna reguła do porównania z obecnym stałym D/10:

```text
cushion = aktualne equity − aktualna podłoga konta
budget = min(limit bazowy, beta × cushion, pozostały limit dzienny)
q = floor((budget − rezerwa portfelowa) /
          (odległość SL × wartość punktu + koszt i rezerwa poślizgu na kontrakt))
```

Po ograniczeniu q do dostępnego limitu kontraktów q≤0 oznacza brak wejścia. Wspólne otwarte ryzyko ES i NQ musi wejść do tej samej kalkulacji. Zmniejszanie pozycji przy małej poduszce może poprawić przeżycie kosztem niższego EV i mniejszej liczby transakcji; to wymaga pomiaru, nie założenia.

Piramidowanie warto rozważyć dopiero po ustaleniu, że dodatkowa jednostka ekspozycji po danym ruchu ma dodatnią wartość warunkową po kosztach. Przesunięcie SL na entry nie czyni dokładanej pozycji „bezpłatną”: są luki, poślizg, koszty i możliwy wzrost trailing floor.

### C. Ewaluacja maksymalnie pięć sesji

Warunek szybkiej ewaluacji pozostaje zachowany. Należy porównać agresywne frakcje poduszki, np. 0,50 / 0,75 / 0,90, jako **warianty symulacyjne**, uwzględniając koszty, kontrakty i rezerwę do bariery. Każdy wariant dostaje najwyżej pięć sesji, a timeout jest niezdanym podejściem w modelu ekonomicznym.

Porównać osobno TP 0,5R, TP 1R i wyjście dokładnie po osiągnięciu targetu konta. Przy frakcji 0,9D i TP 0,5R trzy pełne wygrane dają najwyżej 1,35D przed kosztami w prostym modelu EOD z niezmienną poduszką po nowych maksimach. Target 1,5D wymaga co najmniej kolejnego zysku; wysoki WR sam nie dowodzi szybszego passu.

Celem nie powinno być wyłącznie najwyższe P(pass). Trzeba liczyć P(pass≤5), koszt zdania, czas, maksymalny skumulowany koszt prób oraz późniejsze wypłaty. Przy niezależnych powtórzeniach bez dodatkowych kosztów średnia opłata eval na pass to fee/P(pass); dla wspólnych reżimów i skończonego horyzontu potrzebny jest model ścieżkowy.

### D. Payoff pięciu kont

Intuicja wypukłości jest zasadna: pieniężny wynik klienta obejmuje opłaty i otrzymane wypłaty, nie nominalne 750 tys. USD. Z tego nie wynika automatycznie dodatnie EV. Właściwa wielkość to:

```text
EV netto = E[suma faktycznie należnych wypłat po split
             − evale − aktywacje − resety − opłaty stałe]
```

Wypłata musi pomniejszyć saldo konta i zmienić jego przyszłe ryzyko zgodnie z regulaminem. Uwzględnić brak wypłaty przed utratą konta, terminy rozliczeń oraz wspólny rynek na eval i funded. Zerowy trading edge może teoretycznie współistnieć z dodatnim EV kontraktu oferującego wypłaty za ograniczoną opłatę, ale trzeba to wykazać dla konkretnych zasad i kosztów. Obecne symulacje tego nie wykazały.

## 4. Literatura: co faktycznie wspiera nowe strategie

### Warunkowy ORB: zmienność i aktywność znane przed wejściem

Lundström, *Day trading returns across volatility states*, analizuje futures S&P 500 i ropę. Ważna korekta wcześniejszego researchu: główny podział na stany wykorzystuje **absolutny zwrot open-to-close tego samego dnia** (§2.3, równanie 6). Nie jest to dostępny o 10:00 filtr ATR/VIX. Autor w §3.3 osobno bada handel bez znajomości stanu; zgłasza również, że próby prognoz ARCH/GARCH nie poprawiły wyników istotnie. Jego ORB to próg procentowy od otwarcia, nie zakres pierwszych 30 minut. Efekt uzasadnia hipotezę warunkowości, lecz nie bezpośrednie wdrożenie „wysoki VIX → kup breakout”. [Pełny tekst, 2017](https://www.diva-portal.org/smash/get/diva2:732318/FULLTEXT02.pdf)

Zarattini, Barbon i Aziz badają ORB na ponad 7000 akcjach USA, ze szczególnym znaczeniem „stocks in play”, czyli nadzwyczajnej aktywności. To selekcja między spółkami i wiadomościami, nie dowód na identyczny efekt w indeksowym futures. [Working paper SFI 24-98, wersja z 2025](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284)

**Proponowany test na NQ:** dodać do zamrożonego ORB30 jedną cechę naraz: wolumen 09:30–10:00 względem mediany identycznego okna poprzednich 20 sesji; szerokość OR / ATR z wcześniejszych dni; efektywność ruchu otwarcia `abs(close10−open9:30)/sum(abs(5min close−open))`. Wszystkie są znane przy zakończeniu OR. Progi/percentyle uczone tylko na części treningowej. Najpierw sprawdzić stabilność zależności w przedziałach, dopiero potem tworzyć filtr. To adaptacja i hipoteza, nie wierna replikacja tych prac.

### Momentum ostatnich 30 minut: najczytelniejszy dodatkowy benchmark

Gao, Han, Li i Zhou pokazują na SPY w latach 1993–2013 związek pierwszego półgodzinnego zwrotu, liczonego z uwzględnieniem overnight, z ostatnim półgodzinnym zwrotem. Wynik nie jest strategią ORB przez cały dzień. [Gao et al., JFE 2018](https://www.sciencedirect.com/science/article/pii/S0304405X18301351)

Baltussen, Da, Lammers i Martens rozszerzają analizę na ponad 60 futures i dane 1974–2020. Zwrot od poprzedniego zamknięcia do początku ostatnich 30 minut przewiduje ruch końcówki sesji; autorzy wiążą to z zapotrzebowaniem na hedging. To mocniejsze dopasowanie instrumentów do tego projektu niż badania ORB na akcjach. [Pełny tekst JFE 2021](https://academicweb.nd.edu/~zda/intramom.pdf)

**Proponowany test:** o 15:30 ET wejście zgodne z ruchem od poprzedniego cash close; porównać osobno sygnał z pierwszych 30 minut. Replikacja bez filtra jako punkt odniesienia, potem jeden filtr skali ruchu względem przeszłego ATR. Wersja prop ma twardy SL i flat 15:55; pełne okno badania kończy się o 16:00, więc skrócenie i SL są modyfikacjami wymagającymi osobnego pomiaru. Porównać też prosty long w tym samym oknie, aby oddzielić timing od zwykłego dryfu rynku. Do modelu kont nie wolno przenosić bezstopowego wyniku akademickiego.

Potencjalna korzyść to krótka ekspozycja i inna pora wejścia; nie zakładamy niskiej korelacji z ORB, zwłaszcza że ORB bez TP nadal może być wtedy otwarty. Strategię oceniać osobno, a dopiero potem wspólnie z poranną.

### Mean reversion otwarcia: kandydat warunkowy

Grant, Wolf i Yu dokumentują odwrócenia po dużych zmianach przy otwarciu futures indeksowych w latach 1987–2002, ale zaznaczają silne osłabienie istotności po uwzględnieniu kosztów. [JBF 2005, abstrakt uczelni autora](https://researchwith.montclair.edu/en/publications/intraday-price-reversals-in-the-us-stock-index-futures-market-a-1)

Yu, Rentzler i Wolf badają bezpośrednio Nasdaq-100 futures. Znajdują zależność momentum/reversal od znaków ruchu poprzedniego dnia i overnight; overnight częściej wiąże się z odwróceniem. To podstawa do rozdzielenia obu komponentów zamiast używania jednego ogólnego „gapu”. Dostępny był abstrakt, nie pełne tabele. [JOIM 2005 / SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=712168)

**Proponowana reguła badawcza:** otwarcie wewnątrz zakresu poprzedniej sesji, umiarkowany gap; o 10:00 cena ponownie wewnątrz tego zakresu po próbie jego opuszczenia. Wejście na kolejnej świecy w kierunku poprzedniego close, SL za ekstremum otwarcia, target poprzedni close, time stop 11:30. Wymagać, by target znajdował się po zyskownej stronie wejścia. Zakres gapu np. 0,25–0,75 przeszłego ATR jest pojedynczą roboczą specyfikacją, nie parametrem potwierdzonym w artykułach. Zliczać także dni bez sygnału. Tę konstrukcję stawiam za ORB i late-day momentum, nie przed nimi.

Sam odsetek dni, w których gap kiedyś został domknięty, nie jest WR strategii: cena mogła najpierw trafić stop, naruszyć barierę konta lub osiągnąć cel przed dopuszczalnym wejściem.

### Reżim gamma: mechanizm ciekawszy od arbitralnego VIX, lecz trudniejszy w danych

Dim, Eraker i Vilkov wiążą dodatnią gammę zapasów market makerów z silniejszą intraday reversal, a ujemną z momentum na S&P 500. To working paper, nie gotowy system na NQ. [Wersja SSRN z czerwca 2025](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4692190)

Wniosek projektowy: poziom VIX i znak gamma nie są zamiennymi zmiennymi. Bez historycznych, dostępnych na dany moment danych o ekspozycji gamma nie należy nazywać filtra z OHLC „dealer gamma”. Na obecnym zbiorze prostsze, obserwowalne cechy otwarcia mają pierwszeństwo. Przejście do opcji wymagałoby osobnego uzasadnienia kosztu danych i jakości proxy.

### Współczesny negatywny wynik również ma znaczenie

Mesfin (2026) faktycznie istnieje jako preprint arXiv i opisuje niepowodzenia wielu sygnałów na MNQ 5-min po kosztach. Pełny tekst zawiera także dodatnie „positive controls”, wyjątek gap continuation o małej próbie oraz różne horyzonty/zasady. Nie jest dowodem, że żaden system z OHLCV nie może zarabiać, ani dokładną replikacją naszego ORB30 z wielogodzinnym trzymaniem. Traktować jako katalog kontrtestów, z mniejszą wagą niż niezależnie replikowane wyniki; samo T>2 i 30 transakcji nie jest uniwersalnym progiem wdrożenia. [Preprint v2](https://arxiv.org/abs/2605.04004)

## 5. Protokół kolejnej rundy

1. **Naprawić pomiar wykonania.** Jeden identyfikator transakcji, jedna ścieżka ceny od wejścia do wyjścia, bracket od wejścia, poprawne koszty mikro i kolejność zdarzeń. Na danych 5-min raportować liczbę niejednoznacznych świec; rozstrzygać je niższym interwałem TradingView, gdzie dostępny, albo analizą scenariuszy. Nie udawać, że OHLC odtwarza kolejność ticków.
2. **Zamrozić baseline i małą listę eksperymentów.** NQ ORB30+trend oraz F0/F1/F2 najpierw. F3/F4 i dodatkowy filtr dopiero jako kolejne, jawnie zarejestrowane hipotezy. Wynik musi pokazywać także przegrane warianty.
3. **Rozdzielić rozwój od oceny.** Dotychczasowe 2021–2026 było wielokrotnie używane do selekcji, więc nie jest już nietkniętym holdoutem. Można zrobić retrospektywny walk-forward, lecz uczciwie oznaczyć jego charakter. Potrzebne są dalsze dane niewidziane przy projektowaniu oraz forward test zgodności wykonania; 20 sesji nie potwierdza małego edge'u statystycznie.
4. **Badać różnice parami.** Ten sam kalendarz, koszty, initial risk i kontrakty; bootstrap wspólnych bloków 5/20/60 sesji jako kontrola zależności. Nie wybierać zwycięzcy wyłącznie przez najwyższą średnią. Uwzględnić wszystkie próby przez odpowiednią kontrolę wielokrotnego testowania; DSR/PBO wymagają informacji o zbiorze testowanych strategii. [Bailey i López de Prado, 2014](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
5. **Dopiero potem odtworzyć konta.** Jedna rzeczywista specyfikacja planu 150K: target, floor, sposób aktualizacji/lock, intraday kontrola naruszeń, limity, split, kwalifikujące dni, consistency, wypłaty, fee i możliwość automatyzacji/kopiowania. Zsynchronizowany rynek na pięciu kontach; budżet na próby i opóźnienie aktywacji. Nazwy archetypów nie zastępują regulaminu.

Kryterium wyboru na funded: oczekiwane wypłaty netto wraz z medianą, dolnym ogonem, czasem do pierwszej wypłaty i kosztem utraconych kont. Kryterium na eval: koszt i prawdopodobieństwo zakończenia w pięciu sesjach, oceniane razem z późniejszą wartością funded. Wynik nie musi bić buy-and-hold; musi przetrwać koszty, ograniczenia konta i uczciwą ocenę poza etapem doboru.

## 6. Czas sesji i DST

Anchor to `America/New_York`, nie stała godzina warszawska. OR 09:30–10:00 ET oznacza pierwsze 30 minut sesji cash. Wyjście 15:00 ET jest godzinę przed cash close 16:00, nie godzinę przed zakończeniem całego handlu futures.

Przykłady sprawdzone przez konwersję stref: 6 marca 2026 15:00 ET = 21:00 Warszawa; 9 marca = 20:00; 30 marca = 21:00. Analogicznie 26 października = 20:00, 2 listopada = 21:00. Jeżeli intencją byłaby zawsze godzina 21:00 w Polsce, byłaby to inna strategia w tygodniach rozjazdu DST. Skrócone sesje wymagają kalendarza giełdy i odrębnej reguły, a nie wyłącznie filtra liczby świec.

**Rekomendacja badawcza:** zachować NQ ORB30+trend, ponownie porównać TP 1R z brakiem TP i trailingiem 1R w poprawnym modelu konta. Najbardziej wartościowe rozszerzenia to warunkowanie na informacjach znanych o 10:00 i osobny benchmark momentum końcówki sesji. Dzisiejsze wyniki dają powód do dalszych badań, ale nie potwierdzają wcześniejszych prognoz dochodu z pięciu kont.
