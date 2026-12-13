# Fast-pass engine: P(pass within k days), 1 trade/day, empirical G1/ORB paths (BE@1R, hold) — ES1_tv5

| Strategy | P(signal/day) | E (R) | WR | P(MFE≥1R) | P(MFE≥2R) | P(MFE≥3R) |
|---|---|---|---|---|---|---|
| ES1 G1 k=0.3 OR30 | 30% | -0.018 | 37% | 42% | 12% | 5% |
| ES1 G1 k=0.5 OR30 | 15% | -0.090 | 37% | 39% | 9% | 5% |
| ES1 ORB30 unconditional | 67% | -0.002 | 36% | 40% | 14% | 6% |
| ES1 ORB15 unconditional | 76% | -0.016 | 26% | 45% | 20% | 11% |

## 50K EOD-trail T/D=1.5 (T=3000,D=2000)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| ES1 G1 k=0.3 OR30 | 24.4% | 13.5% | 3.5% | 33.7% | 37.9% | 359 (paid 25%) | -33 | +1 |
| ES1 G1 k=0.5 OR30 | 12.6% | 5.9% | 1.7% | 20.7% | 29.0% | 80 (paid 7%) | -110 | -103 |
| ES1 ORB30 unconditional | 36.5% | 21.9% | 10.2% | 38.0% | 38.1% | 579 (paid 20%) | +91 | +100 |
| ES1 ORB15 unconditional | 32.6% | 18.5% | 10.6% | 33.0% | 33.0% | 518 (paid 16%) | +49 | +51 |

## 50K intraday-trail T/D=1.2 (T=3000,D=2500)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| ES1 G1 k=0.3 OR30 | 29.0% | 14.3% | 5.0% | 36.3% | 38.9% | 448 (paid 25%) | -20 | +12 |
| ES1 G1 k=0.5 OR30 | 17.3% | 8.2% | 2.3% | 26.0% | 32.7% | 101 (paid 7%) | -133 | -124 |
| ES1 ORB30 unconditional | 39.8% | 20.3% | 10.6% | 40.5% | 40.6% | 725 (paid 20%) | +138 | +144 |
| ES1 ORB15 unconditional | 34.5% | 15.4% | 10.7% | 34.6% | 34.7% | 648 (paid 16%) | +74 | +74 |

## 50K EOD-trail T/D=1.2

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| ES1 G1 k=0.3 OR30 | 31.4% | 16.6% | 6.1% | 41.0% | 44.7% | 448 (paid 25%) | +21 | +64 |
| ES1 G1 k=0.5 OR30 | 18.2% | 9.0% | 2.6% | 28.5% | 37.3% | 101 (paid 7%) | -102 | -91 |
| ES1 ORB30 unconditional | 43.9% | 26.0% | 14.5% | 44.9% | 44.9% | 725 (paid 20%) | +198 | +206 |
| ES1 ORB15 unconditional | 37.9% | 20.4% | 14.8% | 38.1% | 38.1% | 648 (paid 16%) | +126 | +127 |
ESDONE
