# 01 — Research: co literatura naprawdę mówi o prostych strategiach na ES/GC

Data: 2026-09-12. Pełne raporty źródłowe (po angielsku, z linkami) są w
[`appendix/`](appendix/): A1 intraday ES, A2 reżimy/kalendarz/overfitting,
A3 złoto + specyfikacje kontraktów, A4 reguły prop firm + TradingView.

> **Zastrzeżenie metodologiczne.** Agenci researchowi mieli zablokowany dostęp
> (proxy) do SSRN, ScienceDirect, Wiley, OUP, NY Fed, cmegroup.com i tradingview.com.
> Każda cytowana praca została zweryfikowana co do istnienia (DOI / SSRN ID / tom i
> strony), ale liczby pochodzą z abstraktów i streszczeń, nie z pełnych tekstów
> (wyjątek: replikacja ORB Brusco na GitHubie — przeczytana w całości). Przed
> oparciem konkretnej reguły o daną pracę czytamy pełny tekst.

## 1. Dziesięć punktów kotwicznych (na nich budujemy)

1. **Domyślna odpowiedź literatury brzmi: proste reguły intraday na OHLCV nie mają
   edge'u netto.** Sullivan–Timmermann–White (1999, JF): 7 846 reguł technicznych na
   100 latach DJIA — najlepsza nie przeżywa out-of-sample ani na futures S&P.
   Marshall–Cahan–Cahan (2008, JEF): 7 846 reguł na 5-min SPDR — żadna po korekcie
   na data snooping. Mesfin (2026, arXiv 2605.04004): 14 rodzin sygnałów na 5-min MNQ
   2021–2025 (ORB, VWAP-reversion, gap fade, vol-regime…), walk-forward, t ≥ 2, tarcie
   2 pkt RT — **żadna nie przeszła**; max edge brutto 0.07–1.50 pkt NQ na trade.
   Wniosek: to, czego szukamy, jest **wąskie** i musi mieć mechanizm, nie wzorzec.

2. **Edge brutto skaluje się z zakresem dnia, koszty są stałe.** Stąd prawie każda
   prosta reguła wygląda lepiej w wysokiej zmienności i nie zarabia w niskiej po
   kosztach. To jest najważniejszy „efekt reżimu" i jest strukturalny, nie
   kierunkowy (A2, ocena końcowa).

3. **Sugestia „mean reversion przy niskim VIX, breakout przy wysokim" jest
   sprzeczna z literaturą.** Nagel (2012, RFS): zwroty z short-term reversal
   *rosną* z VIX (płatność za dostarczanie płynności). Gao et al. (2018, JFE):
   intraday momentum też silniejsze w dni wysokiej zmienności. Avramov et al.
   (2016, JFQA): momentum woli *płynne, spokojne* stany. Daniel–Moskowitz (2016):
   trend/breakout dostaje w kość w odbiciach po panice. Czyli: **VIX/realized vol to
   zmienna do sizingu i progu kosztowego, nie przełącznik kierunku.**

4. **Jedyny kandydat z recenzowanym poparciem, mechanizmem i niską rotacją na ES:
   momentum ostatnich 30 minut.** Gao–Han–Li–Zhou (2018, JFE 129): zwrot z
   pierwszych 30 min (od poprzedniego zamknięcia) prognozuje ostatnie 30 min SPY;
   silniejsze w dni wysokiej zmienności/wolumenu/makro. Baltussen–Da–Lammers–Martens
   (2021, JFE 142): to samo na 60+ futures 1974–2020, w tym S&P; mechanizm =
   gamma-hedging market makerów opcyjnych + rebalans lewarowanych ETF; efekt
   **odwraca się w kolejnych dniach** (nie trzymać przez noc). Ryzyko: era 0DTE po
   2021 mogła zmienić profil gammy; są nierecenzowane sygnały wygaśnięcia.

5. **ORB to zakład na realized vol, nie strukturalna alfa.** Zarattini–Aziz (2023)
   na QQQ/TQQQ: replikacja (Brusco) daje 0.07 $/akcję brutto, **zero netto przy
   ~2.2 ¢ slippage**, 76 % P&L z 2022. Lundström (2017): ORB na S&P futures — różnica
   ~150 bp/dzień między najwyższym a najniższym stanem zmienności. WR ORB ~25–35 %
   → z Monte Carlo (doc 02) wiemy, że to **zły profil pod prop firmę** przy tym samym E.

6. **Overnight drift (02:00–03:00 ET, otwarcie Europy) był realny i już go nie ma.**
   Boyarchenko–Larsen–Whelan (2023, RFS): ~3.6 % rocznie z jednej godziny, 1998–2019;
   ci sami autorzy (2026, „The Disappearing Overnight Drift"): **≈0 od 2021**.
   Bondarenko–Muravyev (2023, JFQA): cała średnia stopa zwrotu ES w ~4 h wokół
   otwarcia Europy; RTH to „szumowe zero". Nie budujemy na tym, ale zapamiętujemy:
   **średni dryf w RTH ≈ 0**, więc każdy edge intraday musi być warunkowy.

7. **Mean reversion intraday na poziomie indeksu ma słabe poparcie.** Grant–Wolf–Yu
   (2005, JBF): odwrócenie po dużym ruchu otwarcia na S&P futures 1987–2002,
   istotność „gwałtownie spada" po uwzględnieniu spreadu. RSI(2)/VWAP-reversion na
   indeksie: **brak prac recenzowanych**, Mesfin: silnie ujemne t po kosztach.
   Reversal jako *dostarczanie płynności* w stresie (Nagel) — tak, ale to wysoka
   wariancja, więc sizing w dół.

8. **Vol-targeting to najbardziej odporna „reguła reżimowa".** Moreira–Muir (2017, JF):
   ekspozycja ∝ 1/RV² podnosi Sharpe ~25 % dla rynku akcji. Harvey et al. (2018):
   poprawia Sharpe dla akcji, dla *towarów* tylko obcina ogony. Cederburg et al.
   (2020): to kontrola wariancji, nie alfa — **nie fitować współczynnika in-sample**.
   Pod prop firmę (trailing DD) to jest dokładnie to, czego chcemy.

9. **Kalendarz: przeżył turn-of-month (jako bias), reszta nie.** McConnell–Xu (2008):
   1926–2005 cała premia akcyjna w oknie [−1,+3] wokół końca miesiąca, 31/35 krajów;
   mechanizm: Etula et al. (2020, RFS). Pre-FOMC drift (Lucca–Moench 2015): zniknął po
   2015 (Kurov et al. 2021). Dzień tygodnia, święta, OPEX: nie kodować.

10. **Złoto jest drugim rynkiem, nie pierwszym.** Krótkie okno informacyjne
    (08:00–13:30 ET), trzy zaplanowane szoki (08:30 dane, 10:00 fix LBMA, 13:30
    settlement), reakcja na makro zmienia znak w zależności od reżimu (Hess et al.
    2008), autumn effect Baura (2013) odwrócił się (Potrykus 2024), safe-haven
    epizodyczny (12.03.2020 −4.9 % razem z akcjami), korelacja z VIX ≈ 0.06.
    Do tego depozyt % notional (6 → 9 % w miesiąc w 2026) i zawieszenie metali w Firm B
    (III–V 2026). Plus: GC jest trendowy na horyzoncie dni–miesięcy (TSMOM).

## 2. Co z tego wynika dla projektu

**Poprzeczka jest mierzalna:** z doc 02 — ~**+2 ticki netto na trade przy WR ≥ 60 %
i ≥ 2–3 trade'ach dziennie** daje P(pass) 80–90 % na koncie 50K z EOD-trailing.
Tyle wystarczy. Nie szukamy Sharpe 3, szukamy 2 ticków, które przeżyją deflated
Sharpe i walk-forward.

**Architektura strategii (hipoteza robocza, do sfalsyfikowania):**

```
sygnał kierunkowy  = mechanizm z literatury (pkt 4, 5, 7, 9)
filtr reżimu       = tylko dni, w których oczekiwany zakres (ATR/Yang-Zhang) > k × koszt RT
sizing             = vol-target: kontrakty ∝ 1 / RV (stały target, nie fitowany)
bezpieczniki       = sesja RTH, flat przed 15:05 CT, dzienny limit straty, brak wejść 14:00 ET FOMC
```

## 3. Kandydaci do testów (ranking wg jakości dowodów × dopasowania do prop)

> **Aktualizacja (doc 09):** po pre-testach na 15 latach danych 1-min lista poniżej jest zastąpiona
> przez G1–G5 z [doc 09 §7](09_empirical_pretests.md). C2 (fade ruchu otwarcia) i C5 (GC intraday)
> zostały sfalsyfikowane; C3 (ORB) przeżył tylko w wersji „gap-and-go"; C1 tylko w wysokiej vol.

| # | Kandydat | Mechanizm / źródło | Reguła (szkic) | Oczekiwany profil | Ryzyko |
|---|---|---|---|---|---|
| C1 | **ES late-day momentum** | gamma hedging, Gao 2018 / Baltussen 2021 | o 14:30 CT: kierunek = znak(close − settle_{t−1}) jeśli \|ruch\| > k·ATR; wyjście 14:58 CT | 1 trade/dzień, WR ~52–58 %, mały b | decay po 2021 (0DTE); 1 trade/dzień za mało — łączyć |
| C2 | **ES reversal po dużym ruchu otwarcia** | liquidity provision, Grant 2005 / Nagel 2012 | jeśli \|open−settle\| lub ruch 08:30–09:00 CT > k·ATR → fade do VWAP/settle, stop x·ATR | WR wysoki (60–70 %), b < 1 | koszty (spread), gruba lewa strona w dni newsowe |
| C3 | **ES ORB warunkowany reżimem vol** | Lundström 2017 | 15/30-min OR, wejście na wybicie tylko gdy RV_{t−1} w górnym tercylu, stop = OR opp., target ATR | WR 30–40 %, b > 1.5 | profil anty-prop (doc 02); traktować jako benchmark |
| C4 | **Turn-of-month long bias** | McConnell–Xu 2008 | w oknie [−1,+3] blokada shortów / +1 kontrakt long | filtr, nie strategia | efekt osłabiony |
| C5 | **GC session-trend w oknie London/NY** | Sobti 2021 (info share), TSMOM | 08:20–13:30 ET, kierunek = dzienny TSMOM (20–60 d), wejście na pullback, flat 13:25 ET | drugi rynek, dodaje trade'y/dzień | eventy 08:30/10:00, depozyt, dostępność w firmach |
| O1 | **Overlay: vol-target + próg kosztowy** | Moreira–Muir 2017 | rozmiar ∝ 1/RV_{20d}; trade tylko gdy ATR_{14} > k × koszt RT | zmniejsza wariancję we wszystkich | k i target ustalone ex ante, nie fitowane |

Kolejność testów: **C1 → C2 → O1 na obu → C4 jako filtr → C5 → C3 tylko jako
porównanie.** Szczegółowe, prerejestrowane specyfikacje C2 (MR-1/2/3) i C3 (ORB-1/2/3)
są w [doc 06](06_conditional_orb_and_mean_reversion.md); reguły wyjścia i sizing w
[doc 07](07_risk_engine.md); NQ jako drugi instrument do tych samych testów w [doc 05](05_nq_vs_es.md). Każdy kandydat dostaje **jedną** prerejestrowaną specyfikację
(parametry z literatury) + siatkę ≤ 10 wariantów, wszystkie zalogowane do
deflated Sharpe.

## 4. Czego NIE robimy (i dlaczego)

* Overnight drift 02:00–03:00 ET — wygasł (pkt 6).
* Pre-FOMC drift jako trade — wygasł po 2015; zostaje tylko „brak wejść przed 14:00 ET".
* Dzień tygodnia / święta / OPEX / cykl FOMC parzystych tygodni — brak poparcia lub
  za dużo stopni swobody.
* Strategie Zarattiniego w wersjach z wieloma parametrami (noise band + trailing +
  vol target + ladder exits) — inkrement Sharpe jest najpewniej in-sample.
* Cokolwiek, co wymaga mikrostruktury (order flow, DOM, sub-sekundowe dane) —
  poza zakresem TradingView i poza regulaminami prop (HFT).
* Optymalizacja parametrów po WR — WR jest wynikiem, nie celem; celem jest E/σ.

## 5. Bibliografia skrócona (pełne wpisy z linkami w aneksach)

Sullivan, Timmermann & White 1999 JF · White 2000 Econometrica · Hansen 2005 JBES ·
Marshall, Cahan & Cahan 2008 JEF · Bailey, Borwein, López de Prado & Zhu 2014 AMS ·
Bailey & López de Prado 2014 JPM · Harvey & Liu 2015 JPM · Harvey, Liu & Zhu 2016 RFS ·
López de Prado 2018 · Arnott, Harvey & Markowitz 2019 JFDS · Mesfin 2026 arXiv ·
Gao, Han, Li & Zhou 2018 JFE · Baltussen, Da, Lammers & Martens 2021 JFE ·
Zarattini & Aziz 2023 SSRN · Zarattini, Barbon & Aziz 2024 SSRN · Zarattini, Aziz & Barbon 2024 SSRN ·
Holmberg, Lönnbark & Lundström 2013 FRL · Lundström 2017 WP · Grant, Wolf & Yu 2005 JBF ·
Boyarchenko, Larsen & Whelan 2023 RFS / 2026 WP · Bondarenko & Muravyev 2023 JFQA ·
Cooper, Cliff & Gulen 2008 · Lou, Polk & Skouras 2019 JFE · Nagel 2012 RFS ·
Daniel & Moskowitz 2016 JFE · Avramov, Cheng & Hameed 2016 JFQA · Cheng et al. 2017 JFQA ·
Moreira & Muir 2017 JF · Harvey et al. 2018 JPM · Cederburg et al. 2020 JFE ·
Hamilton 1989 · Ang & Bekaert 2002 RFS · Kritzman, Page & Turkington 2012 FAJ ·
Simon & Campasano 2014 JoD · Johnson 2017 JFQA · Fassas & Hourvouliades 2019 JRFM ·
Parkinson 1980 · Garman & Klass 1980 · Yang & Zhang 2000 · Ariel 1987 · Lakonishok & Smidt 1988 ·
McConnell & Xu 2008 FAJ · Etula et al. 2020 RFS · Lucca & Moench 2015 JF · Kurov, Wolfe & Gilbert 2021 FRL ·
Cieslak, Morse & Vissing-Jorgensen 2019 JF · Caminschi & Heaney 2014 JFM · Elder, Miao & Ramchander 2012 JBF ·
Hess, Huang & Niessen 2008 FMPM · Awartani, Hussain & Virk 2024 IRFA · Sobti, Sehgal & Ilango 2021 IRFA ·
Baur 2013 RIBF · Potrykus & Augustynowicz 2024 · Moskowitz, Ooi & Pedersen 2012 JFE · Hurst, Ooi & Pedersen 2017 JPM ·
Baur & Lucey 2010 · Baur & McDermott 2010 JBF.
