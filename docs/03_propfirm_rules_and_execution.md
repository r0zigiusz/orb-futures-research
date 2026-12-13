# 03 — Reguły prop firm (2026) i ścieżka TradingView → broker

Skrót z [`appendix/A4`](appendix/A4_propfirm_rules_tradingview.md). **Wszystkie liczby to
snapshot z wyszukiwarki z 2026-09-12** — strony firm były zablokowane przez proxy,
więc każdą wartość trzeba traktować jako hipotetyczny parametr, nie aktualny regulamin. Nazwy firm zastąpiono
oznaczeniami Firm A…K. Regulaminy
zmieniały się w 2026 kilka razy (Firm B 4.0 w marcu, limity wypłat Firm A od 28.04,
platform API tylko dla Firm A od lutego, Firm B zawiesił metale III–V 2026).

## 1. Co decyduje o wyborze firmy pod bota

Trzy filtry, w tej kolejności:

1. **Czy pełna automatyzacja jest dozwolona na koncie *funded*, nie tylko w ewaluacji.**
   * Zakaz całkowity: Firm I, Firm H.
   * Zakaz na funded / wymóg ręcznego zarządzania: Firm J, **Firm B (PA)**.
   * „Semi-auto pod nadzorem": Firm G; Firm A dodatkowo zakazuje VPS /
     pracy bez nadzoru → wrogie dla bota działającego, gdy śpisz.
   * Wprost dozwolona: **Firm C, Firm F, Firm D, Firm E** (Firm E może
     żądać dowodu, że bot jest Twój).
2. **Typ drawdownu.** EOD-trailing ≫ intraday-trailing na niezrealizowanym (doc 02:
   ta sama strategia ma o kilka p.p. niższe P(pass) na intraday-trailing, a w
   praktyce gorzej, bo MFE w stratnych trade'ach podnosi HWM). Static jest najlepszy,
   ale rzadki (Firm K).
3. **Consistency rule na wypłatach** (20–50 % najlepszego dnia). Strategia o niskiej
   wariancji rzadko ją łamie, ale mikro-kontrakty i limit trade'ów/dzień to
   ubezpieczenie.

## 2. Tabela skrócona (konto 50K)

| Firma | DD 50K | Typ DD | DLL | Consistency (funded) | Bot na funded | Uwagi |
|---|---|---|---|---|---|---|
| **Firm C** | wg planu | EOD | Pro: tak | 20–50 % | **tak** (API, kopiery), HFT zakazane | $500 min wypłata, brak limitu/wniosek, 90/10 |
| **Firm D** | $3,000 target / EOD, lock +$100 | EOD | ? | Rapid: tak na funded | **tak** | brak activation fee; wypłaty niezweryfikowane |
| **Firm F opt. 2** | $2,000–2,250 | EOD | $1,100 | 40 % | **tak** (EA, kopiery) | 100 % pierwszych $10K; unikać opt. 1 (intraday) |
| **Firm E Select** | $2,000, lock $50,100 | EOD | brak / soft | brak (Lightning 20–30 %) | tak, jeśli własny | może żądać dowodu własności |
| Firm A | $2,000 MLL | EOD | $1,000 (Live: obowiązkowy) | brak | „monitorowany", bez VPS | najlepsza platforma (Firm A platform API) |
| Firm G | $2,000 | EOD/intraday wg planu | Builder $1,000 soft | wg planu | semi, pod nadzorem | |
| Firm B | $2,500 | intraday (lub EOD) | brak | 30 % | **nie** na PA | tylko ewaluacja |
| Firm K | $2,000 | intraday/EOD/static | ? | brak | własne tak, kupione nie | szara strefa dla webhooków |
| Firm I, Firm H, Firm J | — | — | — | — | **nie** | odpada |

**Wniosek dla modelu:** do symulacji w pełni automatycznego systemu pasuje archetyp z
EOD-trailing i jawnym pozwoleniem na automaty (Firm C / Firm D / Firm F-2); archetyp wymagający
obecności tradera przy ekranie nie pasuje do założeń badania.

## 3. Ścieżka egzekucji

Pine `strategy()` **nie składa zleceń u brokera**. Ścieżka:

```
Pine strategy (order fill w realtime)
  → alert "Order fills events" z alert_message = JSON
  → webhook (plan TradingView Essential+; 2FA)
  → bridge (PickMyTrade ~$50/mies., TradersPost $49–299, SignalStack pay-per-signal)
  → Tradovate / Rithmic / platform API (konto prop)
```

Opóźnienie deklarowane przez bridge'e: 30–200 ms. Dla strategii, która składa
1–3 zlecenia dziennie na zamknięciu baru, to bez znaczenia; slippage 1 tick/stronę
w backteście pokrywa to z zapasem.

Krytyczne w JSON: używać `{{strategy.order.action}}` i `{{strategy.order.contracts}}`
(zlecenie), nie `{{strategy.market_position}}` (pozycja) — inaczej częściowe wyjście
staje się nowym wejściem po stronie bridge'a.

## 4. Pułapki Pine Script v6 (checklista, kanoniczne rozwiązania w A4 §Part 2)

1. Fill intrabar w backteście = heurystyka OHLC → **Bar Magnifier** (Premium) i SL/TP
   tak, żeby nie mogły trafić w jednym barze; wariant pesymistyczny (stop pierwszy).
2. Zlecenia wypełniają się na open następnego baru — zostawić (odpowiada latencji webhooka).
3. `calc_on_every_tick=false`, `calc_on_order_fills=false` — inaczej backtest ≠ live.
4. `request.security(..., "D", close[1], lookahead=barmerge.lookahead_on)` — jedyny
   wzorzec bez repaintu dla danych dziennych (VIX, ATR_D, settle poprzedniego dnia).
5. Koszty: `commission_type=strategy.commission.cash_per_contract`, `slippage=1`
   (GC: 2), `margin_long/short`.
6. Sesja przez `time(timeframe.period, "0830-1505", "America/Chicago")`, nie `session.ismarket`.
7. Flat: `strategy.close_all()` + `strategy.cancel_all()` bar wcześniej niż
   deadline firmy; twardy cut-off także w bridge'u.
8. `ES1!` domyślnie **bez** back-adjustu → włączyć B-ADJ do backtestu; live na
   kontrakcie frontowym; `syminfo.current_contract` od 2025.
9. Głębokość historii 1-min: ~20K barów na Premium (≈70 dni RTH) → wieloletnie testy
   przez Deep Backtesting lub w Pythonie na własnych danych.
10. Nigdy `timenow` w logice.

## 5. Koszty (z A3, do wpisania w backtest)

| | ES | MES | GC | MGC |
|---|---|---|---|---|
| Tick | $12.50 | $1.25 | $10 | $1 |
| Opłaty RT (prop, szac.) | ~$3.1–3.8 | ~$1.0–1.2 | ~$3.5 | ~$0.9–1.2 |
| + 1 tick slippage/stronę | $25 | $2.50 | $20 | $2 |
| **RT all-in** | **~$29 ≈ 2.3 ticka** | **~$3.7 ≈ 3 ticki** | **~$24 ≈ 2.4 ticka** | **~$3 ≈ 3 ticki** |

W backteście przyjmujemy **ES: 2.5 ticka RT, GC: 3 ticki RT** (lekko pesymistycznie).
Mikro są droższe *w tickach* — 10×MES kosztuje ~3× więcej niż 1×ES. Mikro służą
tylko do granulacji sizingu, nie do „taniego" handlu.
