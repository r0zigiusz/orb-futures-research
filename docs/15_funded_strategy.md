# 15 — Najlepsza strategia na koncie funded

> **Korekta po audycie:** wybór „najlepszej” strategii i prognozy wypłat nie zostały potwierdzone. Model portfela pomija zależność NQ/ES i upraszcza bariery konta. Kontrolne wyniki i ograniczenia: [audyt 18](18_independent_audit.md). Poniżej zachowano historyczną analizę.

> **Nowe obliczenia:** [ORB v3 — poprawki i pełny raport](19_validated_analysis.md). Ten dokument zachowuje dawne wyniki; nie używać ich do prognoz wypłat.

Kod: [`research/funded_opt.py`](../research/funded_opt.py), wyniki: [`results_funded_opt.md`](../research/results_funded_opt.md).
Dane: NQ1! i ES1! 5-min, XI 2021 → IX 2026, netto kosztów. Symulacja: 6 000 ścieżek × 250 dni handlowych,
trailing drawdown z lockiem, wypłaty wg reguł firmy, konto może zostać wysadzone bez restartu.

## 1. Odpowiedź

```
ORB 30 min (09:30–10:00 ET)
wejście    stop order na krawędzi zakresu, pierwsze wybicie
SL         przeciwna strona zakresu               (R = szerokość ORB)
FILTR      tylko wybicia zgodne z trendem 20-dniowym (close_{t-1} vs MA20)
TP         BRAK
wyjście    flat 15:55 ET
instrument NQ + ES równolegle
R          D/10 na instrument  (konto 50K, D = 2 000 $ → 200 $ na trade)
```

> **KOREKTA (doc 16):** liczby w tym dokumencie pochodzą z symulacji z **ciągłą** wielkością pozycji.
> Na NQ jeden MNQ to średnio $249 ryzyka, więc na koncie 50K przy R = $200 często nie mieści się ani
> jeden kontrakt. Po uwzględnieniu całkowitych kontraktów prawidłowe liczby są w
> [doc 16](16_account_sizing.md): konto 50K przy R = D/8 = $250 daje **$3 053** (mediana $2 087),
> a nie $3 219 przy R = D/10. Wnioski jakościowe (bez TP, filtr trendu, NQ+ES) się nie zmieniają.

| | wynik (firma z trailingiem EOD, consistency 40 %) |
|---|---|
| Oczekiwane wypłaty 12 mies. | **$3 219** (po korekcie na kontrakty: $3 053 przy R = D/8) |
| Mediana | **$2 291** ($2 087) |
| P(przynajmniej jedna wypłata) | 66 % (65 %) |
| P(konto żyje po roku) | 45 % (50 %) |
| Wielkość konta | **50K** (drawdown $2 000) |

## 2. Dlaczego to, a nie Twój wariant z ewaluacji

Na funded cel się odwraca: nie liczy się prawdopodobieństwo dobicia do targetu, tylko suma wypłaconych
pieniędzy zanim konto padnie. TP obcina prawy ogon, a to właśnie prawy ogon płaci.

| Wariant (NQ, R = D/6) | E (R) | WR | wypłaty 12 m | mediana | P(≥1 wypłata) |
|---|---|---|---|---|---|
| TP 0.5R, flat 15:00 (specyfikacja z ewaluacji) | +0.032 | 66 % | $1 388 | $0 | 49 % |
| TP 1R, flat 15:55 | +0.064 | 54 % | $2 270 | $535 | 53 % |
| TP 1.5R | +0.070 | 49 % | $2 262 | $454 | 50 % |
| bez TP | +0.093 | 47 % | $2 678 | $0 | 46 % |
| TP 1R + filtr trendu | +0.115 | 57 % | $2 554 | $2 167 | 68 % |
| **bez TP + filtr trendu** | **+0.152** | 50 % | **$2 861** | $1 030 | 60 % |
| bez TP + trend + trailing 1R | +0.143 | 57 % | $2 794 | $1 655 | 66 % |

Specyfikacja z ewaluacji daje na funded **połowę** tego co wariant bez TP z filtrem. Odwrotnie niż
w ewaluacji, gdzie wygrywała (doc 14). To jest cały sens rozdzielenia obu faz.

## 3. Filtr trendu — jedyny filtr, który przeszedł kontrolę

| próba | bez filtra | z filtrem | przeciw trendowi |
|---|---|---|---|
| NQ 2022–26 | +0.093R (t 2.59) | **+0.152R (t 2.96)** | +0.029R |
| ES 2022–26 | +0.066R (t 1.58) | **+0.122R (t 2.03)** | −0.012R |
| NAS proxy 2005–20 | −0.031R | −0.047R | −0.015R |
| SPX proxy 2005–20 | −0.098R | −0.083R | −0.112R |

Na obu prawdziwych instrumentach filtr podnosi edge o 60–85 % i robi to niezależnie od siebie — to dwa
częściowo niezależne potwierdzenia. Na proxy 2005–2020 strategia bazowa i tak nie zarabia, więc filtr
nie ma czego ratować.

**Uboczny efekt:** filtr włącza ES. Bez filtra ES miał t = 1.58 i odpadał (doc 13); z filtrem +0.122R,
t = 2.03. Dlatego portfel NQ + ES bije NQ solo: $3 219 vs $1 637 przy tej samej wielkości ryzyka.

## 4. Wielkość ryzyka — tu jest prawdziwy wybór

NQ + ES, bez TP + trend, firma z trailingiem EOD:

| R na instrument | wypłaty 12 m | mediana | P(≥1 wypłata) | P(konto żyje) |
|---|---|---|---|---|
| D/12 = $167 | $2 759 | $2 176 | **71 %** | **59 %** |
| **D/10 = $200** | **$3 219** | **$2 291** | 66 % | 45 % |
| D/8 = $250 | $3 654 | $1 220 | 59 % | 32 % |

Powyżej D/8 oczekiwana wartość dalej rośnie (na NQ solo aż do $3 586 przy D/3), ale **mediana spada do
zera, a przeżywalność do 10 %** — to jest kupowanie ogona za pewność. D/10 to punkt, w którym mediana
jest najwyższa. D/12, jeśli wolisz częściej dostawać przelew niż raz dostać duży.

Uwaga praktyczna: R = 200 $ przy średniej szerokości ORB 127 pkt na NQ to **1 MNQ** (127 × $2 = $254 —
czyli w praktyce 1 kontrakt mikro, czasem 0 gdy zakres jest szeroki). Na ES przy ORB ~22 pkt to 2 MES.
Mikro są tu konieczne, na pełnych kontraktach ta wielkość ryzyka jest nieosiągalna.

## 5. Wybór firmy zmienia profil wypłat bardziej niż strategia

NQ + ES, bez TP + trend, R = D/10:

| Archetyp | wypłaty 12 m | mediana | P(≥1 wypłata) | wypłat/rok | P(konto żyje) |
|---|---|---|---|---|---|
| **A Firm A-like** (50 % salda co 5 dni, min $125, bez bufora) | $2 386 | $1 986 | **92 %** | **6.9** | 0 % |
| B Firm C/Firm D-like (wszystko ponad bufor co 5 dni, cons 40 %) | **$3 219** | **$2 291** | 66 % | 1.8 | 45 % |
| C Firm B-like (trailing intraday, co 8 dni, cons 30 %) | $3 600 | $1 744 | 61 % | 1.2 | 49 % |

Dwa różne modele biznesowe:
* **Firm A-like = dojenie na bieżąco.** 92 % kont dostaje przelew, średnio 7 razy w roku, ale po roku
  żadne konto nie żyje — bo wypłacasz połowę salda co 5 dni, więc konto ciągle chodzi blisko bariery.
  To profil częstych, małych wypłat.
* **Firm C/Firm B-like = odkładanie na bufor.** Rzadziej, ale większe kwoty i konto częściej przeżywa rok.

Przy naszym edge'u różnica w sumie wypłat jest niewielka ($2.4–3.6 tys.), więc **wybór między nimi
to kwestia preferencji (7 małych przelewów czy 2 duże)**, a nie oczekiwanej wartości.

## 6. Czego nie robić na funded (potwierdzone w tabeli §2)

* **TP 0.5R** — obcina edge o połowę. Zostaje tylko na ewaluacji.
* **Breakeven** — doc 14 §2: WR spada z 66 % na 41 %, E o dwie trzecie.
* **Trailing ciaśniejszy niż 1R** — trailing 1R jest neutralny ($2 794 vs $2 861, ale mediana wyższa:
  $1 655 vs $1 030), więc dla stabilniejszego przebiegu trailing 1R jest sensownym kompromisem.
* **Wyjście o 15:00 zamiast 15:55** na funded — kosztuje, bo dryf rośnie do końca sesji (doc 10 §3).
* **Duże R „żeby szybciej"** — patrz §4, mediana idzie do zera.

## 7. Ryzyka
1. Edge istnieje tylko na danych 2022–2026. Na 15 latach proxy strategia traci (§3). To jest główne ryzyko
   całego projektu, nie da się go usunąć bez dłuższej historii prawdziwych futures.
2. Filtr trendu i wybór D/10 zostały wybrane na tych samych danych, na których mierzę wynik. Realne liczby
   będą niższe.
3. 2026 rok jest na NQ ujemny dla wariantu z TP (doc 14) — reżim niskiej zmienności obniża wszystko.
4. P(konto żyje) 45 % oznacza, że **więcej niż co drugie konto zostanie wysadzone w ciągu roku.** To jest
   wliczone w EV (dlatego mediana jest niższa od średniej), ale psychologicznie trzeba to wiedzieć zawczasu.
