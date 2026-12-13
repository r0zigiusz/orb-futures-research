# 21 — ML pod ORB30 na MNQ: metodologia, test wykonalności i werdykt

Kod: [`research/ml_feasibility.py`](../research/ml_feasibility.py) (walk-forward),
[`research/ml_filter_cycle.py`](../research/ml_filter_cycle.py) (filtr ML w silniku audytu),
[`research/eval_clock_sensitivity.py`](../research/eval_clock_sensitivity.py) (zegar ewaluacji × reguły konta).
Rejestr prób w tej rundzie: 2 etykiety (TP 1R, TP 0,5R) × 2 modele × 1 zestaw cech = **4 konfiguracje**, bez strojenia.

## 1. Co ML może tu zrobić, a czego nie

**Nie:** „znaleźć optymalne parametry, żeby być zyskownym". Mamy ~1 160 wybić ORB30 na NQ (2021-11 → 2026-09).
Po podziale train/test zostaje ~300–500 obserwacji testowych. Przy σ ≈ 1R minimalny wykrywalny efekt na
poziomie t = 2 to ~0,1R — dokładnie rząd wielkości naszej przewagi. Każda siatka parametrów na takiej próbie
generuje „zwycięzców" z samego szumu (Bailey–López de Prado: przy ~45 konfiguracjach oczekiwany najlepszy
Sharpe in-sample pod hipotezą zerową ≈ 1,0). Dlatego optymalizacja parametrów ML jest tu **najpewniejszą
drogą do fałszywej przewagi**.

**Tak:** jeden model klasyfikacyjny z hipotezą ekonomiczną: *czy dzisiejsze wybicie jest dniem kontynuacji?*
Cechy znane o 10:00 ET, jedna etykieta ustalona z góry, walk-forward po latach, placebo, kalibracja, i
ostateczna ocena **w silniku kont**, nie po AUC.

## 2. Protokół (gdybyśmy szli dalej)

| Element | Specyfikacja |
|---|---|
| Instrument | MNQ, jeden |
| Sygnał bazowy | ORB30, pierwsze wybicie dowolnej strony, wejście stop na krawędzi, SL przeciwna strona (R = szerokość OR) |
| Etykieta | y = 1, gdy cena osiąga +1R przed −1R do 15:55 ET (TP 0,5R jako drugi, gorszy wariant — §3) |
| Cechy (wszystkie znane o 10:00) | szerokość OR / ATR14, gap / ATR (ze znakiem w kierunku wybicia), wolumen 09:30–10:00 / mediana 20 dni, zakres poprzedniego dnia / ATR, znak trendu (close_{t−1} vs MA20) × kierunek, RV20, zakres nocny / ATR, minuta wybicia, dzień tygodnia, strona |
| Model główny | regresja logistyczna L2 (C = 0,3), standaryzacja — interpretowalna, 10 cech |
| Model kontrolny | gradient boosting głębokości 2, ≤ 60 drzew, silna regularyzacja |
| Walidacja | walk-forward po roku (trening na latach < Y, test na Y), embargo naturalne przez granice lat; placebo z przetasowanymi etykietami |
| Decyzja | handluj, gdy p̂ ≥ próg; próg = break-even dla etykiety + margines, ustalany **tylko** na treningu |
| Metryki | AUC OOS vs placebo, Brier, E(R) na wybranych dniach vs bezwarunkowo, n dni/rok, następnie EV w `prop_engine` audytu |
| Podział | trening 2021-11 → 2024-12, test 2025-01 → 2026-09 (już oglądane przy selekcji — retrospektywa), **prawdziwy hold-out = sesje po 11 IX 2026** |
| Kontrola prób | każda konfiguracja do rejestru; DSR z liczbą prób; bez „poprawek po wyniku" |

## 3. Test wykonalności (wykonany, NQ, walk-forward 2023–2026)

| Etykieta | n OOS | AUC | AUC placebo | E bezwarunkowo | E dni z p̂ w górnym tercylu | lata OOS |
|---|---|---|---|---|---|---|
| **+1R przed −1R** | 911 | **0,632** | 0,541 | +0,057R | **+0,134R (n = 304)** | 2023 +0,10, 2024 +0,26, 2025 +0,11, 2026 −0,01 (n = 23) |
| +0,5R przed −1R | 911 | 0,559 | 0,506 | +0,028R | +0,038R | 2023 +0,09, 2024 +0,04, **2025 −0,05, 2026 −0,02** |

Najsilniejsza cecha: **szerokość OR / ATR** (AUC 0,61) — wąski zakres otwarcia względem normalnego dnia
częściej kontynuuje. Reszta cech ≈ 0,52–0,54. To jest sygnał realny i ma sens ekonomiczny (kompresja →
ekspansja, jak u Crabela i w wariancie `ORB_SMALL` audytu), ale **działa tylko dla etykiety +1R**.

**Wariant wysokiego WR / niskiego RR (TP 0,5R) nie daje się uratować modelem:**
bazowy hit-rate 63,7 % vs break-even 67,1 %; najlepsza selekcja podnosi E do +0,04R, a lata 2025–2026 są
ujemne. Niska wariancja na trade nie jest tu źródłem przewagi — jest jej kosztem.

## 4. Filtr ML w silniku kont (v4, pierwszy cykl, 5 × 150K, lata ≥ 2023)

| Filtr | sygnałów funded | P(pass ≤ 5 sesji) | P(wypłata) | EV 5 kont |
|---|---|---|---|---|
| brak, HOLD, T/D 2,0 | 604 | 23,0 % | 22,1 % | −$792 |
| brak, HOLD, T/D 1,5 | 604 | 29,8 % | 28,7 % | −$707 |
| **ML górny tercyl, HOLD, T/D 2,0** | 243 | **11,9 %** | 10,5 % | **−$926** |
| ML górny tercyl, HOLD, T/D 1,5 | 243 | 17,1 % | 15,1 % | −$867 |

**Filtr podnosi jakość na trade o 130 %, a EV kont pogarsza.** Handluje w 1/3 dni, więc pięciosesyjna
ewaluacja dostaje 1–2 sygnały i nie ma z czego zdać. Na koncie już zdanym filtr nic nie dodaje
(HOLD: $2 395 vs $2 457 na 5 kont do pierwszej wypłaty). To jest strukturalna sprzeczność projektu:
**szybki pass potrzebuje częstotliwości, a przewaga potrzebuje selektywności.**

## 5. Czy problem jest w „5 dniach"? Nie.

Silnik v3 audytu, 5 × 150K, 250 sesji, pełna historia / od 2025:

| Scenariusz | pass-rate | EV 5 kont (cała) | mediana | P(zysk) | EV 5 kont (2025+) |
|---|---|---|---|---|---|
| baza audytu (5 sesji, cons 40 %, sizing 10 % poduszki) | 25 % | −$1 969 | −$3 250 | 22 % | −$2 984 |
| zegar 20 sesji | 30 % | −$1 914 | −$3 250 | 22 % | −$2 233 |
| zegar 40 sesji | 31 % | −$2 297 | −$3 250 | 19 % | −$2 578 |
| 20 sesji + stały R 450 $ na funded | 30 % | +$1 226 | −$2 000 | 42 % | +$800 |
| 20 sesji + stały R + **bez consistency** | 30 % | +$4 849 | −$1 095 | 48 % | +$3 446 |
| 20 sesji + stały R + T/D 1,5 | 38 % | +$2 493 | −$965 | 46 % | +$2 102 |
| 40 sesji + stały R + T/D 1,5 + bez cons | 39 % | +$4 991 | −$2 000 | 47 % | +$3 490 |

Wydłużenie zegara z 5 do 40 sesji podnosi zdawalność z 25 % do 31 % i nic nie zmienia w EV. To, co
zmienia znak, to **reguły konta**: stałe ryzyko na funded (zamiast kurczącego się z poduszką) i brak
consistency rule. Ale nawet w najlepszej komórce: **mediana −$1 000…−$2 000, P(zysk) < 50 %, p05 −$8…−10 tys.**
Średnia jest dodatnia wyłącznie dzięki prawemu ogonowi.

## 6. Werdykt — myśląc krytycznie

1. **Nie mamy matematycznej przewagi nad propami z tym sygnałem.** Sygnał ma ~+0,1R na trade przy jednym
   wejściu dziennie, widoczny w 2022–2024, nieudowodniony w 2025–2026 (audyt i ja niezależnie). To za mało,
   żeby pokryć ewaluacje przy 25–39 % zdawalności; pod najkorzystniejszymi regułami daje dodatnią średnią
   z ujemną medianą, czyli loterię z lekko dodatnim EV i <50 % szans na zysk.
2. **Wypukłość wypłat nie zastępuje przewagi.** Firmy ją wyceniają: consistency, kurcząca się poduszka,
   T/D 2,0, opłaty. Jedyny sposób, w jaki „ograsz propy", to realny edge w sygnale ≥ ~+0,2R/trade
   przy ≥ 1 sygnale dziennie, albo 2× więcej sygnałów przy obecnym E. Ani ORB30, ani ML na 1 160 próbkach
   tego nie dostarczają.
3. **Wysoki WR / niskie RR jako cel jest sprzeczny z danymi.** Struktura TP 0,5R ma stabilne 64–67 % WR
   przez 15 lat i 4 zbiory, ale wyjada 2/3 przewagi; próg break-even 67 % jest nieosiągalny. Jeśli ma być
   „niska wariancja", to przez sizing (stały mały R), nie przez target.
4. **ML tak, ale w innej roli.** Klasyfikator kontynuacji ma sygnał (AUC 0,63 OOS, jedna cecha dominuje),
   jednak jako *filtr* obniża częstotliwość i szkodzi. Jedyna wersja, która nie łamie ograniczenia
   częstotliwości, to **sizing od p̂** (handluj każdy dzień, ryzykuj więcej przy wysokim p̂, mniej przy
   niskim) — to jest jedna, konkretna, prerejestrowana hipoteza do sprawdzenia w silniku audytu na sesjach
   po 11 IX 2026. Nie obiecuję, że zmieni znak mediany.

## 7. Co realnie zrobić dalej (do wyboru)

| Opcja | Co daje | Koszt / ryzyko |
|---|---|---|
| **A. Dłuższa historia CME** (np. NQ 1-min 2010–2026 od komercyjnego dostawcy) | rozstrzyga, czy edge 2022–24 to reżim czy fluke; 3× większa próba pod ML | mały; **najwyższy stosunek informacji do ceny** |
| B. Test „sizing od p̂" + stały R na funded, na nowych sesjach | jedyna hipoteza ML zgodna z ograniczeniem częstotliwości | miesiące forward testu; małe prawdopodobieństwo zmiany znaku mediany |
| C. Konta instant-funded (bez ewaluacji) | usuwa P(pass) z równania; EV = wartość funded − cena | wartość funded ~480–1 000 $/konto do pierwszej wypłaty vs ceny 300–700 $ — trzeba policzyć na konkretnej ofercie, nie archetypie |
| D. Inna rodzina sygnałów z wieloma zdarzeniami dziennie | podnosi N i częstotliwość naraz | brak dowodów w literaturze (doc 01, 09); wysokie ryzyko data-miningu |
| E. Zamknąć linię „ORB na propach" | oszczędza opłaty i czas | uczciwa opcja, jeśli A nie potwierdzi edge'u |

Najbardziej informatywny następny krok badawczy: **A.** Bez dłuższej historii każda kolejna symulacja to przestawianie
tych samych 1 160 obserwacji.
