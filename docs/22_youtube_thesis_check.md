# 22 — Popularna teza z YouTube o „wypukłości" kont prop sprawdzona na prawdziwych danych

Źródło tezy: publicznie dostępny film na YouTube (streszczenie własnymi słowami poniżej; materiałów autora nie
reprodukujemy, a jego ORB nie jest opublikowany). Obliczenia: [`research/youtube_thesis_check.py`](../research/youtube_thesis_check.py),
wyniki [`results_youtube_thesis_check.md`](../research/results_youtube_thesis_check.md); silnik v3 audytu na NQ 5-min
XI 2021 → IX 2026, koszt 3,30 $ RT na MNQ. Reguły „Firm A-50K-like": drawdown 2 000 $, target 3 000 $, MLL
zamyka się na saldzie startowym, opłata 49 $ / 21 sesji, aktywacja 149 $, wypłaty co 5 dni zyskownych ≥ 150 $,
min 125 $, cap 2 000 $, split 90 %. To przybliżenie oferty, nie regulamin.

## 1. Co twierdzi film (streszczenie)

1. Na płynnych futures prawie nikt nie ma alfy — ale nie trzeba: konto prop to produkt strukturyzowany z wypukłą
   wypłatą (strata = opłaty, zysk = realny).
2. Symulacja **strategii o zerowym EV** na GBM / dyfuzji ze skokami: geometrie od 4:1 RR (20 % WR) do szerokiego
   stopu z 75 % WR. Zdawalność rośnie od 37 % do ~40 % wraz z **malejącą** wariancją na trade (wysoki WR, niskie RR).
3. Jego ORB z „lekko dodatnim EV" zdaje ~50 %; Firm A raportuje 12,4 %.
4. Zdane konto daje średnio ~9 000 $ wypłat; po opłatach ~8 600 $ netto na konto.

Punkt 1 i logika punktu 2 są poprawne. Liczby z punktów 2–4 nie przenoszą się na prawdziwe dane.

## 2. Zdawalność na prawdziwym NQ, bez limitu tygodnia (jedna próba, ułamek poduszki 0,9)

| Wyjście w ewaluacji | 5 sesji | 20 sesji | 60 sesji | 120 sesji |
|---|---|---|---|---|
| **TP 0,5R** (jego „wysoki WR, niskie RR") | 19,6 % | 26,2 % | 26,7 % | 26,6 % |
| TP 1R | 28,0 % | 33,6 % | 34,2 % | 34,4 % |
| **limit dokładnie na targecie konta** | 33,3 % | **37,4 %** | 37,5 % | **38,0 %** |

Od 2025: TP 0,5R 15,5 → 24,6 %, TP 1R 24,7 → 30,2 %, target konta 28,1 → 35,4 %.

Trzy wnioski wprost przeciwne do filmu:
* **Wysoki WR / niskie RR to najgorszy wehikuł ewaluacji na prawdziwych ścieżkach** (26 % vs 38 %). Jego
  „37 → 40 %" to efekt dyskretyzacji na GBM: małe kroki nie przestrzeliwują bariery. Przy trailing MLL,
  kosztach i realnych świecach obcięcie zysków do 0,5R kosztuje więcej, niż daje mniejsza wariancja.
* **Zegar prawie nie ma znaczenia po 20 sesjach**: 5 → 20 sesji daje +4…+7 p.p., 20 → 120 sesji +0,5 p.p.
  Tydzień jest za krótki, ale miesiąc wystarcza; dłużej to tylko opłaty.
* **„50 % zdawalności" jest nieosiągalne** na tych danych: maksimum 38 %.

## 3. Wartość zdanego konta 50K (R = 250 $ = D/8, całkowite MNQ)

| Silnik | Wariant funded | Wartość | P(≥ 1 wypłata) | Uwagi |
|---|---|---|---|---|
| v3, 250 sesji, wiele wypłat | HOLD + trend | **1 542 $** (mediana 1 385 $) | 86 % | 1,7 wypłaty/rok |
| v3, 250 sesji | TP 1R + trend | **1 660 $** (mediana 1 532 $) | 94 % | 3,5 wypłaty/rok |
| v3, 250 sesji | **TP 0,5R + trend** | **0 $** | 0 % | wygrana 125 $ < próg „dnia zyskownego" 150 $ → wypłata nigdy się nie kwalifikuje |
| v4 (wierniejszy Firm A), do 1. wypłaty | HOLD + trend | 294 $ (mediana 237 $) | 90 % | mediana 46 sesji do wypłaty |
| v4, do 1. wypłaty | TP 1R + trend | 194 $ | 94 % | 40 sesji |

Od 2025: v3 HOLD 1 392 $, TP1 1 208 $; v4 pierwsza wypłata 317 $ / 208 $. Dwa silniki zgadzają się co do
rzędu wielkości: **konto 50K jest warte ~1,2–1,7 tys. $ rocznie**, nie 9 tys. $.

## 4. EV cyklu przy grze „aż do zdania" (poprawny wzór: V − aktywacja − opłata / P(pass))

| Ewaluacja (20 sesji, 0,9 poduszki) | P(pass) | prób do zdania | opłaty do zdania | Funded | V | **EV na zdane konto** |
|---|---|---|---|---|---|---|
| target konta | 37,4 % | 2,7 | 131 $ | TP 1R + trend | 1 660 $ | **+1 380 $** |
| target konta | 37,4 % | 2,7 | 131 $ | HOLD + trend | 1 542 $ | +1 262 $ |
| TP 1R | 33,6 % | 3,0 | 146 $ | TP 1R + trend | 1 660 $ | +1 365 $ |
| TP 0,5R | 26,2 % | 3,8 | 187 $ | TP 1R + trend | 1 660 $ | +1 324 $ |
| od 2025: target konta | 30,5 % | 3,3 | 161 $ | HOLD + trend | 1 392 $ | **+1 082 $** |
| od 2025: TP 0,5R | 21,0 % | 4,8 | 233 $ | TP 1R + trend | 1 208 $ | +826 $ |

Czas: 2,7–4,8 prób × 20 sesji = **2,5–4,5 miesiąca do zdania**, potem rok na funded. Pięć kopii: średnio
~+5–7 tys. $ rocznie (pełna historia), ~+4–5 tys. $ (od 2025), z pełną korelacją między kontami (model kopiowanych kont).

**Dlaczego to wychodzi na plus, skoro doc 21 wychodził na minus?** Bo reguły: tania miesięczna opłata (49 $
zamiast 250 $ na 150K), T/D 1,5 zamiast 2,0, MLL zamykający się na saldzie startowym, brak consistency rule
i bufora na funded w wersji Standard, cap 2 000 $. Przy 150K z audytowym zestawem reguł ten sam sygnał był
ujemny. **Wybór planu jest tu ważniejszy niż wybór wyjścia.**

## 5. Film vs nasze dane

| | film | nasze dane (NQ 2021–26) |
|---|---|---|
| zdawalność strategii o zerowym EV, wysoki WR | ~40 % | 26 % (TP 0,5R), 37–38 % przy limicie na targecie |
| zdawalność jego ORB | ~50 % | 34–38 % |
| wypłaty na zdane konto | ~9 000 $ | 1,2–1,7 tys. $ / rok |
| netto na konto | ~8 600 $ | **+0,8–1,4 tys. $** |
| najlepsza geometria ewaluacji | najniższe RR | limit na targecie konta, potem TP 1R; TP 0,5R najgorsze |

Mechanizm jest prawdziwy, skala 6–7× zawyżona, a rekomendacja geometrii odwrotna.

## 6. Konfiguracja najlepsza w tej symulacji (kandydat do forward testu)

```
plan       50K, opłata miesięczna, T/D ≤ 1,5, MLL zamykający się na starcie, bez consistency na funded (do weryfikacji w regulaminie)
ewaluacja  ORB30, pierwsze wybicie dowolnej strony, SL przeciwna strona, ryzyko 0,9 × poduszki,
           limit dokładnie na poziomie targetu konta (nie TP 0,5R), flat 15:00 ET, zegar ~20 sesji, potem reset
funded     ORB30 + trend 20-d, TP 1R (albo bez TP), flat 15:55 ET, R = 250 $ stałe, całkowite MNQ, pomijaj dni z ORB > 125 pkt
```
Oczekiwanie: ~+1,1–1,4 tys. $ na zdane konto rocznie, 2,5–4,5 miesiąca do zdania. To jest **cienki, ale
dodatni** wynik — pod warunkiem, że edge +0,1R na NQ nie zniknął (2025–26: mniej, ale wciąż > 0 w tych symulacjach).

## 7. Zastrzeżenia
* Reguły 50K to archetyp z dokumentacji Firm A; to parametry hipotetyczne, nie aktualny regulamin
  (consistency 55 % w ewaluacji jest uwzględniona przez limit dziennego zysku; wersja Standard funded account bez
  consistency — do potwierdzenia).
* P(konto żyje) = 100 % w v3 oznacza uśpienie przy małej poduszce (q → 0), nie brak ryzyka.
* Edge od 2025 jest słabszy; wszystkie liczby „od 2025" są retrospektywne.
* Wysokie WR nie jest celem samym w sobie: przy R = 250 $ TP 0,5R nawet nie kwalifikuje dnia jako zyskownego.
