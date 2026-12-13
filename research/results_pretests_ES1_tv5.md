# Pre-tests on ES1_tv5 (5-min bars), 2021-11-24 → 2026-09-11, 1193 sessions, cost 0.625 pts RT

Numbers are NET of cost. 'years>0' = number of calendar years with positive mean. CFD proxy caveat applies.


### T1 — Late-day momentum (Gao 2018 / Baltussen 2021)

Position at 15:30 in the sign of the day's move, flat 15:59. Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| sign(15:30 − prev close) | 1192 | -0.810 | -0.185 | -2.18 | 46% | 2/6 |
|   … only if |move| > 0.3·ATR | 743 | -0.959 | -0.334 | -2.01 | 46% | 3/6 |
|   … only if |move| > 0.5·ATR | 532 | -0.813 | -0.188 | -1.44 | 46% | 2/6 |
|   … only if |move| > 0.8·ATR | 302 | -0.383 | +0.242 | -0.53 | 45% | 3/6 |
|   … RV tercile 0 | 391 | -1.660 | -1.035 | -3.22 | 43% | 0/4 |
|   … RV tercile 1 | 390 | -0.665 | -0.040 | -1.04 | 46% | 1/6 |
|   … RV tercile 2 | 391 | -0.423 | +0.202 | -0.55 | 49% | 3/6 |
|   … |move|>0.5·ATR & high-vol tercile | 170 | +0.007 | +0.632 | +0.01 | 49% | 3/5 |
| sign(15:30 − 09:30 open) | 1193 | -0.954 | -0.329 | -2.57 | 45% | 2/6 |
| sign(10:00 − prev close) [Gao first-30-min] | 1192 | -0.541 | +0.084 | -1.46 | 48% | 1/6 |

### T2 — Opening-move reversal (Grant–Wolf–Yu 2005; MR-1)

m = (10:00 price − prev close)/ATR. |m| > k → fade at 10:00. Exits: time 12:30, or touch of prev close (limit) else 12:30. Stop 1.5·ATR/4 from entry (catastrophic). Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| k=0.4, exit=time | 431 | +1.463 | +2.088 | +1.01 | 43% | 3/6 |
| k=0.4, exit=touch | 431 | +0.573 | +1.198 | +0.45 | 43% | 3/6 |
| k=0.6, exit=time | 237 | +1.593 | +2.218 | +0.78 | 42% | 4/6 |
| k=0.6, exit=touch | 237 | +1.158 | +1.783 | +0.62 | 42% | 3/6 |
|   … RV tercile 0 | 89 | -1.547 | -0.922 | -0.76 | 38% | 1/4 |
|   … RV tercile 1 | 77 | +0.569 | +1.194 | +0.16 | 39% | 2/5 |
|   … RV tercile 2 | 70 | +5.685 | +6.310 | +1.32 | 50% | 4/5 |
|   … fade only towards 20-d trend | 127 | +2.789 | +3.414 | +1.12 | 45% | 3/5 |
|   … fade against 20-d trend | 110 | -0.726 | -0.101 | -0.25 | 38% | 2/6 |
| k=0.8, exit=time | 125 | +2.248 | +2.873 | +0.80 | 42% | 3/5 |
| k=0.8, exit=touch | 125 | +2.238 | +2.863 | +0.83 | 42% | 3/5 |

### T3 — Opening gap: fill statistics and gap fade (MR-2)

|   … |gap|>0.75 & RV tercile 0 | 44 | -3.881 | -3.256 | -1.33 | 41% | 1/4 |
|   … |gap|>0.75 & RV tercile 1 | 41 | +4.973 | +5.598 | +1.05 | 46% | 3/5 |
|   … |gap|>0.75 & RV tercile 2 | 28 | +8.188 | +8.812 | +0.95 | 54% | 4/4 |
| |gap|/ATR bucket | n | P(fill by 10:30) | P(fill by close) |
|---|---|---|---|
| 0.1–0.25 | 321 | 56% | 76% |
| 0.25–0.5 | 343 | 24% | 50% |
| 0.5–0.75 | 151 | 7% | 38% |
| 0.75–1.0 | 71 | 3% | 20% |
| 1.0–9 | 42 | 2% | 14% |

Gap fade at 09:30 open, target prev close, stop 1×gap, time exit 10:30. Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| |gap| in [0.1,0.25)·ATR | 321 | +0.236 | +0.861 | +0.36 | 53% | 3/6 |
| |gap| in [0.25,0.5)·ATR | 343 | -1.398 | -0.773 | -1.35 | 48% | 1/6 |
| |gap| in [0.5,0.75)·ATR | 151 | -0.670 | -0.045 | -0.37 | 46% | 2/6 |
| |gap| in [0.75,9)·ATR | 113 | +2.322 | +2.947 | +0.78 | 46% | 2/5 |
|   … [0.25,0.75) & gap against 20-d trend | 254 | -1.130 | -0.505 | -0.91 | 47% | 1/6 |
|   … [0.25,0.75) & gap with 20-d trend | 240 | -1.223 | -0.598 | -0.93 | 48% | 3/5 |

### T4 — Opening range breakout (ORB-1/2/4, Zarattini 5-min)

First breakout (1-min high/low beyond OR) after the OR until 14:30 (90-min OR: until 15:30); fill at OR level + 1 tick already in cost; stop = opposite side of OR (capped at 1·ATR); exit stop or 15:59. One trade/day. Net of cost. 'R' = stop distance.


**OR = 5 min**

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 | mean net (R) |
|---|---|---|---|---|---|---|---|
| all | 1178 | -0.035 | +0.590 | -0.05 | 24% | 2/6 | +0.012 |
|   longs | 623 | +0.162 | +0.787 | +0.17 | 25% | 3/6 | +0.018 |
|   shorts | 555 | -0.256 | +0.369 | -0.23 | 23% | 2/6 | +0.004 |
|   prev day NR7 | 203 | +1.178 | +1.803 | +0.70 | 26% | 3/6 | +0.097 |
|   prev day inside | 108 | +0.391 | +1.016 | +0.15 | 26% | 2/5 | +0.089 |
|   RV tercile 0 | 391 | +0.438 | +1.063 | +0.44 | 24% | 3/4 | +0.042 |
|   RV tercile 1 | 390 | -0.450 | +0.175 | -0.38 | 24% | 2/6 | -0.014 |
|   RV tercile 2 | 391 | -0.252 | +0.373 | -0.17 | 24% | 1/6 | -0.018 |
|   OR width < 0.25·ATR | 1059 | -0.006 | +0.619 | -0.01 | 24% | 3/6 | +0.021 |
|   OR width ≥ 0.25·ATR | 119 | -0.293 | +0.332 | -0.09 | 29% | 3/5 | -0.075 |
|   breakout with 20-d trend | 582 | +0.154 | +0.779 | +0.15 | 25% | 4/6 | +0.039 |
|   breakout against 20-d trend | 596 | -0.219 | +0.406 | -0.22 | 23% | 2/6 | -0.015 |
|   entry before 10:30 | 1176 | -0.031 | +0.594 | -0.04 | 24% | 2/6 | +0.013 |
|   entry after 10:30 | 2 | -2.125 | -1.500 | -0.47 | 50% | 1/2 | -0.481 |
|   first-15-min volume > 1.2× median | 288 | +1.441 | +2.066 | +0.75 | 26% | 2/5 | +0.125 |
|   first-15-min volume ≤ 1.2× median | 885 | -0.540 | +0.085 | -0.75 | 23% | 2/6 | -0.032 |
|   gap > 0.5·ATR, breakout in gap direction | 114 | +4.816 | +5.441 | +1.58 | 32% | 4/5 | +0.436 |

**OR = 15 min**

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 | mean net (R) |
|---|---|---|---|---|---|---|---|
| all | 1178 | -0.116 | +0.509 | -0.14 | 34% | 2/6 | +0.008 |
|   longs | 597 | +0.548 | +1.173 | +0.49 | 37% | 3/6 | +0.054 |
|   shorts | 581 | -0.798 | -0.173 | -0.66 | 31% | 2/6 | -0.039 |
|   prev day NR7 | 203 | +3.539 | +4.164 | +1.79 | 40% | 4/6 | +0.236 |
|   prev day inside | 108 | -1.310 | -0.685 | -0.48 | 34% | 1/5 | +0.013 |
|   RV tercile 0 | 391 | -0.305 | +0.320 | -0.29 | 32% | 2/4 | +0.006 |
|   RV tercile 1 | 390 | -0.821 | -0.196 | -0.61 | 35% | 2/6 | -0.040 |
|   RV tercile 2 | 391 | +0.745 | +1.370 | +0.42 | 36% | 2/6 | +0.050 |
|   OR width < 0.25·ATR | 692 | +1.143 | +1.768 | +1.23 | 32% | 5/6 | +0.064 |
|   OR width ≥ 0.25·ATR | 486 | -1.908 | -1.283 | -1.29 | 37% | 2/6 | -0.071 |
|   breakout with 20-d trend | 586 | +0.942 | +1.567 | +0.82 | 37% | 3/6 | +0.069 |
|   breakout against 20-d trend | 592 | -1.163 | -0.538 | -1.00 | 32% | 1/6 | -0.051 |
|   entry before 10:30 | 1162 | -0.031 | +0.594 | -0.04 | 34% | 2/6 | +0.015 |
|   entry after 10:30 | 16 | -6.266 | -5.641 | -2.04 | 19% | 1/4 | -0.514 |
|   first-15-min volume > 1.2× median | 288 | -0.857 | -0.232 | -0.40 | 36% | 2/5 | -0.015 |
|   first-15-min volume ≤ 1.2× median | 885 | +0.156 | +0.781 | +0.19 | 34% | 4/6 | +0.016 |
|   gap > 0.5·ATR, breakout in gap direction | 141 | +0.597 | +1.222 | +0.22 | 39% | 3/6 | +0.127 |

**OR = 30 min**

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 | mean net (R) |
|---|---|---|---|---|---|---|---|
| all | 1170 | +0.523 | +1.148 | +0.60 | 42% | 3/6 | +0.065 |
|   longs | 618 | -0.146 | +0.479 | -0.14 | 44% | 4/6 | +0.034 |
|   shorts | 552 | +1.272 | +1.897 | +0.92 | 41% | 3/6 | +0.099 |
|   prev day NR7 | 202 | +6.146 | +6.771 | +2.94 | 49% | 5/6 | +0.293 |
|   prev day inside | 108 | -0.572 | +0.053 | -0.20 | 45% | 3/5 | +0.087 |
|   RV tercile 0 | 390 | +1.160 | +1.785 | +0.97 | 42% | 3/4 | +0.104 |
|   RV tercile 1 | 386 | -0.258 | +0.367 | -0.18 | 41% | 3/6 | +0.056 |
|   RV tercile 2 | 388 | +0.693 | +1.318 | +0.39 | 43% | 4/6 | +0.030 |
|   OR width < 0.25·ATR | 372 | +1.665 | +2.290 | +1.39 | 39% | 5/6 | +0.168 |
|   OR width ≥ 0.25·ATR | 798 | -0.009 | +0.616 | -0.01 | 44% | 1/6 | +0.016 |
|   breakout with 20-d trend | 601 | +1.692 | +2.317 | +1.41 | 44% | 4/6 | +0.126 |
|   breakout against 20-d trend | 569 | -0.712 | -0.087 | -0.57 | 40% | 1/6 | -0.000 |
|   entry before 10:30 | 1029 | +0.045 | +0.670 | +0.05 | 41% | 3/6 | +0.056 |
|   entry after 10:30 | 141 | +4.008 | +4.633 | +2.03 | 52% | 5/5 | +0.130 |
|   first-15-min volume > 1.2× median | 283 | -1.305 | -0.680 | -0.62 | 43% | 2/5 | -0.023 |
|   first-15-min volume ≤ 1.2× median | 882 | +1.164 | +1.789 | +1.26 | 42% | 5/6 | +0.093 |
|   gap > 0.5·ATR, breakout in gap direction | 142 | -0.185 | +0.440 | -0.07 | 47% | 2/6 | +0.057 |

**OR = 90 min**

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 | mean net (R) |
|---|---|---|---|---|---|---|---|
| all | 1063 | +1.039 | +1.664 | +1.11 | 49% | 3/6 | +0.016 |
|   longs | 580 | +1.170 | +1.795 | +0.94 | 52% | 4/6 | +0.030 |
|   shorts | 483 | +0.882 | +1.507 | +0.62 | 45% | 3/6 | -0.000 |
|   prev day NR7 | 187 | +4.041 | +4.666 | +1.93 | 51% | 5/6 | +0.092 |
|   prev day inside | 95 | +0.722 | +1.347 | +0.24 | 48% | 1/5 | +0.040 |
|   RV tercile 0 | 352 | -0.478 | +0.147 | -0.42 | 46% | 1/4 | -0.044 |
|   RV tercile 1 | 338 | -0.413 | +0.212 | -0.27 | 47% | 2/6 | +0.007 |
|   RV tercile 2 | 367 | +3.878 | +4.503 | +1.90 | 54% | 5/6 | +0.082 |
|   OR width < 0.25·ATR | 75 | +0.862 | +1.487 | +0.38 | 48% | 5/6 | +0.013 |
|   OR width ≥ 0.25·ATR | 988 | +1.053 | +1.678 | +1.06 | 49% | 3/6 | +0.017 |
|   breakout with 20-d trend | 546 | +1.441 | +2.066 | +1.18 | 51% | 5/6 | +0.053 |
|   breakout against 20-d trend | 517 | +0.615 | +1.240 | +0.43 | 48% | 2/6 | -0.023 |
|   entry before 10:30 | 0 | — | — | — | — | — | +nan |
|   entry after 10:30 | 1063 | +1.039 | +1.664 | +1.11 | 49% | 3/6 | +0.016 |
|   first-15-min volume > 1.2× median | 244 | +1.584 | +2.209 | +0.56 | 48% | 2/5 | +0.006 |
|   first-15-min volume ≤ 1.2× median | 814 | +0.923 | +1.548 | +1.05 | 50% | 3/6 | +0.020 |
|   gap > 0.5·ATR, breakout in gap direction | 117 | +2.522 | +3.147 | +1.09 | 62% | 5/6 | +0.087 |

### T6 — Event study: mean signed path after a large opening gap and after a large 10:00 move (ATR units, + = continuation of the move)

| condition | n | 0935 | 0945 | 1000 | 1030 | 1130 | 1230 | 1430 | 1530 | 1559 |
|---|---|---|---|---|---|---|---|---|---|---|
| gap |gap| 0.25–0.5 ATR (vs 09:30 open) | 343 | -0.000 | +0.004 | -0.001 | +0.004 | -0.004 | -0.001 | +0.006 | +0.025 | +0.012 |
| gap |gap| 0.5–0.75 ATR (vs 09:30 open) | 151 | -0.013 | -0.017 | -0.000 | +0.013 | -0.040 | -0.065 | -0.086 | -0.084 | -0.069 |
| gap |gap| 0.75–1.0 ATR (vs 09:30 open) | 71 | -0.013 | +0.011 | +0.020 | +0.006 | -0.025 | -0.022 | -0.034 | -0.036 | -0.051 |
| gap |gap| > 1.0 ATR (vs 09:30 open) | 42 | -0.040 | -0.032 | -0.023 | -0.057 | -0.069 | -0.164 | -0.101 | -0.103 | -0.145 |
| 10:00 move |m10| 0.4–0.6 ATR (vs 10:00 price) | 194 | -0.085 | -0.053 | +0.000 | +0.029 | -0.020 | -0.031 | -0.039 | +0.012 | +0.031 |
| 10:00 move |m10| 0.6–1.0 ATR (vs 10:00 price) | 166 | -0.123 | -0.067 | +0.000 | +0.002 | -0.008 | -0.016 | -0.038 | -0.049 | -0.077 |
| 10:00 move |m10| > 1.0 ATR (vs 10:00 price) | 71 | -0.166 | -0.112 | +0.000 | -0.005 | -0.026 | -0.061 | -0.016 | -0.021 | -0.031 |

### T8 — Opening-drive continuation (exploratory, suggested by T6 paths)

m = (10:00 − prev close)/ATR; |m| > k → enter WITH the move at 10:00; stop 0.5·ATR from entry; exit 15:30 or 15:59. Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| k=0.4, exit 15:30 | 431 | -2.166 | -1.541 | -1.36 | 48% | 1/6 |
| k=0.4, exit 15:59 | 431 | -2.268 | -1.643 | -1.37 | 46% | 2/6 |
| k=0.6, exit 15:30 | 237 | -1.604 | -0.979 | -0.71 | 49% | 4/6 |
|   … RV tercile 0 | 89 | -1.033 | -0.408 | -0.38 | 44% | 2/4 |
|   … RV tercile 1 | 77 | -2.341 | -1.716 | -0.66 | 52% | 2/5 |
|   … RV tercile 2 | 70 | -1.602 | -0.977 | -0.29 | 51% | 1/5 |
|   … move with 20-d trend | 109 | +0.053 | +0.678 | +0.02 | 50% | 2/5 |
|   … move against 20-d trend | 128 | -3.015 | -2.390 | -1.01 | 48% | 4/6 |
|   … longs | 115 | -2.469 | -1.844 | -0.85 | 51% | 2/5 |
|   … shorts | 122 | -0.790 | -0.165 | -0.23 | 47% | 4/6 |
| k=0.6, exit 15:59 | 237 | -1.942 | -1.317 | -0.83 | 46% | 2/6 |
| k=0.8, exit 15:30 | 125 | -3.036 | -2.411 | -1.00 | 45% | 2/5 |
| k=0.8, exit 15:59 | 125 | -2.684 | -2.059 | -0.80 | 42% | 2/5 |

### T9 — Initial-balance (09:30–10:30) single-break continuation (A9 spec)

Entry: first 1-min close beyond IB high/low between 10:30 and 14:30; stop = opposite IB side (cap 1·ATR); exits: target 0.75×IB, or hold to 15:55. Filter IB ≤ 1.2·ATR. Side filter: open vs overnight midpoint. Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| target 0.75×IB | 1091 | -0.114 | +0.511 | -0.16 | 56% | 3/6 |
| hold to 15:55 | 1091 | +0.396 | +1.021 | +0.44 | 48% | 4/6 |
|   target, break in direction of open-vs-ON-midpoint | 552 | +0.686 | +1.311 | +0.71 | 57% | 3/6 |
|   hold, break in direction of open-vs-ON-midpoint | 552 | +1.005 | +1.630 | +0.89 | 51% | 5/6 |
|   target, break against ON-midpoint side | 539 | -0.934 | -0.309 | -0.87 | 54% | 2/6 |
|   hold, RV tercile 0 | 363 | -0.144 | +0.481 | -0.12 | 47% | 2/4 |
|   hold, RV tercile 1 | 353 | -0.437 | +0.188 | -0.27 | 46% | 2/5 |
|   hold, RV tercile 2 | 369 | +1.699 | +2.324 | +0.93 | 52% | 4/6 |
|   hold, IB < 0.5·ATR | 736 | +1.306 | +1.931 | +1.36 | 47% |  |
|   hold, IB ≥ 0.5·ATR | 355 | -1.491 | -0.866 | -0.79 | 51% |  |

### T10 — Small-gap fill inside prior range (A8/A9 spec)

|gap| < 0.3·ATR AND 09:30 open inside prior day's RTH high–low → fade at 09:31 toward prev close; target prev close; stop 1×gap (min 0.1·ATR); time exit 12:00. Net of cost.

| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |
|---|---|---|---|---|---|---|
| inside prior range | 405 | -0.593 | +0.032 | -0.96 | 49% | 1/6 |
| outside prior range (control) | 128 | +0.085 | +0.710 | +0.07 | 48% | 3/6 |
|   inside, RV tercile 0 | 145 | +0.225 | +0.850 | +0.34 | 52% | 1/4 |
|   inside, RV tercile 1 | 126 | -0.669 | -0.044 | -0.63 | 49% | 3/6 |
|   inside, RV tercile 2 | 133 | -1.301 | -0.676 | -0.92 | 46% | 3/5 |

### T7 — Candidate rules — by year (mean net pts / n)

| year | lateday |move|>0.5ATR | lateday RV terc2 | gap fade |gap|>0.75 | gap fade 0.25-0.75 | ORB5 gap-and-go | ORB5 width>=0.25ATR | ORB15 gap-and-go | ORB30 gap-and-go | ORB90 gap-and-go | ORB90 all | drive k0.6 exit15:30 | IB break hold | IB break target0.75 | smallgap fill inside |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2021 | -0.06 / 4 | -0.88 / 1 | — | -11.71 / 3 | — | — | -18.62 / 1 | -24.62 / 1 | -33.88 / 1 | -0.57 / 9 | +4.12 / 1 | +1.38 / 7 | -1.78 / 7 | -6.88 / 2 |
| 2022 | +1.43 / 111 | +0.71 / 208 | -2.75 / 16 | -4.66 / 110 | +12.72 / 20 | +2.03 / 23 | +6.56 / 28 | +4.12 / 28 | +5.73 / 27 | +4.43 / 227 | +0.58 / 51 | +2.51 / 232 | +1.02 / 232 | -1.66 / 84 |
| 2023 | +0.49 / 111 | +2.27 / 49 | -4.40 / 20 | -0.01 / 110 | +1.71 / 20 | -8.55 / 23 | +1.89 / 23 | -0.91 / 26 | +1.36 / 22 | +0.00 / 238 | -0.35 / 35 | +0.07 / 232 | -1.26 / 232 | +0.93 / 96 |
| 2024 | -1.40 / 112 | +2.48 / 17 | -0.85 / 28 | -1.34 / 101 | +5.15 / 28 | +7.64 / 21 | +2.25 / 31 | +3.06 / 35 | +0.69 / 29 | -0.75 / 228 | +2.72 / 52 | -0.54 / 233 | -0.56 / 233 | -0.28 / 80 |
| 2025 | -3.08 / 104 | -5.32 / 72 | +6.00 / 27 | +0.73 / 96 | +5.88 / 26 | +3.13 / 29 | -0.93 / 32 | -0.57 / 27 | +0.15 / 20 | +1.56 / 218 | -11.13 / 54 | +0.15 / 230 | +0.15 / 230 | -1.43 / 84 |
| 2026 | -1.88 / 90 | -1.87 / 44 | +11.65 / 22 | +0.45 / 74 | -1.84 / 20 | -5.92 / 23 | -6.32 / 26 | -7.41 / 25 | +6.75 / 18 | -0.46 / 143 | +1.32 / 44 | -0.55 / 157 | +0.27 / 157 | -0.57 / 59 |

### T5 — Overnight vs intraday, and the 02:00–05:00 ET window, by year (points, mean per day)

| year | overnight mean | intraday mean | 02:00–05:00 mean | n |
|---|---|---|---|---|
| 2021 | +2.12 | +2.11 | -2.17 | 24 |
| 2022 | -2.86 | -0.92 | +0.14 | 250 |
| 2023 | +0.09 | +3.05 | -0.20 | 248 |
| 2024 | +3.95 | -0.52 | +0.04 | 249 |
| 2025 | +1.91 | +1.07 | +0.97 | 247 |
| 2026 | +2.33 | +1.43 | +1.61 | 174 |
