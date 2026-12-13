# FUNDED phase — what maximises 12-month payouts (NQ1! 5-min, 2021-11 → 2026-09)

Firm B (EOD trail, lock +$100, payouts every 5 days above buffer, consistency 40 %, 90/10), R = D/6 = $333

| Wariant | sygnał/dzień | E (R) | WR | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | wypłat | p5 / p95 |
|---|---|---|---|---|---|---|---|---|---|
| OR30 TP=0.5R flat15:00 (eval spec) | 98% | +0.0317 | 66% | **1,388** | 0 | 49% | 23% | 2.5 | 0 / 5,445 |
| OR30 TP=1R flat15:00 | 98% | +0.0631 | 55% | **2,297** | 555 | 54% | 14% | 2.8 | 0 / 8,951 |
| OR30 TP=1R flat15:55 | 98% | +0.0642 | 54% | **2,270** | 535 | 53% | 12% | 2.7 | 0 / 9,115 |
| OR30 TP=1.5R flat15:55 | 98% | +0.0704 | 49% | **2,262** | 454 | 50% | 8% | 2.0 | 0 / 9,823 |
| OR30 no TP flat15:55 | 98% | +0.0933 | 47% | **2,678** | 0 | 46% | 14% | 1.1 | 0 / 12,060 |
| OR30 TP=1R + trend flat15:55 | 49% | +0.1151 | 57% | **2,554** | 2,167 | 68% | 49% | 3.1 | 0 / 7,416 |
| OR30 no TP + trend flat15:55 | 49% | +0.1518 | 50% | **2,861** | 1,030 | 60% | 40% | 1.4 | 0 / 9,720 |
| OR30 TP=0.5R + trend flat15:00 | 49% | +0.0608 | 70% | **1,196** | 566 | 58% | 63% | 2.2 | 0 / 3,963 |
| OR30 no TP + trend + trail1R | 49% | +0.1428 | 57% | **2,794** | 1,655 | 66% | 50% | 1.6 | 0 / 8,969 |
| OR60 TP=0.5R flat15:00 | 93% | +0.0412 | 63% | **1,647** | 1,060 | 61% | 48% | 3.1 | 0 / 5,269 |
| OR60 TP=1R + trend flat15:55 | 47% | +0.0774 | 58% | **1,537** | 1,212 | 63% | 60% | 2.0 | 0 / 4,886 |

**Najlepszy: OR30 no TP + trend flat15:55**


## Wielkość ryzyka R (najlepszy wariant, firma B)

| R ($) | R jako % D | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | p5 / p95 |
|---|---|---|---|---|---|---|
| 167 | D/12 | **1,210** | 599 | 67% | 82% | 0 / 4,101 |
| 200 | D/10 | **1,637** | 815 | 69% | 72% | 0 / 5,324 |
| 250 | D/8 | **2,190** | 1,087 | 66% | 58% | 0 / 6,972 |
| 333 | D/6 | **2,861** | 1,030 | 60% | 40% | 0 / 9,720 |
| 400 | D/5 | **3,161** | 775 | 54% | 29% | 0 / 11,764 |
| 500 | D/4 | **3,465** | 0 | 48% | 19% | 0 / 14,516 |
| 667 | D/3 | **3,586** | 0 | 40% | 10% | 0 / 17,724 |

## Archetypy firm (najlepszy wariant, R = D/6)

| Firma | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | wypłat |
|---|---|---|---|---|---|
| A Firm A-like (D=2000, lock at start, DLL 1000, payout 50 % every 5 d, cap 3000) | **2,192** | 1,792 | 89% | 0% | 6.0 |
| B Firm C/Firm D-like (D=2000, lock +100, no DLL, all above buffer every 5 d, cons 40 %) | **2,861** | 1,030 | 60% | 40% | 1.4 |
| C Firm B-like (D=2500 intraday trail, lock +100, every 8 d, cons 30 %) | **3,231** | 1,100 | 54% | 45% | 0.9 |

## NQ sam vs NQ + ES (dwa sygnały dziennie, ten sam wariant, R = D/8 na instrument)

| Portfel | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | p5 / p95 |
|---|---|---|---|---|---|
| NQ sam, R=D/6 | **2,861** | 1,030 | 60% | 40% | 0 / 9,720 |
| NQ sam, R=D/8 | **2,190** | 1,087 | 66% | 58% | 0 / 6,972 |
| NQ + ES, R=D/8 każdy | **3,654** | 1,220 | 59% | 32% | 0 / 12,562 |
| NQ + ES, R=D/10 każdy | **3,219** | 2,291 | 66% | 45% | 0 / 9,971 |

(ES na tym wariancie: E = +0.1218R, WR 44%, sygnał 51% dni)
