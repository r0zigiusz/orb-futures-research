# 16 — Wielkość konta a wypłaty (z całkowitymi kontraktami)

> **Korekta po audycie:** całkowite mikro nie rozwiązują błędów zależności NQ/ES, kosztów i kontroli bariery. Podane wypłaty wymagają ponownego policzenia: [audyt 18](18_independent_audit.md). Poniżej zachowano historyczną analizę.

> **Nowe obliczenia:** [ORB v3 — poprawki i pełny raport](19_validated_analysis.md). Ten dokument zachowuje dawne wyniki; nie używać ich do prognoz wypłat.

Kod: [`research/account_sizing.py`](../research/account_sizing.py), wyniki: [`results_account_sizing.md`](../research/results_account_sizing.md).

## 0. Korekta poprzedniego wyniku

Symulacja w doc 15 skalowała wynik trade'u przez `R_usd` w sposób **ciągły**, jakby dało się kupić
0.8 kontraktu. Realnie:

| | ryzyko na 1 mikro-kontrakt (= szerokość ORB × wartość punktu) |
|---|---|
| **MNQ** ($2/pkt) | mediana **$220**, średnia **$249**, p10 $122, p90 $412 |
| **MES** ($5/pkt) | mediana **$96**, średnia **$109**, p10 $49, p90 $188 |

Przy koncie 50K i R = D/10 = **$200 nie mieści się nawet jeden MNQ w większości dni.** Dlatego wynik
$3 219 z doc 15 był zawyżony. Wszystkie liczby poniżej mają całkowite kontrakty i pomijają trade,
gdy nie mieści się ani jeden (polityka „skip").

## 1. Odpowiedź na pytanie: liczyłem dla konta 50K

Poprzednie liczby dotyczyły konta **50K** (drawdown $2 000, trailing EOD z lockiem +$100).
Po korekcie, ta sama strategia (ORB30 + filtr trendu, bez TP, flat 15:55, NQ + ES):

| Konto | Drawdown | R = D/10 | EV 12 mies. | Mediana | P(≥1 wypłata) | P(konto żyje) | pominięte sygnały/rok |
|---|---|---|---|---|---|---|---|
| 25K | $1 500 | $150 | $930 | $493 | 55 % | 68 % | 105 z 210 |
| **50K** | **$2 000** | **$200** | **$1 846** | **$813** | 66 % | 65 % | 67 z 203 |
| 75K | $2 500 | $250 | $3 043 | $2 281 | 72 % | 65 % | 42 |
| 100K | $3 000 | $300 | $3 782 | $2 847 | 71 % | 62 % | 26 |
| 150K | $4 500 | $450 | $6 917 | $5 635 | 73 % | 60 % | 6 |
| 250K | $6 500 | $650 | $10 168 | $7 978 | 72 % | 55 % | 1 |

## 2. Skalowanie jest nieliniowe — i to jest najważniejszy wniosek

Wypłaty na dolara drawdownu:

| Konto | EV / D |
|---|---|
| 25K | 0.62 |
| 50K | 0.92 |
| 75K | 1.22 |
| 100K | 1.26 |
| 150K | **1.54** |
| 250K | **1.56** |

Małe konto jest **nieefektywne**, bo granulacja kontraktów zjada połowę sygnałów. Efektywność rośnie do
około 150K i tam się wypłaszcza. Innymi słowy: **dwa konta 50K są gorsze niż jedno 100K**
($3 692 vs $3 782 przy tym samym łącznym drawdownie, a do tego dwie opłaty za ewaluację).

## 3. Na koncie 50K NQ samo nie działa — ES jest koniem roboczym

| Portfel (50K, R = $200) | EV 12 mies. | Mediana | P(≥1 wypłata) | trade'ów/rok |
|---|---|---|---|---|
| NQ + ES | **$1 846** | $813 | 66 % | 136 |
| tylko ES | $980 | $473 | 52 % | 97 |
| tylko NQ | **$271** | $0 | 30 % | 50 |

Na NQ przy R = $200 pomijasz 71 ze 121 sygnałów rocznie. Na ES ryzyko jednego MES to $96, więc prawie
każdy sygnał jest wykonalny. To odwraca wniosek z doc 13 („ES odpada"): **ES odpada jako samodzielny
edge, ale na małym koncie jest niezbędny, bo tylko on ma odpowiednią granulację.**

## 4. Prawidłowa wielkość R dla konta 50K to D/8, nie D/10

| R | R / D | EV 12 mies. | Mediana | P(≥1 wypłata) | P(konto żyje) | pominięte |
|---|---|---|---|---|---|---|
| $150 | D/13 | $749 | $463 | 52 % | 84 % | 117 |
| $200 | D/10 | $1 846 | $813 | 66 % | 65 % | 67 |
| **$250** | **D/8** | **$3 053** | **$2 087** | 65 % | 50 % | 36 |
| $300 | D/6.7 | $3 463 | $1 247 | 59 % | 35 % | 19 |
| $400 | D/5 | $3 924 | $0 | 49 % | 17 % | 5 |

$250 to punkt, w którym mediana jest najwyższa i w którym 1 MNQ (mediana $220) mieści się w ryzyku.
Powyżej $300 mediana leci do zera — kupujesz ogon za pewność.

**Alternatywa dla $250:** polityka „zawsze 1 mikro" zamiast pomijania. Na 50K daje $2 648 zamiast
$1 846, ale przeżywalność spada z 65 % na 38 %, bo w dni szerokiego ORB ryzykujesz $412 zamiast $200.
Prościej i bezpieczniej ustawić R = $250 i pomijać dni z ORB szerszym niż 125 pkt na NQ.

## 5. Wnioski końcowe (historyczne, przed audytem)

| | konto 50K | konto 100K | konto 150K |
|---|---|---|---|
| R na trade | $250 (D/8) | $300 (D/10) | $450 (D/10) |
| Instrumenty | **NQ + ES** (ES obowiązkowo) | NQ + ES | NQ + ES |
| EV 12 mies. | ~$3 000 | ~$3 800 | ~$6 900 |
| Mediana | ~$2 100 | ~$2 850 | ~$5 600 |
| P(≥1 wypłata) | 65 % | 71 % | 73 % |
| P(konto żyje rok) | 50 % | 62 % | 60 % |

W tym modelu **jedno większe konto jest efektywniejsze niż kilka małych** — granulacja mikro-kontraktów
sprawia, że konto 50K wyciąga 0.92 $ na dolara drawdownu, a 150K już 1.54 $.

## 6. Zastrzeżenia
Wszystkie liczby zakładają, że edge z doc 13–15 jest prawdziwy (E = +0.152R na NQ, +0.122R na ES,
dane 2022–2026). Przy zerowym edge'u wypłaty spadają do poziomu opisanego w doc 14 §4. Granulacja
pogarsza się w reżimie wysokiej zmienności, bo ORB się rozszerza — w takich okresach więcej dni
zostanie pominiętych albo trzeba podnieść R.
