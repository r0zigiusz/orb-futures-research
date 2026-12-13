# 07 — Silnik zarządzania ryzykiem: teoria, dowody, symulacja

Dwa poziomy: (A) reguły wyjścia z pojedynczego trade'u (stop, target, breakeven,
trailing, scale-out, scale-in, time exit) i (B) sizing na poziomie konta w trakcie
ewaluacji (stały, pół pozycji do bufora, redukcja po stratnym dniu, rozmiar ∝ „poduszka"
do bariery, bold, anti-martingale). Kod: [`research/mc_risk_engine.py`](../research/mc_risk_engine.py);
pełne tabele: [`results_risk_engine_base.md`](../research/results_risk_engine_base.md)
(edge 0.3R / szum 1.5R) i [`results_risk_engine_strong_signal.md`](../research/results_risk_engine_strong_signal.md)
(edge 0.5R / szum 1.0R).

> Status źródeł: agent literaturowy dla tej sekcji został przerwany limitem sesji po
> zebraniu linków; linki poniżej są z jego zweryfikowanych wyszukiwań, treść z mojej
> wiedzy o tych pracach (oznaczenia jak w doc 06).

## 1. Teoria — cztery wyniki, które ustawiają cały silnik

### 1.1 Reguły wyjścia nie tworzą edge'u (optional stopping)
Dla ceny będącej martyngałem (brak dryfu) wartość oczekiwana P&L przy **każdej**
ograniczonej regule stopu wynosi zero (twierdzenie Dooba). Przy stałym dryfie μ:
E[P&L] = μ · E[czas trzymania] − koszty. Czyli: stop, target, breakeven, trailing zmieniają
tylko **kształt** rozkładu (WR vs payoff) i czas trzymania, nie E. **Kaminski & Lo (2014,
J. Financial Markets)** **[A]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=968338),
[MIT OA](https://dspace.mit.edu/handle/1721.1/114876)) formalizują to: stop-loss dodaje
wartość wtedy i tylko wtedy, gdy zwroty mają dodatnią autokorelację / persystencję
reżimów (momentum); w reżimie mean-reverting stop-loss **niszczy** wartość. Nasza
symulacja (§3, profil „zero"): każda reguła bez targetu daje E = −0.124R = −koszt,
co do trzeciego miejsca.

### 1.2 Gra korzystna: graj ostrożnie; gra niekorzystna: graj odważnie (Dubins–Savage)
**Dubins & Savage (1965/1976, „How to Gamble If You Must")** **[K]**: przy ujemnym
edge'u prawdopodobieństwo osiągnięcia celu przed ruiną maksymalizuje **bold play**
(stawiaj max), przy dodatnim — **timid play** (stawiaj minimum). Symulacja §4:
pula subfair — bold 2× daje P(pass) 18.5 % vs 11.8 % stały; pula superfair —
„cushion" 66 % vs bold 44 %. **Wniosek dla prop firm: firmy zarabiają na tym, że
większość klientów ma edge ≤ 0 i gra odważnie; my mamy grać ostrożnie tylko wtedy,
gdy edge naprawdę jest dodatni — i to jest jedyny powód, dla którego rygor doc 04 ma sens.**

### 1.3 Termin zmienia odpowiedź (Browne)
**Browne (1999, Adv. Appl. Prob.) „Reaching goals by a deadline"** **[A]**
([SSRN](https://doi.org/10.2139/ssrn.703)) i **Browne (2000, Management Science)** **[A]**
([PDF](https://business.columbia.edu/sites/default/files-efs/pubfiles/840/MS_article.pdf)):
strategia maksymalizująca P(cel przed terminem) zachowuje się jak delta opcji
binarnej — rośnie, gdy jesteśmy za planem i zbliża się termin, maleje, gdy jesteśmy
przed. Symulacja §4: z limitem 30 dni „cushion" spada z 66 % do 27 %, a stały rozmiar
(39 %) i anti-martingale (46 %) wygrywają. **Ewaluacje z limitem czasu (Firm B 4.0: 30
dni) wymuszają większy rozmiar niż ewaluacje bez limitu (Firm A, Firm C).**

### 1.4 Ograniczenie drawdownu → ekspozycja ∝ poduszka (Grossman–Zhou, CPPI)
**Grossman & Zhou (1993, Math. Finance)** **[A]** ([Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9965.1993.tb00044.x)):
przy ograniczeniu maksymalnego drawdownu optymalna ekspozycja jest proporcjonalna do
(kapitał − floor). Dla trailing drawdownu floor = HWM − D, czyli rozmiar ∝ poduszka do
bariery. To jest nasza reguła „cushion" — najlepsza bez limitu czasu (§4).
**Kelly** (Thorp 2006 **[A]** [PDF](https://gwern.net/doc/statistics/decision/2006-thorp.pdf);
MacLean, Thorp & Ziemba 2010 **[A]** [PDF](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf)):
przy frakcji c pełnego Kelly'ego P(kiedykolwiek spaść do x kapitału) ≈ x^{2/c − 1}; pół
Kelly: P(−50 %) = 12.5 %. Na koncie prop „kapitał" to D (2 000–2 500 $), nie 50 000 $ —
więc Kelly liczony od D daje rozmiary, które i tak są poniżej limitów kontraktów.

## 2. Dowody empiryczne o regułach wyjścia

| Reguła | Źródło | Wynik | Implikacja |
|---|---|---|---|
| Stop-loss na portfelu momentum | Han, Zhou & Zhu (2016) **[A-WP]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2407199)) | stop 10 %/mies. obcina crashe momentum, podnosi Sharpe | stop pomaga tam, gdzie jest persystencja (breakout/trend), nie w MR |
| Stop-loss na akcjach | Lei & Li (2009) **[A]** ([SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1214737)) | stopy średnio nie podnoszą zwrotu, obniżają ryzyko | stop = narzędzie wariancji, nie E |
| Trailing stop — analiza | Glynn & Iglehart (1995, Mgmt Sci) **[A]** ([INFORMS](https://pubsonline.informs.org/doi/10.1287/mnsc.41.6.1096)); Dai i in. (2021, IRF) **[A]** ([Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/irfi.12328)); „Optimal trading with a trailing stop" ([arXiv 1701.03960](https://arxiv.org/pdf/1701.03960)) | trailing redukuje ryzyko; optymalna szerokość zależy od stosunku dryfu do szumu | ciasny trailing (≤ 0.5R) systematycznie szkodzi (§3) |
| Stop w handlu OU / mean reversion | Leung & Li (2015, IJTAF) **[A]** | w modelu OU optymalny jest take-profit; wymuszony stop-loss obniża wartość | MR: stop czasowy + katastroficzny, nie ciasny |
| Volatility targeting | Moreira–Muir 2017; Harvey i in. 2018 (doc 01) | ↓ wariancja, ↑ Sharpe dla akcji | rozmiar ∝ 1/RV |
| Scale-out / pyramiding | Carver „Systematic Trading", Kaufman „Trading Systems and Methods" **[K]** | scale-out obniża E systemów trendowych (obcina prawy ogon); pyramiding dodaje ryzyko bez edge'u, jeśli sygnał nie jest ponownie potwierdzony | zgodne z §3 |
| ATR-stop vs stały $ | Kaufman **[K]**; practitioner **[P]** | ATR-stop mniej fałszywych stopów, lepszy Sharpe | stop = k·ATR, k stałe |

## 3. Symulacja A — reguły wyjścia × profil sygnału

Model: ścieżka 120 kroków, szum 1.5R (bazowo) na okno, koszt 0.12R (ES: 2.4 ticka na
20-tickowy stop), stop wypełniany po cenie rynkowej po przebiciu (z „overshootem"),
target po cenie limitu. Profile: **constant** (dryf równomierny), **frontload** (dryf
wygasający — jak reversal po ruchu otwarcia), **mixture** (30 % dni „trendowych" z dużym
dryfem, 70 % szumu — jak ORB), **zero** (kontrola).

### 3.1 Wynik główny (edge 0.30R, szum 1.5R) — E netto / E/σ / P(pass) 50K EOD-trail, 3 trade'y/dzień

| Reguła | constant | frontload | mixture | zero (kontrola) |
|---|---|---|---|---|
| A0 stop −1R, time exit | +0.110 / 0.080 / **50 %** | +0.151 / 0.111 / 60 % | +0.133 / 0.093 / **54 %** | −0.124 |
| A1 target +1R | −0.020 / −0.020 / 19 % | +0.058 / 0.060 / 48 % | −0.030 / −0.030 / 17 % | −0.157 |
| A2 target +0.5R (WR 69–74 %) | −0.095 / −0.132 / 1 % | −0.021 / −0.031 / 12 % | −0.103 / −0.142 / 0 % | −0.173 |
| A3 target +2R | +0.070 / 0.056 / 43 % | +0.126 / 0.100 / 57 % | +0.074 / 0.059 / 43 % | −0.135 |
| A4 breakeven @+0.5R | +0.058 / 0.047 / 40 % | +0.126 / 0.104 / 62 % | +0.084 / 0.065 / 47 % | −0.124 |
| A5 breakeven @+1R | +0.098 / 0.073 / 48 % | +0.147 / 0.111 / 61 % | +0.122 / 0.087 / 52 % | −0.124 |
| A6 trailing 1R | +0.044 / 0.037 / 38 % | +0.124 / 0.106 / **63 %** | +0.070 / 0.056 / 44 % | −0.124 |
| A7 trailing 0.5R | −0.060 / −0.083 / 4 % | +0.035 / 0.046 / 47 % | −0.050 / −0.067 / 7 % | −0.124 |
| A8 scale-out ½ @+0.5R + BE + trail | −0.038 / −0.045 / 11 % | +0.043 / 0.054 / 50 % | −0.028 / −0.033 / 14 % | −0.147 |
| A9 scale-out ½ @+1R, reszta +2R | +0.020 / 0.019 / 31 % | +0.090 / 0.086 / 57 % | +0.017 / 0.016 / 30 % | −0.146 |
| A10 scale-in ½ @+0.5R, target +1R | −0.033 / −0.058 / 4 % | −0.004 / −0.007 / 18 % | −0.037 / −0.066 / 3 % | −0.108 |
| A11 scale-in ½ @+0.5R, trail 1R | +0.024 / 0.031 / 38 % | +0.053 / 0.068 / 58 % | +0.048 / 0.058 / 53 % | −0.079 |
| A12 szeroki stop −2R, target +1R | +0.016 / 0.029 / 37 % | +0.040 / 0.073 / 63 % | +0.002 / 0.004 / 23 % | −0.081 |

### 3.2 Wynik przy silnym sygnale (edge 0.50R, szum 1.0R)
Profil frontload: wszystkie reguły zbiegają do E/σ ≈ 0.38; targety +1R (E +0.287, WR 68 %)
i scale-out (E/σ 0.39–0.40) przestają szkodzić, P(pass) > 99 % dla każdej. Profil
mixture: target +0.5R nadal E ≈ 0 (P(pass) 16 %), time exit / BE@1R / trailing 1R
E +0.35–0.37, P(pass) 97 %.

### 3.3 Wnioski A (twarde)
1. **Wysoki WR musi pochodzić z sygnału, nie z wyjść.** Ciasny target podnosi WR do
   70 %+ i jednocześnie zamienia dodatnie E w ujemne, bo obcina winnery, a koszt jest
   stały. To pogodzenie z doc 02: tam „wyższy WR przy tym samym E" był lepszy —
   tu widać, że wyjściami nie da się podnieść WR bez utraty E, chyba że edge/szum
   jest duży (§3.2).
2. **Profil sygnału decyduje o wyjściu:**
   * frontload (MR po ruchu otwarcia): time exit ≈ breakeven@+1R ≈ trailing 1R
     (E/σ 0.10–0.11); przy silnym sygnale także target +1R;
   * mixture (ORB / breakout): time exit lub breakeven@+1R; trailing 1R traci ~40 % E;
   * constant: nic nie bije time exitu.
3. **Ciasny trailing (0.5R), scale-out z BE, scale-in do targetu — konsekwentnie
   szkodzą** w każdym profilu przy realistycznym edge/szum.
4. **Breakeven @+1R jest bezpiecznym domyślnym**: prawie nie kosztuje E (−5…−10 %),
   obniża σ i średnią stratę; breakeven @+0.5R kosztuje więcej.
5. **Szeroki stop (−2R) z małym targetem** daje WR 62–64 %, ale E/σ gorsze niż time exit —
   i wymaga 2× mniejszej pozycji przy tym samym $ ryzyku.
6. Koszt bariery: każda reguła z dwoma barierami (stop + target) płaci „overshoot" dwa
   razy (kontrola zero: −0.157 vs −0.124). W realu = slippage na stopie + niewypełnione
   limity. Wliczać do backtestu (stop: fill po cenie następnego ticka, target: limit).

## 4. Symulacja B — sizing w ewaluacji (50K EOD-trail D = 8R, T = 12R, 3 trade'y/dzień)

Pula superfair: WR 60 %, win +1R, loss −1R, koszt 0.12R → E = +0.079R, E/σ = 0.081.

| Reguła sizingu | bez limitu: P(pass) / mediana dni | limit 30 dni: P(pass) | DLL 4R + consistency 40 %: P(pass) / P(dzień ≤ −DLL) |
|---|---|---|---|
| stały 1R | 54.7 % / 22 | 38.9 % | 54.9 % / 0 % |
| ½ pozycji do bufora +2R | 61.7 % / 37 | 23.9 % | 61.6 % / 0 % |
| ½ po stratnym dniu | 59.0 % / 29 | 30.7 % | 58.9 % / 0 % |
| cushion konserwatywny (0.75 × poduszka/D, cap 1.5) | 64.3 % / 51 | 15.8 % | 64.6 % / 0 % |
| **cushion (poduszka/D, cap 2)** | **65.8 % / 37** | 26.8 % | **66.0 %** / 0 % |
| anti-martingale (1.5R po zyskownym dniu) | 49.4 % / 14 | **45.6 %** | 49.1 % / **44 %** |
| bold 2R | 43.8 % / 7 | 44.0 % | 41.3 % / **75 %** |

Pula subfair (E = −0.039R): bold 18.5 %, anti-martingale 15.0 %, stały 11.8 %, cushion 7.2 %
— dokładnie Dubins–Savage.

### 4.1 Wnioski B
1. **Bez limitu czasu**: rozmiar ∝ poduszka do bariery (Grossman–Zhou) daje +11 p.p.
   P(pass) vs stały rozmiar, kosztem 1.7× dłuższego czasu (i większej liczby opłat
   miesięcznych — to trzeba doliczyć do EV).
2. **Z limitem 30 dni**: odwrotnie — stały lub lekko rosnący rozmiar; „cushion" i
   „pół pozycji" przegrywają przez timeouty. Wybór firmy (limit czasu czy nie) zmienia
   optymalny sizing.
3. **Twardy DLL** (Firm A Live, Firm F-2, Firm H) eliminuje anti-martingale i bold:
   44–75 % ścieżek dotyka DLL. Przy DLL rozmiar jednego trade'u ≤ 10–15 % DLL i
   ≤ 3–4 trade'y dziennie.
4. **Consistency 40 %** przy 3 trade'ach/dzień o rozmiarze 1R nie ma wpływu (najlepszy dzień
   ≤ 3R ≪ 40 % × 12R). Zaczyna szkodzić dopiero przy rozmiarze ≥ 2R lub przy ORB z długim
   ogonem (jeden dzień +6R). Wniosek: **ogon prawy ORB koliduje z consistency rule** —
   kolejny argument za profilem MR.
5. **Bold play ma sens tylko przy ujemnym edge'u** — czyli dla nas nigdy; jeśli backtest
   nie daje E > 0 z t ≥ 3, prop firma nie jest loterią, w którą warto grać.

## 5. Silnik ryzyka — specyfikacja do implementacji (Python i Pine)

```
POZIOM TRADE'U
  R           = k × ATR_D(14)/4  (k z prerejestracji; stały $ ryzyka = R × kontrakty)
  stop        = katastroficzny (MR: 1.5–2× normalny, ORB: przeciwna strona OR lub 1×)
  breakeven   = po +1R (nie +0.5R)
  time exit   = MR: 11:30 CT; ORB: 14:55 CT
  target      = tylko MR i tylko gdy edge/szum potwierdzony w backteście (§3.2)
  trailing    = tylko ORB, szerokość ≥ 1R
  zakaz       = scale-out z BE, scale-in, trailing < 1R

POZIOM KONTA (ewaluacja)
  kontrakty   = floor( min( R_DLL, R_geom, R_cons ) / (R_ticks × tick_value) )
    R_DLL     = 0.10–0.15 × DLL
    R_geom    = D / 8 … D / 10  (bez limitu czasu: cushion × D/8, cap 2×; z limitem: stały)
    R_cons    = 0.4 × target / max_trades_day / b_max   (ochrona consistency)
  vol-target  = kontrakty × min(1, RV_target / RV_20d)  (stały RV_target, nie fitowany)
  dzień       = stop nowych wejść po −0.6 × DLL lub po max_trades_day
  FOMC/CPI/NFP= brak wejść 30 min przed i po
```

## 6. Co jeszcze trzeba zbadać na danych (nie da się w symulacji)
* Rzeczywisty profil dryfu każdego kandydata (MFE/MAE w czasie) — to decyduje o
  wyjściu; z backtestu wyciągamy średnią ścieżkę P&L po wejściu w koszach 5-min.
* Rzeczywisty overshoot stopów na ES/NQ/GC 1-min (ile ticków ponad stop w dni
  newsowe) — kalibruje koszt bariery.
* Autokorelacja dzienna P&L strategii (czy „½ po stratnym dniu" ma podstawy) —
  zwykle brak, ale sprawdzamy.
