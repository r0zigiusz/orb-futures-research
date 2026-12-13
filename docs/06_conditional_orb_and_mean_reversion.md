# 06 — Warunkowy ORB i intraday mean reversion: co wiadomo, co testować

> **Status źródeł.** Agenci researchowi dla tej sekcji zostali przerwani limitem sesji po
> zebraniu wyników wyszukiwań, ale przed napisaniem raportu. Linki poniżej pochodzą z
> ich zweryfikowanych wyników wyszukiwań (tytuł + URL zgodne); treść i liczby pochodzą
> z mojej wiedzy o tych pracach i są oznaczone: **[A]** recenzowane / working paper,
> **[P]** practitioner z opublikowaną metodologią, **[K]** książka/klasyk bez testu
> niezależnego, **[?]** szczegół do potwierdzenia w pełnym tekście. Nic z tego nie
> wchodzi do strategii bez własnej replikacji (doc 04, protokół).

## Część I — ORB warunkowany stanem rynku

### I.1 Skąd w ogóle miałby się brać edge ORB

ORB zarabia tylko wtedy, gdy dzień staje się dniem trendowym (range expansion). Bez
warunku to jest zakład na realized vol z WR 25–40 % i ogonem prawym: Zarattini–Aziz
(2023) WR ≈ 24 %, 2–3 % trade'ów trafia 10R, replikacja Brusco: netto ≈ 0 po
slippage, 76 % zysku z 2022. Lundström (2017) **[A]**: różnica ~150 bp/dzień między
najwyższym a najniższym stanem zmienności na S&P futures
([WP](https://www.diva-portal.org/smash/get/diva2:732318/FULLTEXT02.pdf)).
Holmberg–Lönnbark–Lundström (2013, FRL) **[A]**: próg ORB wyprowadzony z modelu
normalnego zwrotów; sukces > „fair game" tylko dla ruchów przekraczających próg
zależny od zmienności
([Semantic Scholar](https://www.semanticscholar.org/paper/41976a41fcd90c259cda953560bef07f601f7741)).

Jedyny **mechanizm** z literatury, który daje dniom trendowym przewidywalność, to
klasteryzacja zmienności (Engle 1982, Taylor 1986): po kompresji zakresu następuje
ekspansja. **Kompresja przewiduje wielkość ruchu, nie kierunek.** Dlatego ORB po
kompresji jest strukturalnie „długim straddle'em": wysoka wariancja, niski WR — profil,
który wg doc 02 jest najgorszy pod prop firmę przy tym samym E.

### I.2 Katalog warunków i stan dowodów

| Warunek | Źródło | Kierunek efektu | Siła dowodu |
|---|---|---|---|
| **Kompresja zakresu**: NR4 / NR7 / inside day / NR7ID, „stretch" = 10-dniowa średnia min(\|O−H\|,\|O−L\|) | Crabel (1990) **[K]** ([opis](https://time-price-research-astrofin.blogspot.com/2023/09/nr4-nr7-narrow-range-4-7-id-inside-days.html)); testy: QuantifiedStrategies NR7 **[P]** ([1](https://www.quantifiedstrategies.com/nr7-trading-strategy-toby-crabel/), [2](https://quantifiedstrategies.substack.com/p/nr7-trading-strategy-the-narrow-range-70e)), Unger Academy Crabel ORB na Nasdaq **[P]** ([link](https://ungeracademy.com/blog/testing-toby-crabel-s-opening-range-breakout-does-it-really-work-code-backtest-on-nasdaq)) | ↑ zakres następnego dnia (pewne), ↑ P(trend day) (umiarkowane), kierunek: brak | mechanizm A, wynik P; Crabel raportował WR 60–70 % na S&P 1982–89 z wyjściem na close **[?]** |
| **Reżim realized vol** (tercyl RV_{t−1}, VIX) | Lundström 2017 **[A]**, Zarattini 2022-concentration (Brusco) | ↑ E brutto w wysokiej vol; ale patrz Daniel–Moskowitz: po panice trend gubi | A |
| **Gap otwarcia** (wielkość w ATR, kierunek vs trend) | statystyki gap fill NQ 2015–2025 **[P]** ([tradingstats](https://tradingstats.net/gap-fill-strategy/), [kiedy wypełniają](https://tradingstats.net/when-do-gaps-fill/)), ES/SPY **[P]** ([tradethatswing](https://tradethatswing.com/sp-500-spy-es-gap-fill-strategy-and-statistics/)), Plastun i in. (2020, NAJEF) „Price gap anomaly in the US stock market" **[A][?]** | małe gapy wypełniają się w większości sesji (fade), duże gapy (> ~1 ATR) częściej kontynuują (go) — próg do wyznaczenia z danych | P (liczby), A (istnienie anomalii) |
| **Długość OR** (5/15/30/60 min) vs **„noise area"** (open × (1 ± średni \|ruch\| do tej minuty z 14 dni)) | Zarattini–Aziz–Barbon 2024 (SSRN 4824172) **[A-WP]**; IB 60-min stats ES/NQ **[P]** ([tradingstats](https://tradingstats.net/initial-balance-breakout-statistics/)) | próg skalowany profilem zmienności intraday > sztywny OR; IB rozszerza się w jedną stronę w większości dni, w obie — rzadko | P; WP z wieloma stopniami swobody |
| **Wolumen relatywny otwarcia** (pierwsze 15 min / mediana 20 dni) | Zarattini „Stocks in Play" (SSRN 4729284) **[A-WP]**; Gao 2018: momentum silniejsze w dni wysokiego wolumenu **[A]** | ↑ kontynuacja w dni z anormalnym wolumenem | A dla indeksu (pośrednio) |
| **Zgodność z trendem dziennym** (TSMOM 20–60 d, close_{t−1} vs MA) | Moskowitz–Ooi–Pedersen 2012 **[A]** (horyzont miesięczny); filtr intraday: **[P]** | tylko wybicia w kierunku trendu; redukuje liczbę trade'ów ~o połowę | A na dłuższym horyzoncie, P intraday |
| **Volatility breakout Williamsa** (open ± k × zakres_{t−1}, k ≈ 0.5–0.7) | Williams **[K]**, Kaufman „Trading Systems and Methods" **[K]** ([QuantifiedStrategies](https://www.quantifiedstrategies.com/larry-williams-volatility-strategy/)) | wariant ORB bez okna czasowego; te same własności | K/P |
| **Pora dnia** (wybicie przed 10:30 ET; IB) | U-shape (Wood 1985; Harris 1986) **[A]**; IB stats **[P]** | wczesne wybicia mają więcej czasu na rozwinięcie; po lunchu wybicia częściej fałszywe | A (struktura), P (reguła) |
| **Fill na poziomie wybicia vs na close baru** | Brusco NQ audit **[P]** (A6) | różnica −15.7 % P&L — największy pojedynczy czynnik w całym audycie | do backtestu: fill = poziom + 1 tick slippage, nigdy close baru |
| **Fade nieudanego wybicia** | Mesfin 2026 („liquidity-grab reversals") **[A-WP]**: nie przeszło | — | negatywny |
| **Dni FOMC/CPI/NFP, OPEX, przełom miesiąca** | doc 01 §B | FOMC: brak wejść; TOM: bias long | A |

### I.3 Wyjścia dla ORB — co mówi replikacja i nasz silnik

* Brusco: ~75 % trade'ów kończy na stopie, ~22 % na close, 2–3 % na 10R. Cały edge
  brutto pochodzi z trade'ów trzymanych do close w dni trendowe.
* Silnik ryzyka (doc 07, profil „mixture" = mieszanka dni trendowych i szumu): **time exit
  ≥ breakeven@+1R ≥ trailing 1R ≫ target +1R ≫ target +0.5R**. Ciasny target zamienia
  ORB w strategię o wysokim WR i **ujemnym** E. Ciasny trailing (0.5R) też.
* Stop: przeciwna strona OR (Zarattini) lub k·ATR — obie wersje testujemy; stop w OR
  daje zmienny R, stop ATR daje stały R (lepszy pod prop-geometrię).

### I.4 Specyfikacje ORB do prerejestracji (parametry z literatury, nie z optymalizacji)

**ORB-1 „Kompresja → ekspansja" (Crabel):**
warunek: dzień t−1 to NR7 lub inside day **oraz** RV_{t−1} nie w dolnym tercylu
(koszt/zakres); OR = 15 min (08:30–08:45 CT); wejście stop-order na wybicie OR ±
1 tick tylko w kierunku znaku (close_{t−1} − MA20_daily); stop = przeciwna strona OR,
max 1.0×ATR_D/4; wyjście: close 14:55 CT lub breakeven po +1R; 1 trade/dzień.
Oczekiwanie: ~30–40 sygnałów/rok/instrument, WR 40–50 % (dzięki BE), b ≈ 1.3–1.8.

**ORB-2 „Noise area + wolumen" (Zarattini uproszczony):**
próg = open ± σ_intraday(t) gdzie σ_intraday(t) = średni \|ruch od open do minuty t\|
z 14 dni; wejście przy przebiciu progu w minutach 09:00–10:30 CT tylko gdy wolumen
pierwszych 15 min > 1.2 × mediana 20 dni; stop = próg przeciwny; wyjście close lub
trailing 1R. Oczekiwanie: ~60–90 sygnałów/rok.

**ORB-3 „Gap-and-go"**: gap otwarcia (open RTH vs settle_{t−1}) > 0.75×ATR_D w kierunku
trendu 20-d, wejście na wybicie OR 5-min w kierunku gapu do 09:30 CT; stop = połowa
gapu; wyjście close. Rzadkie (~15–25/rok), do łączenia z innymi.

**ORB-4 „90-min range NQ" (Brusco, reguły zamrożone 2022, [A6](appendix/A6_brusco_replications.md)):**
okno 08:30–10:00 CT, wejście na przebicie high/low okna w 10:00–14:30 CT, max 2 trade'y/dzień,
stop 100 pkt NQ, target 200 pkt, shorty flat na close, longi trzymane do 5 sesji. 10 lat, 1 725
trade'ów, t = 3.2–3.6, Sharpe 1.0–1.1, OOS po zamrożeniu (2022–25) Sharpe 1.1–1.5. **Nasza
wersja do testu: intraday-only (longi też flat na close) + wersja ES/MES ze stopem 0.5×ATR_D** —
sprawdzamy, ile edge'u pochodzi z trzymania przez noc (premia overnight), a ile z samego wybicia.

Siatka dozwolona (≤ 10 wariantów łącznie): OR ∈ {5, 15, 30, 90}, filtr vol ∈ {brak, tercyl},
wyjście ∈ {close, BE+close, trail 1R}. Wszystko logowane do deflated Sharpe.

## Część II — Intraday mean reversion na poziomie indeksu

### II.1 Dowody

| Praca | Instrument / próba | Reguła i wynik | Uwagi |
|---|---|---|---|
| Grant, Wolf & Yu (2005, JBF 29) **[A]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=689282)) | S&P 500 futures XI 1987–IX 2002 | po dużym ruchu otwarcia (open vs close_{t−1}, próg w σ) statystycznie istotne odwrócenie w ciągu dnia; silniejsze po dużych **dodatnich** otwarciach; **istotność „gwałtownie spada" po uwzględnieniu spreadu** | najbliższa nam praca; do replikacji 2016–2026 z prawdziwymi kosztami |
| Fung, Mok & Lam (2000, JBF 24) **[A]** ([SciDirect](https://www.sciencedirect.com/science/article/abs/pii/S0378426699000722)) | S&P 500 i Hang Seng futures | odwrócenie po ekstremalnych ruchach otwarcia; zyski po kosztach umiarkowane **[?]** | potwierdza Grant na innym rynku |
| Rentzler, Yu & Wolf (2006, JFM) **[A]** ([Wiley](https://onlinelibrary.wiley.com/doi/10.1002/fut.20226)) | futures walutowe | wzorce odwrócenia po otwarciu osłabły po wprowadzeniu Globex | ostrzeżenie: struktura sesji zmienia efekt |
| Yu, Rentzler & Wolf (2005, JOIM) **[A]** (SSRN 712168) | NQ futures | momentum lub reversal zależnie od znaku zwrotu poprzedniego dnia i overnight; zwrot overnight głównie **się odwraca** | wsparcie dla „fade overnight move" na NQ (stare dane) |
| Nagel (2012, RFS) **[A]** | cross-section akcji | zwroty z reversalu ↑ z VIX (płatność za płynność) | mechanizm dla filtra reżimu: reversal w stresie, mniejszy size |
| Baltussen, Da & Soebhag (2024) **[A-WP]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5039009)) | akcje, ostatnie 30 min | ostry **cross-sectional** reversal na końcu dnia | nie przenosi się na indeks; na indeksie działa momentum (Gao/Baltussen 2021) |
| Iwatsubo, Watkins & Xu (2018) **[A]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3021533)) | GC/platyna, Tokio i NY | variance ratio < 1 (mean reversion) w godzinach Tokio (liquidity trading), NY = informed | reversal w GC tylko w cienkich godzinach azjatyckich — koszt/ryzyko wykonania |
| Mesfin (2026) **[A-WP]** | MNQ 5-min 2021–25 | VWAP/OU reversion, gap fade: ujemne t po tarciu 2 pkt | negatywny wynik dla „ciągłego" MR |
| Connors RSI(2) **[P]** ([QuantifiedStrategies](https://www.quantifiedstrategies.com/rsi-2-strategy/)) | SPY dzienne | kup RSI(2) < 10 nad MA200, sprzedaj przy RSI > 60–70; WR ~70–75 %, ~20–30 trade'ów/rok | za rzadkie i wielodniowe (overnight) — nie pod prop intraday |
| Gap fill **[P]** (tradingstats NQ 2015–25; tradethatswing ES) | NQ/ES | małe gapy wypełniają się w większości; P(fill) maleje z wielkością gapu; większość wypełnień w pierwszej godzinie | do własnej replikacji z progiem w ATR |
| Andersen, Bollerslev, Diebold & Vega (2003 AER; 2007 JIE) **[A]** | ES/obligacje/FX wokół makro | ceny dostosowują się w minutach; brak systematycznego odwrócenia po 8:30 | „fade the news spike" nie ma poparcia |

### II.2 Co z tego wynika dla projektu

1. **Jedyny MR z poparciem akademickim na indeksie to reversal po dużym ruchu otwarcia**
   (Grant–Wolf–Yu; Fung–Mok–Lam; Yu–Rentzler–Wolf dla NQ). To jest naturalnie
   „frontloaded edge" (ruch powrotny następuje w pierwszej godzinie) — dokładnie profil,
   w którym wg doc 07 breakeven/time-exit działają, a ciasne stopy szkodzą.
2. **Ciągły MR do VWAP/średniej nie ma poparcia** i został sfalsyfikowany na MNQ.
3. **Reżim**: reversal ma wyższe E brutto w stresie (Nagel), ale i grubsze ogony; sizing
   ∝ 1/RV, nie wyłączanie.
4. **Stopy w MR**: Kaminski–Lo (2014) — stop-loss niszczy wartość w reżimie
   mean-reverting; zamiast stopu cenowego: **stop czasowy** + szeroki stop katastroficzny
   (2–3× normalny). Silnik (doc 07, profil frontload): time exit E +0.151 vs target
   +0.5R E −0.021.
5. **Częstotliwość**: warunek \|ruch otwarcia\| > 1σ zachodzi w ~15–20 % dni → 3–4
   sygnały/miesiąc/instrument. Za mało samodzielnie (doc 02 pkt 3) → łączyć ES + NQ +
   GC lub z ORB.

### II.3 Specyfikacje MR do prerejestracji

**MR-1 „Opening-move reversal" (Grant–Wolf–Yu, wersja 2026):**
sygnał o 09:00 CT: ruch = (close_09:00 − settle_{t−1}) / ATR_D; jeśli ruch > +0.6 →
short, < −0.6 → long (próg z literatury: „duży" = górne/dolne ~15 % rozkładu **[?]**);
brak wejścia w dni FOMC/CPI/NFP i gdy VIX/VIX3M > 1.1 (stres: tylko pół pozycji);
wyjście: powrót do settle_{t−1} (limit) **lub** 11:30 CT (time stop); stop
katastroficzny 1.5×ATR_D/4 od wejścia. Cel: WR 60–70 %, b ≈ 0.7–1.0.

**MR-2 „Gap fade warunkowy":** gap = open_RTH − settle_{t−1}; jeśli 0.25×ATR_D <
\|gap\| < 0.75×ATR_D i gap **przeciwny** do trendu 20-d → fade w stronę settle w
pierwszych 5 min; wyjście: wypełnienie gapu lub 10:30 CT; stop = 1×\|gap\| poza
open. (Duże gapy > 0.75 ATR → ORB-3, nie fade.)

**MR-3 (GC) „Fade overnight w oknie Londyn":** ruch 18:00–02:00 CT > 0.6×ATR_D →
fade od 02:00 CT (otwarcie Londynu) do 07:00 CT lub powrót do settle; tylko gdy
brak danych 08:30 tego dnia. Słabsze poparcie (Iwatsubo: MR w godzinach azjatyckich,
nie europejskich) — traktować jako eksploracyjny.

Siatka: próg ∈ {0.5, 0.6, 0.75}×ATR, time stop ∈ {10:30, 11:30}, filtr trendu ∈ {tak, nie}.

## Część III — Co jest najpewniej data-mined (nie prerejestrujemy)

* NR7 + konkretna godzina + konkretny target (za dużo stopni swobody, brak mechanizmu kierunku).
* RSI(2)-podobne progi na barach intraday (brak poparcia, Mesfin negatywny).
* „Fade newsa" po 8:30 (ABDV: brak odwrócenia).
* Fade nieudanego wybicia / „liquidity grab" (Mesfin negatywny).
* Wszystkie reguły z dniem tygodnia.
* ES/NQ spread reversion: dwie nogi = 2× koszt, limity kontraktów prop, ratio NDX/SPX
  nie jest stacjonarne w latach.
