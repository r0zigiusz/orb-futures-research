# 11 — Silnik dwufazowy: „bold play" w ewaluacji (pass w ≤ 5 dni), spokojnie na funded

Kod: [`research/eval_dp.py`](../research/eval_dp.py) (DP + wartość konta funded),
[`research/eval_dp_policy.py`](../research/eval_dp_policy.py) (hybryda + tabela polityki).
Wyniki: [`results_eval_dp.md`](../research/results_eval_dp.md), [`results_eval_dp_hybrid.md`](../research/results_eval_dp_hybrid.md).
Pine: [`pine/orb_evalmode.pine`](../pine/orb_evalmode.pine).

## 1. Zmiana celu

Wcześniej maksymalizowaliśmy P(pass) bez ograniczenia czasu (doc 02/07: „timid play"). Nowy warunek:
**ewaluacja ma się rozstrzygnąć w ≤ 5 dni handlowych, 1 trade/dzień**, bo czas na sim to koszt.
To jest problem Browne'a (1999) z terminem i Dubinsa–Savage'a: przy krótkim horyzoncie optymalne jest
**bold play** — stawiać maksimum, które nie wysadza konta, i brać zysk dokładnie na poziomie
zaliczenia. Policzyłem to programowaniem dynamicznym na **empirycznych ścieżkach** (MFE zanim stop,
wynik końcowy przy BE@1R + hold) z 15 lat danych, dla trzech geometrii kont 50K.

Model: stan = (equity, high-water mark) na siatce 0.02·D; akcja = rozmiar jako ułamek poduszki
c = equity − (HWM − D) ∈ {0.25, 0.5, 0.75, 1.0} × tryb wyjścia {hold, „pass-target" = limit dokładnie
na poziomie T, jeśli MFE go sięga}; przegrana = stop przy pełnej poduszce; pass = equity ≥ T na koniec dnia;
trailing EOD lub intraday (HWM rośnie z niezrealizowanym MFE — pułapka Firm B).

## 2. Wyniki (NQ, 1 trade/dzień)

| Strategia | sygnał/dzień | E (R) | P(MFE ≥ 2R) | **P(pass ≤ 5 d), DP** | all-in + hold | k = 20 d | V_funded 12 m (G1 spokojnie, R = D/6) | EV/próbę (k = 5) |
|---|---|---|---|---|---|---|---|---|
| G1 k = 0.3, OR30 | 25 % | +0.20 | 17 % | 25–31 % | 13–18 % | 43–49 % | 1.8–2.3 tys. $ (62 % kont z wypłatą) | +330…+580 $ |
| G1 k = 0.5, OR30 | 11 % | +0.19 | 16 % | 12–17 % | 7–10 % | 34–42 % | 0.5–0.6 tys. $ | ≈ 0 |
| ORB30 bezwarunkowy | 66 % | +0.04 | 14 % | 35–41 % | 20–26 % | 38–43 % | 1.1–1.4 tys. $ | +260…+440 $ |
| ORB15 bezwarunkowy | 74 % | +0.03 | 21 % | 39–44 % | 22–28 % | 40–45 % | 1.1–1.3 tys. $ | +290…+470 $ |
| **Hybryda: G1 gdy jest sygnał, inaczej ORB15** | 74 % | −0.01 | 18 % | **41–46 %** | — | 42–47 % | 1.8–2.3 tys. $ | **+630…+940 $** |

Trzy geometrie: EOD-trail T/D = 1.5 (3000/2000) → 41 %; intraday-trail T/D = 1.2 (3000/2500, Firm B-like)
→ 42 %; EOD-trail T/D = 1.2 → 46 %. ES daje 16–20 % (G1) / 37–43 % (ORB30) — NQ jest lepszy do szybkiego
passu, bo ma większy ogon w R.

**Kluczowe obserwacje**
1. Do szybkiego passu liczy się **częstotliwość sygnału i prawy ogon**, nie E. Bezwarunkowy ORB15 ma
   E ≈ 0, a P(pass w 5 dni) ~40 %, bo strzela codziennie i w 21 % dni daje MFE ≥ 2R.
2. Sizing DP **podwaja** P(pass) względem „all-in i trzymaj" (26 → 44 %). Różnicę robi tryb
   „pass-target": zlecenie limit dokładnie na poziomie, który zalicza konto, zamiast liczyć na close.
3. Po 5 dniach krzywa się wypłaszcza (k = 10: +1 p.p.) — bo bold play kończy konto szybko w obie strony.
   Czyli warunek „pass lub fail w tydzień" jest spełniony naturalnie.
4. EV na próbę jest dodatnie **dopiero dzięki wartości konta funded** handlowanego spokojnie
   (G1, R = D/6, wypłaty co 5 dni ponad bufor). Sam pass nic nie jest wart; G1 na funded jest źródłem EV.
   Dlatego na funded nie wracamy do ORB15.

## 3. Polityka (EOD-trail, T/D = 1.5, 5 dni) — co robić w każdym stanie

| dzień | e = −0.5D | e = 0 | +0.25D | +0.5D | +0.75D | +1.0D | +1.25D |
|---|---|---|---|---|---|---|---|
| 1–4 | 1.0c, pass-target | 1.0c, pass-target | 1.0c, pass-target | 1.0c, pass-target | 1.0c, pass-target | 1.0c, pass-target | 1.0c, pass-target |
| 5 (ostatni) | jw. (3 %) | jw. (19 %) | jw. (23 %) | jw. (31 %) | jw. (38 %) | jw. (48 %) | jw. (59 %) |

(w nawiasach P(pass) od tego stanu). Polityka jest praktycznie stała: **cała poduszka, limit na
poziomie zaliczenia, inaczej hold + BE@1R**. Pojedyncze komórki z 0.25c w dniu 1 to szum siatki.

## 4. Jak to wygląda w kontraktach (NQ, 50K, D = 2 000–2 500 $)

* Ryzyko na trade = poduszka (na starcie 2 000–2 500 $). R = szerokość OR: OR15 ≈ 15 pkt NQ = 300 $/NQ,
  OR30 ≈ 24 pkt = 480 $/NQ → **4–8 NQ = 40–80 MNQ**. Limity firm (50K): Firm A 5 minis/50 micros,
  Firm B 10 minis/100 micros, Firm E 4 minis/40 micros → **limit kontraktów często wiąże** i obniża
  efektywny ułamek poduszki do ~0.5–0.8c (P(pass) spada do ~30–38 %). Wybór firmy z wysokim capem.
* **Slippage stopu przy pełnej poduszce = fail.** W praktyce 0.9c, nie 1.0c; stop-order na OR z 5 NQ w
  dniu z gapem może ślizgnąć się o 2–4 ticki = 40–80 $/NQ.
* **Reguły firm, które wykluczają ten tryb:** consistency rule w ewaluacji (Firm D Flex 40 %,
  Firm K 30–45 %, Firm H 30 %), minimalna liczba dni (Firm B 5–7 — pass P&L-owo dnia 1, potem
  mikro-trade'y do wymaganej liczby dni), zakaz „gambling"/„max risk per trade" w regulaminie (Firm B
  ma reguły o proporcji SL:TP i wielkości pozycji vs saldo — sprawdzić w regulaminie).
* Firmy do rozważenia: **Firm A Combine** (brak consistency w Combine, min 2 dni, 50 micros),
  **Firm B** (brak DLL, 100 micros, ale intraday-trail i 4.0-reguły), **Firm G Rapid**, **Firm F opt. 1**
  (brak DLL). Wszystko do potwierdzenia na stronie firmy (doc 03).

## 5. Ekonomia rocznie (przykład, EOD-trail T/D = 1.5, hybryda)

P(pass) 41 % → średnio 2.4 próby na pass, ~1.5 tygodnia. Koszt do passu ≈ 2.4 × 120–150 $ ≈ 300–360 $.
Wartość konta funded ≈ 1.8 tys. $ (G1 spokojnie, R = D/6, 12 mies., 62 % kont dochodzi do wypłaty).
Netto ≈ +1.4 tys. $ na zdane konto; z limitem kont w firmie (np. 20 PA w Firm B, 5 w Firm E) skaluje
się liniowo, ale sygnały są w 100 % skorelowane między kontami — wariancja też rośnie liniowo.

## 6. Zastrzeżenia
1. **In-sample, proxy CFD, polityka wybrana na tej samej próbie** → P(pass) jest zawyżone; realny
   zakres raczej 30–40 %. Hold-out 2021–2026 na danych CME jest obowiązkowy.
2. Fill'e stop-orderów przy 4–8 NQ i limit „pass-target" (wymaga dotknięcia poziomu; przyjąłem fill
   przy MFE ≥ poziom, w praktyce trzeba dodać 1 tick).
3. V_funded liczona dla samego G1 (25 % dni) — konserwatywnie; dodanie G2 na NQ podnosi ją.
