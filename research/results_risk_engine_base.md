## PART A — exit rules × signal profile (gross edge per trade = +0.30R over the window, noise 1.5R, cost 0.12R)

### Profile: zero (gross edge +0.00R)

| Rule | E net (R) | WR | avg win | avg loss | σ | E/σ | hold (steps) | P(pass) EOD-trail 8R/12R, 3/day |
|---|---|---|---|---|---|---|---|---|
| A0 stop -1R, time exit | -0.124 | 40% | 1.23 | -1.04 | 1.28 | -0.097 | 87 | 8.0% (med 13 d) |
| A1 stop -1R, target +1R | -0.157 | 49% | 0.83 | -1.10 | 0.99 | -0.158 | 57 | 1.2% (med 22 d) |
| A2 stop -1R, target +0.5R | -0.173 | 64% | 0.38 | -1.17 | 0.75 | -0.231 | 33 | 0.0% (med 40 d) |
| A3 stop -1R, target +2R | -0.135 | 41% | 1.18 | -1.04 | 1.20 | -0.113 | 80 | 5.5% (med 15 d) |
| A4 breakeven @+0.5R, time exit | -0.124 | 25% | 1.46 | -0.66 | 1.12 | -0.111 | 67 | 5.6% (med 16 d) |
| A5 breakeven @+1R, time exit | -0.124 | 35% | 1.31 | -0.91 | 1.24 | -0.100 | 83 | 7.5% (med 14 d) |
| A6 trailing 1R | -0.124 | 34% | 1.11 | -0.76 | 1.08 | -0.115 | 62 | 4.9% (med 16 d) |
| A7 trailing 0.5R | -0.124 | 30% | 0.66 | -0.46 | 0.66 | -0.190 | 23 | 0.2% (med 26 d) |
| A8 scale-out 1/2 @+0.5R, BE, trail 1R | -0.147 | 60% | 0.42 | -0.99 | 0.79 | -0.185 | 56 | 0.2% (med 27 d) |
| A9 scale-out 1/2 @+1R, rest target +2R | -0.146 | 49% | 0.85 | -1.10 | 1.04 | -0.140 | 76 | 2.3% (med 20 d) |
| A10 scale-in +1/2 @+0.5R, target +1R | -0.108 | 47% | 0.45 | -0.60 | 0.58 | -0.187 | 57 | 0.0% (med 30 d) |
| A11 scale-in +1/2 @+0.5R, trail 1R | -0.079 | 27% | 0.85 | -0.43 | 0.69 | -0.115 | 62 | 1.7% (med 30 d) |
| A12 wide stop -2R, target +1R | -0.081 | 55% | 0.40 | -0.67 | 0.60 | -0.135 | 80 | 0.2% (med 54 d) |

### Profile: constant (gross edge +0.30R)

| Rule | E net (R) | WR | avg win | avg loss | σ | E/σ | hold (steps) | P(pass) EOD-trail 8R/12R, 3/day |
|---|---|---|---|---|---|---|---|---|
| A0 stop -1R, time exit | +0.110 | 48% | 1.34 | -1.02 | 1.38 | +0.080 | 92 | 49.5% (med 14 d) |
| A1 stop -1R, target +1R | -0.020 | 56% | 0.83 | -1.09 | 0.98 | -0.020 | 56 | 18.7% (med 26 d) |
| A2 stop -1R, target +0.5R | -0.095 | 69% | 0.38 | -1.16 | 0.72 | -0.132 | 32 | 0.6% (med 40 d) |
| A3 stop -1R, target +2R | +0.070 | 48% | 1.25 | -1.02 | 1.25 | +0.056 | 83 | 42.7% (med 16 d) |
| A4 breakeven @+0.5R, time exit | +0.058 | 31% | 1.59 | -0.63 | 1.23 | +0.047 | 71 | 40.1% (med 17 d) |
| A5 breakeven @+1R, time exit | +0.098 | 42% | 1.43 | -0.88 | 1.34 | +0.073 | 87 | 48.3% (med 14 d) |
| A6 trailing 1R | +0.044 | 40% | 1.23 | -0.74 | 1.18 | +0.037 | 66 | 37.6% (med 18 d) |
| A7 trailing 0.5R | -0.060 | 34% | 0.72 | -0.46 | 0.72 | -0.083 | 25 | 3.9% (med 34 d) |
| A8 scale-out 1/2 @+0.5R, BE, trail 1R | -0.038 | 64% | 0.48 | -0.99 | 0.83 | -0.045 | 60 | 11.2% (med 33 d) |
| A9 scale-out 1/2 @+1R, rest target +2R | +0.020 | 56% | 0.90 | -1.09 | 1.06 | +0.019 | 78 | 31.3% (med 22 d) |
| A10 scale-in +1/2 @+0.5R, target +1R | -0.033 | 54% | 0.45 | -0.60 | 0.57 | -0.058 | 56 | 4.1% (med 62 d) |
| A11 scale-in +1/2 @+0.5R, trail 1R | +0.024 | 33% | 0.94 | -0.42 | 0.78 | +0.031 | 66 | 38.4% (med 37 d) |
| A12 wide stop -2R, target +1R | +0.016 | 63% | 0.40 | -0.63 | 0.56 | +0.029 | 77 | 36.7% (med 63 d) |

### Profile: frontload (gross edge +0.30R)

| Rule | E net (R) | WR | avg win | avg loss | σ | E/σ | hold (steps) | P(pass) EOD-trail 8R/12R, 3/day |
|---|---|---|---|---|---|---|---|---|
| A0 stop -1R, time exit | +0.151 | 49% | 1.33 | -1.00 | 1.36 | +0.111 | 96 | 59.9% (med 14 d) |
| A1 stop -1R, target +1R | +0.058 | 59% | 0.84 | -1.08 | 0.97 | +0.060 | 55 | 48.4% (med 25 d) |
| A2 stop -1R, target +0.5R | -0.021 | 74% | 0.38 | -1.16 | 0.68 | -0.031 | 30 | 12.4% (med 50 d) |
| A3 stop -1R, target +2R | +0.126 | 50% | 1.26 | -1.00 | 1.25 | +0.100 | 85 | 57.0% (med 15 d) |
| A4 breakeven @+0.5R, time exit | +0.126 | 33% | 1.57 | -0.57 | 1.21 | +0.104 | 74 | 62.1% (med 17 d) |
| A5 breakeven @+1R, time exit | +0.147 | 43% | 1.42 | -0.83 | 1.33 | +0.111 | 90 | 60.8% (med 14 d) |
| A6 trailing 1R | +0.124 | 44% | 1.19 | -0.70 | 1.17 | +0.106 | 68 | 62.9% (med 18 d) |
| A7 trailing 0.5R | +0.035 | 40% | 0.75 | -0.44 | 0.76 | +0.046 | 26 | 47.2% (med 39 d) |
| A8 scale-out 1/2 @+0.5R, BE, trail 1R | +0.043 | 70% | 0.48 | -0.97 | 0.80 | +0.054 | 62 | 49.5% (med 36 d) |
| A9 scale-out 1/2 @+1R, rest target +2R | +0.090 | 59% | 0.89 | -1.08 | 1.05 | +0.086 | 80 | 56.8% (med 21 d) |
| A10 scale-in +1/2 @+0.5R, target +1R | -0.004 | 57% | 0.46 | -0.62 | 0.58 | -0.007 | 55 | 17.8% (med 63 d) |
| A11 scale-in +1/2 @+0.5R, trail 1R | +0.053 | 35% | 0.91 | -0.42 | 0.78 | +0.068 | 68 | 58.4% (med 37 d) |
| A12 wide stop -2R, target +1R | +0.040 | 64% | 0.41 | -0.63 | 0.55 | +0.073 | 73 | 62.6% (med 57 d) |

### Profile: mixture (gross edge +0.30R)

| Rule | E net (R) | WR | avg win | avg loss | σ | E/σ | hold (steps) | P(pass) EOD-trail 8R/12R, 3/day |
|---|---|---|---|---|---|---|---|---|
| A0 stop -1R, time exit | +0.133 | 48% | 1.41 | -1.03 | 1.42 | +0.093 | 92 | 53.7% (med 13 d) |
| A1 stop -1R, target +1R | -0.030 | 55% | 0.83 | -1.09 | 0.98 | -0.030 | 56 | 16.7% (med 25 d) |
| A2 stop -1R, target +0.5R | -0.103 | 69% | 0.38 | -1.16 | 0.72 | -0.142 | 32 | 0.4% (med 37 d) |
| A3 stop -1R, target +2R | +0.074 | 48% | 1.27 | -1.03 | 1.27 | +0.059 | 82 | 43.2% (med 16 d) |
| A4 breakeven @+0.5R, time exit | +0.084 | 31% | 1.66 | -0.64 | 1.28 | +0.065 | 72 | 46.7% (med 16 d) |
| A5 breakeven @+1R, time exit | +0.122 | 42% | 1.50 | -0.89 | 1.39 | +0.087 | 87 | 52.3% (med 13 d) |
| A6 trailing 1R | +0.070 | 40% | 1.30 | -0.75 | 1.24 | +0.056 | 66 | 44.4% (med 17 d) |
| A7 trailing 0.5R | -0.050 | 34% | 0.75 | -0.46 | 0.75 | -0.067 | 25 | 6.6% (med 32 d) |
| A8 scale-out 1/2 @+0.5R, BE, trail 1R | -0.028 | 64% | 0.51 | -0.99 | 0.85 | -0.033 | 60 | 14.4% (med 32 d) |
| A9 scale-out 1/2 @+1R, rest target +2R | +0.017 | 55% | 0.92 | -1.09 | 1.07 | +0.016 | 77 | 30.4% (med 22 d) |
| A10 scale-in +1/2 @+0.5R, target +1R | -0.037 | 53% | 0.45 | -0.60 | 0.57 | -0.066 | 56 | 2.9% (med 57 d) |
| A11 scale-in +1/2 @+0.5R, trail 1R | +0.048 | 33% | 1.00 | -0.42 | 0.82 | +0.058 | 66 | 52.5% (med 34 d) |
| A12 wide stop -2R, target +1R | +0.002 | 62% | 0.40 | -0.65 | 0.57 | +0.004 | 77 | 23.1% (med 63 d) |

## PART B — account-level sizing rules (3 trades/day; EOD-trail D=8R, T=12R)

### Pool SUPERFAIR: WR 60 %, win +1.0R, loss −1R, cost 0.12R: E = +0.079R, σ = 0.98, E/σ = +0.081

#### no deadline, no DLL

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 54.7% | 45.3% | 0.0% | 38.6% | 22 | 0.0% |
| half_until_buffer | 61.7% | 35.9% | 2.4% | 24.0% | 37 | 0.0% |
| cut_after_loss_day | 59.0% | 40.9% | 0.1% | 31.0% | 29 | 0.0% |
| cushion_conservative | 64.3% | 11.3% | 24.4% | 15.9% | 51 | 0.0% |
| cushion | 65.8% | 21.2% | 13.0% | 27.0% | 37 | 0.0% |
| anti_martingale | 49.4% | 50.6% | 0.0% | 46.0% | 14 | 0.0% |
| bold2x | 43.8% | 56.2% | 0.0% | 43.8% | 7 | 0.0% |

#### 30-day deadline (Firm B 4.0-like)

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 38.9% | 35.8% | 25.3% | 38.9% | 19 | 0.0% |
| half_until_buffer | 23.9% | 11.1% | 65.0% | 23.9% | 21 | 0.0% |
| cut_after_loss_day | 30.7% | 24.5% | 44.8% | 30.7% | 20 | 0.0% |
| cushion_conservative | 15.8% | 0.9% | 83.2% | 15.8% | 22 | 0.0% |
| cushion | 26.8% | 3.2% | 70.0% | 26.8% | 18 | 0.0% |
| anti_martingale | 45.6% | 48.7% | 5.7% | 45.6% | 14 | 0.0% |
| bold2x | 44.0% | 56.0% | 0.0% | 44.0% | 8 | 0.0% |

#### DLL 4R/day (soft) + consistency 40 %

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 54.9% | 45.1% | 0.0% | 38.6% | 22 | 0.0% |
| half_until_buffer | 61.6% | 36.1% | 2.3% | 24.5% | 36 | 0.0% |
| cut_after_loss_day | 58.9% | 41.0% | 0.1% | 31.2% | 29 | 0.0% |
| cushion_conservative | 64.6% | 11.1% | 24.3% | 15.3% | 51 | 0.0% |
| cushion | 66.0% | 20.9% | 13.1% | 27.0% | 38 | 0.0% |
| anti_martingale | 49.1% | 50.9% | 0.0% | 45.7% | 14 | 44.4% |
| bold2x | 41.3% | 58.7% | 0.0% | 41.3% | 9 | 75.0% |

### Pool SUBFAIR (control): WR 60 %, win +0.8R, loss −1R, cost 0.12R: E = -0.039R, σ = 0.88, E/σ = -0.044

#### no deadline, no DLL

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 11.8% | 88.1% | 0.0% | 6.0% | 30 | 0.0% |
| half_until_buffer | 7.6% | 86.5% | 5.9% | 2.1% | 44 | 0.0% |
| cut_after_loss_day | 10.3% | 89.4% | 0.3% | 4.0% | 36 | 0.0% |
| cushion_conservative | 4.4% | 72.3% | 23.3% | 0.9% | 49 | 0.0% |
| cushion | 7.2% | 82.9% | 9.9% | 3.3% | 33 | 0.0% |
| anti_martingale | 15.0% | 85.0% | 0.0% | 13.0% | 17 | 0.0% |
| bold2x | 18.5% | 81.5% | 0.0% | 18.4% | 10 | 0.0% |

#### 30-day deadline (Firm B 4.0-like)

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 5.6% | 66.5% | 27.9% | 5.6% | 21 | 0.0% |
| half_until_buffer | 2.2% | 21.2% | 76.7% | 2.2% | 23 | 0.0% |
| cut_after_loss_day | 4.1% | 54.9% | 41.0% | 4.1% | 22 | 0.0% |
| cushion_conservative | 1.1% | 5.4% | 93.5% | 1.1% | 24 | 0.0% |
| cushion | 3.4% | 14.8% | 81.8% | 3.4% | 18 | 0.0% |
| anti_martingale | 12.5% | 79.8% | 7.7% | 12.5% | 16 | 0.0% |
| bold2x | 18.2% | 81.5% | 0.2% | 18.2% | 10 | 0.0% |

#### DLL 4R/day (soft) + consistency 40 %

| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |
|---|---|---|---|---|---|---|
| fixed | 11.3% | 88.6% | 0.0% | 5.9% | 29 | 0.0% |
| half_until_buffer | 8.0% | 85.8% | 6.3% | 2.2% | 45 | 0.0% |
| cut_after_loss_day | 10.5% | 89.3% | 0.2% | 4.1% | 36 | 0.0% |
| cushion_conservative | 4.3% | 71.5% | 24.2% | 1.1% | 48 | 0.0% |
| cushion | 7.1% | 83.0% | 9.9% | 3.2% | 34 | 0.0% |
| anti_martingale | 14.9% | 85.1% | 0.0% | 13.0% | 17 | 46.3% |
| bold2x | 19.0% | 81.0% | 0.0% | 18.8% | 10 | 76.0% |

DONE
