# 08 — EV konta prop: ile naprawdę warta jest wypukłość

Model pełnego cyklu życia konta: [`research/mc_account_ev.py`](../research/mc_account_ev.py),
pełne tabele: [`research/results_account_ev.md`](../research/results_account_ev.md)
(10 000 ścieżek na komórkę, horyzont 250 dni handlowych ≈ 12 miesięcy).

## 1. Model

Przepływy: opłata za ewaluację (miesięczna co 21 dni lub jednorazowa na próbę) → po
oblaniu reset i nowa próba → po zdaniu aktywacja → konto funded z własnym trailing DD
(zamykanym po osiągnięciu D + bufor) → wypłaty wg reguł firmy × split → po wysadzeniu
konta funded nowa ewaluacja. Trade'y: +b·R z prawd. p, −R inaczej, minus koszt 0.12R,
3 trade'y/dzień; R może być inne w ewaluacji i na funded (micro pozwalają na dowolne R).

Trzy archetypy (parametry to **przybliżenia** publicznych reguł z doc 03, nie fakty):

| | A „miesięczna, EOD-trail" (Firm A-like) | B „jednorazowa, intraday-trail, limit 30 dni" (Firm B-4.0-like, niezweryfikowane) | C „jednorazowa, EOD-trail, bez limitu" (Firm C/Firm D-like) |
|---|---|---|---|
| Ewaluacja | 49 $/mies., reset 49 $, T 3 000, D 2 000 EOD, DLL 1 000 soft | 150 $ jednorazowo, reset 80 $, T 3 000, D 2 500 intraday, lock +2 600, 30 dni | 120 $, reset 80 $, T 3 000, D 2 000 EOD, lock +2 100 |
| Aktywacja | 149 $ | 99 $ | 0 |
| Funded | D 2 000 EOD, lock na saldzie startowym, DLL 1 000 | D 2 500 intraday, lock +2 600 | D 2 000 EOD, lock +2 100 |
| Wypłaty | co 5 dni, 50 % zysku, min 125 $, cap 5 000 $, split 90 % | co 8 dni, wszystko ponad D+100, min 500 $, consistency 30 %, split 90 % | co 5 dni, wszystko ponad D+100, min 500 $, consistency 40 %, split 90 % |

## 2. Wyniki — EV 12 mies. na jedno konto ($), R eval/funded = 150/150

| E/trade | WR | A: EV / P(net>0) / p5 | B: EV / P(net>0) / p5 | C: EV / P(net>0) / p5 |
|---|---|---|---|---|
| −0.05R | 55 % | −721 / 5 % / −980 | −820 / 0 % / −870 | −484 / 2 % / −760 |
| 0 | 55 % | −2 / 33 % / −933 | −723 / 3 % / −870 | −50 / 19 % / −600 |
| 0 | 70 % | −325 / 19 % / −786 | −788 / 0 % / −790 | −182 / 6 % / −440 |
| +0.05R | 55 % | **+1 719** / 75 % / −833 | −57 / 19 % / −870 | **+1 594** / 60 % / −440 |
| +0.05R | 70 % | **+1 832** / 76 % / −688 | −674 / 4 % / −790 | **+1 278** / 58 % / −280 |
| +0.10R | 55 % | **+4 336** / 95 % / +105 | +2 617 / 58 % / −809 | (tabela pełna) |
| +0.10R | 70 % | **+5 433** / 99 % / +1 108 | +835 / 32 % / −790 | (tabela pełna) |

Wpływ rozmiaru (E = +0.10R, WR 70 %):

| R eval/funded | A: EV / próby/rok | B: EV / próby/rok | C: EV / próby/rok |
|---|---|---|---|
| 100/100 | +3 378 / 1.1 | −774 / 9.0 | +2 083 / 1.0 |
| 150/250 | +5 417 / 3.0 | +2 015 / 7.1 | +8 517 / 1.8 |
| 250/250 | +7 971 / 4.7 | +9 239 / 3.1 | +10 755 / 2.3 |

Przy E = +0.05R, WR 55 %: R 100 → +846 (A) / +422 (C); R 250 → +3 374 (A) / +3 974 (C); B: −749 → +3 100.

## 3. Sześć wniosków

1. **Wypukłość ogranicza stratę, nie tworzy EV.** Przy zerowym edge'u EV ≈ −opłaty, a 5. percentyl
   rocznego wyniku to −440…−980 $ na konto. To jest **cena opcji**: ~0.8–1 tys. $ rocznie za konto.
2. **Próg opłacalności to ok. +0.05R netto na trade** (na ES przy R = 20 ticków: **1 tick netto**)
   w firmach bez limitu czasu: EV +1.3–1.8 tys. $/rok, P(net > 0) 58–76 %. Przy +0.10R
   (2 ticki): +4–5 tys. $, P(net > 0) 95–99 %. To jest o połowę niższa poprzeczka niż w doc 02
   („2 ticki"), bo tam liczyliśmy P(pass), a tu liczy się cały cykl z wypłatami.
3. **Prawdziwa wypukłość: przy dodatnim edge'u większe R zwiększa EV prawie liniowo, a strata
   zostaje ograniczona opłatami.** E = +0.10R: R 100 → +2–3 tys., R 250 → +8–11 tys. $/rok, mimo
   2–5 prób rocznie. Cena: więcej resetów (czas, opłaty) i większa wariancja. Rozsądny
   kompromis: **R mniejsze w ewaluacji (P(pass)), większe na funded po zamknięciu trailingu**
   (150/250: +5.4 / +8.5 tys.). Ograniczenia: consistency rule (30–50 %) i regulaminowe „no
   gambling" — dlatego nie idziemy powyżej ~R = D/8 nawet na funded.
4. **Firma z limitem 30 dni i intraday-trailingiem (B) karze strategie o niskiej wariancji.**
   WR 70 %, b ≈ 0.6 przy R 100–150: EV ujemne nawet przy +0.10R (timeouty, 7–9 prób/rok). B
   opłaca się tylko przy R ≥ 250 lub E ≥ 0.15R. **Dla badanego profilu sygnału lepsze są archetypy A i C.**
5. **Przy tym samym E wyższy WR pomaga w A i C** (+5 433 vs +4 336 przy +0.10R), ale szkodzi w B.
   Potwierdza doc 02 i doc 07: niska wariancja wygrywa tam, gdzie nie ma zegara.
6. **Wiele kont (copy trading) mnoży EV i opłaty liniowo, wariancję prawie liniowo** (ścieżki
   są skorelowane w ~100 %). Sensowne dopiero po potwierdzeniu edge'u na jednym koncie przez
   ≥ 2 cykle wypłat.

## 4. Decyzja: kiedy „grać w tę grę"

Niech q = nasze przekonanie (po backteście i forward teście), że edge ≥ +0.05R netto jest
realny. EV konta ≈ q·(+1.5 tys.) + (1 − q)·(−0.9 tys.) > 0 dla **q > ~38 %**. Czyli nie
potrzebujemy pewności — potrzebujemy strategii, która przechodzi protokół z doc 04
(t ≥ 3, walk-forward, hold-out) i forward test 20+ sesji. Wtedy q jest sensownie > 50 % i EV
jest dodatnie mimo ryzyka, że edge (jak u Brusco po 2025) właśnie wygasa.

Odwrotnie: strategia „na czuja" z q ≈ 20 % ma EV ujemne niezależnie od wypukłości.
To jest dokładnie biznes prop firm.

## 5. Co zmienić w modelu, gdy będą dane
* Zastąpić rozkład Bernoulliego **empirycznym rozkładem trade'ów** zwycięskiej strategii
  (bootstrap blokowy po dniach, żeby zachować klastrowanie).
* Wstawić **prawdziwe reguły** wybranej firmy (po potwierdzeniu na jej stronie): min. dni,
  „winning days", capy wypłat, buffer, consistency w ewaluacji.
* Dodać koszt czasu (miesiące) i koszt danych/platformy (~20–40 $/mies.).
