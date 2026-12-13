# YouTube thesis check — NQ real data, Firm A-50K-like rules, v3 engine


## Evaluation, period = all  (P(pass) per single attempt; fee ≈ $49 per 21 sessions)

| variant | fraction of cushion | 5 sess. | 20 sess. | 60 sess. | 120 sess. | cost/pass @120 |
|---|---|---|---|---|---|---|
| E0 TP0.5R | 0.5 | 0.0% | 13.8% | 21.8% | 24.5% | $1,200 |
| E0 TP0.5R | 0.9 | 19.6% | 26.2% | 26.7% | 26.6% | $1,104 |
| E1 TP1R | 0.5 | 5.6% | 24.2% | 29.7% | 32.1% | $915 |
| E1 TP1R | 0.9 | 28.0% | 33.6% | 34.2% | 34.4% | $854 |
| E2 acct-target | 0.5 | 14.6% | 29.6% | 35.0% | 37.0% | $794 |
| E2 acct-target | 0.9 | 33.3% | 37.4% | 37.5% | 38.0% | $774 |

## Funded value per passed account, period = all (250 sessions, risk $250 = D/8 fixed, whole MNQ)

| funded variant | net cash / account | median | P(≥1 payout) | payouts | P(alive 250) |
|---|---|---|---|---|---|
| F0 hold+trend | **$1,542** | $1,385 | 86% | 1.7 | 100% |
| F1 TP1R+trend | **$1,660** | $1,532 | 94% | 3.5 | 100% |
| F4 TP0.5R+trend | **$0** | $0 | 0% | 0.0 | 100% |

## Cycle EV per account, period = all: P(pass) × V_funded − fee/P(pass) − activation

| eval | clock | P(pass) | funded | V_funded | fees to pass | **cycle EV** |
|---|---|---|---|---|---|---|
| E0 TP0.5R | 20 | 26.2% | F0 hold+trend | $1,542 | $187 | **$+68** |
| E0 TP0.5R | 20 | 26.2% | F1 TP1R+trend | $1,660 | $187 | **$+99** |
| E0 TP0.5R | 20 | 26.2% | F4 TP0.5R+trend | $0 | $187 | **$-336** |
| E0 TP0.5R | 120 | 26.6% | F0 hold+trend | $1,542 | $1,104 | **$-842** |
| E0 TP0.5R | 120 | 26.6% | F1 TP1R+trend | $1,660 | $1,104 | **$-811** |
| E0 TP0.5R | 120 | 26.6% | F4 TP0.5R+trend | $0 | $1,104 | **$-1,253** |
| E1 TP1R | 20 | 33.6% | F0 hold+trend | $1,542 | $146 | **$+223** |
| E1 TP1R | 20 | 33.6% | F1 TP1R+trend | $1,660 | $146 | **$+262** |
| E1 TP1R | 20 | 33.6% | F4 TP0.5R+trend | $0 | $146 | **$-295** |
| E1 TP1R | 120 | 34.4% | F0 hold+trend | $1,542 | $854 | **$-472** |
| E1 TP1R | 120 | 34.4% | F1 TP1R+trend | $1,660 | $854 | **$-431** |
| E1 TP1R | 120 | 34.4% | F4 TP0.5R+trend | $0 | $854 | **$-1,003** |
| E2 acct-target | 20 | 37.4% | F0 hold+trend | $1,542 | $131 | **$+296** |
| E2 acct-target | 20 | 37.4% | F1 TP1R+trend | $1,660 | $131 | **$+340** |
| E2 acct-target | 20 | 37.4% | F4 TP0.5R+trend | $0 | $131 | **$-280** |
| E2 acct-target | 120 | 38.0% | F0 hold+trend | $1,542 | $774 | **$-338** |
| E2 acct-target | 120 | 38.0% | F1 TP1R+trend | $1,660 | $774 | **$-293** |
| E2 acct-target | 120 | 38.0% | F4 TP0.5R+trend | $0 | $774 | **$-923** |

## Evaluation, period = 2025+  (P(pass) per single attempt; fee ≈ $49 per 21 sessions)

| variant | fraction of cushion | 5 sess. | 20 sess. | 60 sess. | 120 sess. | cost/pass @120 |
|---|---|---|---|---|---|---|
| E0 TP0.5R | 0.5 | 0.0% | 8.9% | 16.9% | 20.4% | $1,444 |
| E0 TP0.5R | 0.9 | 15.5% | 21.0% | 23.4% | 24.6% | $1,195 |
| E1 TP1R | 0.5 | 4.2% | 20.3% | 24.2% | 26.7% | $1,101 |
| E1 TP1R | 0.9 | 24.7% | 28.7% | 30.0% | 30.2% | $972 |
| E2 acct-target | 0.5 | 9.5% | 19.6% | 26.1% | 31.2% | $941 |
| E2 acct-target | 0.9 | 28.1% | 30.5% | 33.3% | 35.4% | $830 |

## Funded value per passed account, period = 2025+ (250 sessions, risk $250 = D/8 fixed, whole MNQ)

| funded variant | net cash / account | median | P(≥1 payout) | payouts | P(alive 250) |
|---|---|---|---|---|---|
| F0 hold+trend | **$1,392** | $1,307 | 86% | 1.6 | 100% |
| F1 TP1R+trend | **$1,208** | $1,107 | 89% | 2.3 | 100% |
| F4 TP0.5R+trend | **$0** | $0 | 0% | 0.0 | 100% |

## Cycle EV per account, period = 2025+: P(pass) × V_funded − fee/P(pass) − activation

| eval | clock | P(pass) | funded | V_funded | fees to pass | **cycle EV** |
|---|---|---|---|---|---|---|
| E0 TP0.5R | 20 | 21.0% | F0 hold+trend | $1,392 | $233 | **$-90** |
| E0 TP0.5R | 20 | 21.0% | F1 TP1R+trend | $1,208 | $233 | **$-129** |
| E0 TP0.5R | 20 | 21.0% | F4 TP0.5R+trend | $0 | $233 | **$-382** |
| E0 TP0.5R | 120 | 24.6% | F0 hold+trend | $1,392 | $1,195 | **$-1,002** |
| E0 TP0.5R | 120 | 24.6% | F1 TP1R+trend | $1,208 | $1,195 | **$-1,047** |
| E0 TP0.5R | 120 | 24.6% | F4 TP0.5R+trend | $0 | $1,195 | **$-1,344** |
| E1 TP1R | 20 | 28.7% | F0 hold+trend | $1,392 | $171 | **$+79** |
| E1 TP1R | 20 | 28.7% | F1 TP1R+trend | $1,208 | $171 | **$+26** |
| E1 TP1R | 20 | 28.7% | F4 TP0.5R+trend | $0 | $171 | **$-320** |
| E1 TP1R | 120 | 30.2% | F0 hold+trend | $1,392 | $972 | **$-700** |
| E1 TP1R | 120 | 30.2% | F1 TP1R+trend | $1,208 | $972 | **$-756** |
| E1 TP1R | 120 | 30.2% | F4 TP0.5R+trend | $0 | $972 | **$-1,121** |
| E2 acct-target | 20 | 30.5% | F0 hold+trend | $1,392 | $160 | **$+116** |
| E2 acct-target | 20 | 30.5% | F1 TP1R+trend | $1,208 | $160 | **$+59** |
| E2 acct-target | 20 | 30.5% | F4 TP0.5R+trend | $0 | $160 | **$-309** |
| E2 acct-target | 120 | 35.4% | F0 hold+trend | $1,392 | $830 | **$-485** |
| E2 acct-target | 120 | 35.4% | F1 TP1R+trend | $1,208 | $830 | **$-551** |
| E2 acct-target | 120 | 35.4% | F4 TP0.5R+trend | $0 | $830 | **$-979** |
DONE
