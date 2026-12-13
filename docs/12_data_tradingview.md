# 12 — Dane 1-min z TradingView (nieoficjalne API) → hold-out 2021–2026

Źródło: [Mathieu2301/TradingView-API](https://github.com/Mathieu2301/TradingView-API) (Node.js, websocket
TradingView). Z sandboxa researchowego websocket zwraca 403 (proxy), więc pobieranie odbywa się lokalnie
skryptem [`tools/tv_download.js`](../tools/tv_download.js).

## Kroki
```bash
npm i @mathieuc/tradingview
# cookies z zalogowanej przeglądarki (DevTools → Application → Cookies → tradingview.com):
export TV_SESSION=<sessionid>  TV_SIGNATURE=<sessionid_sign>
node tools/tv_download.js --symbol CME_MINI:NQ1! --tf 1 --start 2016-01-01 --out data/raw/NQ1_1m.csv
node tools/tv_download.js --symbol CME_MINI:ES1! --tf 1 --start 2016-01-01 --out data/raw/ES1_1m.csv
node tools/tv_download.js --symbol COMEX:GC1!   --tf 1 --start 2016-01-01 --out data/raw/GC1_1m.csv
# konwersja do parquet i uruchomienie tych samych testów, co na proxy:
python research/data_loader.py data/raw/NQ1_1m.csv NQ1_tv
python research/pretests.py NQ1_tv   > research/results_pretests_NQ1_tv.md
python research/exit_study.py NQ1_tv > research/results_exit_study_NQ1_tv.md
```
Skrypt stronicuje wstecz (`to` + `range`), używa `backadjustment` (= przycisk B-ADJ) i sesji `extended`
(cały Globex), zapisuje `time_utc,open,high,low,close,volume`, deduplikuje i sortuje.

## Stan (2026-09-13): pobrane
`--mode replay` (domyślny) sięga na tym koncie do **ok. 2021-11 dla 5-min** (replay z 2021-07 i wcześniej:
„prepare history timeout"); 1-min działa w replay dla ostatnich miesięcy. Pobrane: `data/raw/NQ1_5m.csv`,
`data/raw/ES1_5m.csv` (po 340 000 świec, XI 2021 → IX 2026). Wyniki hold-outu: doc 13.

## Co trzeba wiedzieć
* **Głębokość historii 1-min zależy od planu** (doc 03: ~20 k barów na wykres w Premium, więcej w Expert/
  Ultimate). Stronicowanie przez `to` może sięgnąć głębiej niż jeden wykres, ale nie ma gwarancji; skrypt
  kończy, gdy serwer przestaje zwracać starsze bary. Jeśli dostaniemy tylko 2025–2026, i tak jest to
  wartościowy segment (era 0DTE), którego nie ma w proxy.
* **NQ1!/ES1! rolują po wolumenie** i bez `backadjustment` mają gapy rolowania — dlatego domyślnie
  `--backadjust 1`. Do porównania z Pine na wykresie włącz B-ADJ.
* To API nieoficjalne: limity zapytań, możliwe zmiany protokołu; `--pause 1500` między stronami.
  Nie używać do egzekucji, tylko do danych.
* Wolumen z TradingView dla ES1! to wolumen kontraktu frontowego — po raz pierwszy mamy prawdziwy wolumen
  do filtra „relative volume" (doc 06).

## Co się dzieje po pobraniu (kolejność z doc 04/09)
1. `pretests.py` na `NQ1_tv`/`ES1_tv`: te same tabele co doc 09 — porównanie 2016–2020 z proxy (kontrola
   jakości proxy) i **2021–2026 jako hold-out** dla G1/ORB15/hybrydy (parametry zamrożone, bez siatki).
2. `exit_study.py`: profil dryfu i reguły wyjścia na prawdziwych sygnałach.
3. `eval_dp.py`: P(pass ≤ 5 dni) i EV na próbę na danych CME.
4. Test zgodności Pine (`orb_evalmode.pine`, `g1_gap_and_go_orb.pine`) vs Python na tym samym okresie.
