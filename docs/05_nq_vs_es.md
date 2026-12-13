# 05 — NQ czy ES? (i gdzie w tym GC)

Skrót z [`appendix/A5`](appendix/A5_nq_vs_es.md). Liczby z abstraktów/snippetów, obliczenia własne.

## 1. Trzy rzeczy, które naprawdę różnią NQ od ES

| | ES | NQ | Komentarz |
|---|---|---|---|
| Dzienny zakres w $ na kontrakt | ~2 000–3 250 | ~4 000–7 000 | NQ = ~2× większy zamach na kontrakt |
| Koszt RT all-in / dzienny zakres | **1.2 %** | **0.30 %** | NQ jest 3–4× tańszy *względem ruchu* |
| Koszt RT w tickach | 2.4 | 3.0 (MNQ: 5.0) | w tickach NQ jest droższy, bo tick = 5 $ |
| Dowody na trendowość intraday | momentum ostatnich 30 min (Gao, Baltussen) | Hurst 0.59 (Mesfin), ORB continuation 67 % vs 64.6 % (practitioner); ale QQQ ma **najsłabsze** OOS R² w Gao et al. | mieszane |
| Wrażliwość na eventy | makro | makro + wyniki mega-capów (NVDA ≈ 8.7 % NDX); gapy ~2× ES | więcej ogonów |
| Prop 50K, DLL 1 000 $ | 1 ES ze stopem 5 pkt = 250 $ | 1 NQ ze stopem 20 pkt = 400 $ = 40 % DLL → **tylko 2–4 MNQ** | |

## 2. Wniosek: „2 ticki netto" nie jest porównywalne między instrumentami

Cel „+2 ticki netto/trade" to na ES 25 $ (0.65 bp notional), na NQ 10 $ (0.17 bp). Dlatego
**metryka do porównania to E/σ w dolarach na jednostkę drawdownu**, nie ticki. Dla tej
samej reguły NQ ma więcej miejsca na pokrycie kosztów (0.30 % vs 1.2 % zakresu), ale:

* na koncie 50K wchodzą tylko MNQ (5 ticków RT), więc przewaga kosztowa topnieje do ~2×,
* jedyne rygorystyczne prace o NQ (Mesfin 2026 ×3, MNQ 5-min 2021–2025) nie znalazły
  **żadnej** rodziny sygnałów OHLCV z t ≥ 2 po tarciu 2 pkt,
* filtr „kierunek NQ o 9:25" w replikacji ORB Brusco jest istotny (t = 2.05), ale 76 % zysku
  pochodzi z 2022 — artefakt reżimu,
* walidacja strategii „Beat the Market" na ES (Brusco, V 2024–VII 2026): +2 bp/trade,
  36 % WR, Sharpe 2025 ≈ 0.

## 3. Decyzja robocza

**ES pozostaje instrumentem pierwszym, NQ drugim kandydatem do tego samego testu, GC
trzecim.** Nie zakładamy, że NQ „trenduje bardziej" — sprawdzamy: identyczna reguła na
ES/NQ/GC (i MES/MNQ/MGC z ich kosztami) 2019–2026, porównanie E/σ na $ drawdownu,
t ≥ 2 i dodatni wynik w każdym roku, kontrola roll-adjust na NQ1!.

Sizing pod 50K: jeden stop ≤ 10 % DLL → 1 MES @ 20 pkt ≈ 100 $, 2 MNQ @ 25 pkt = 100 $.

## 4. Pułapki danych NQ na TradingView
* NQ1! roluje po wolumenie, nie po dacie (inaczej niż NinjaTrader/Sierra).
* Back-adjust domyślnie wyłączony → gapy rolowania po kilkadziesiąt pkt zanieczyszczają
  ATR, gapy i ORB w dni rolowania. Włączyć B-ADJ.
* MNQ1! ma historię od V 2019 — do backtestu używać NQ1! i skalować 1/10.
