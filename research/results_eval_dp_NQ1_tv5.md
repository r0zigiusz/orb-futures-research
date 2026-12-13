# Fast-pass engine: P(pass within k days), 1 trade/day, empirical G1/ORB paths (BE@1R, hold) — NQ1_tv5

| Strategy | P(signal/day) | E (R) | WR | P(MFE≥1R) | P(MFE≥2R) | P(MFE≥3R) |
|---|---|---|---|---|---|---|
| NQ1 G1 k=0.3 OR30 | 27% | +0.103 | 46% | 36% | 10% | 3% |
| NQ1 G1 k=0.5 OR30 | 15% | +0.098 | 47% | 35% | 9% | 2% |
| NQ1 ORB30 unconditional | 64% | +0.089 | 44% | 38% | 10% | 3% |
| NQ1 ORB15 unconditional | 73% | +0.110 | 33% | 48% | 19% | 8% |

## 50K EOD-trail T/D=1.5 (T=3000,D=2000)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NQ1 G1 k=0.3 OR30 | 22.2% | 13.8% | 3.9% | 33.4% | 40.4% | 958 (paid 44%) | +92 | +200 |
| NQ1 G1 k=0.5 OR30 | 13.0% | 6.6% | 1.5% | 22.8% | 34.6% | 313 (paid 24%) | -79 | -49 |
| NQ1 ORB30 unconditional | 38.3% | 25.7% | 10.6% | 42.8% | 45.3% | 1,977 (paid 48%) | +637 | +727 |
| NQ1 ORB15 unconditional | 37.3% | 25.2% | 14.6% | 39.8% | 41.9% | 2,600 (paid 45%) | +850 | +916 |

## 50K intraday-trail T/D=1.2 (T=3000,D=2500)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NQ1 G1 k=0.3 OR30 | 26.6% | 14.5% | 4.7% | 36.2% | 41.2% | 1,202 (paid 45%) | +170 | +285 |
| NQ1 G1 k=0.5 OR30 | 16.6% | 7.9% | 1.9% | 26.5% | 36.5% | 394 (paid 25%) | -85 | -45 |
| NQ1 ORB30 unconditional | 38.8% | 24.6% | 12.1% | 41.5% | 44.7% | 2,472 (paid 48%) | +809 | +875 |
| NQ1 ORB15 unconditional | 40.1% | 21.6% | 14.0% | 40.7% | 41.0% | 3,255 (paid 46%) | +1,156 | +1,175 |

## 50K EOD-trail T/D=1.2

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NQ1 G1 k=0.3 OR30 | 28.8% | 16.5% | 5.6% | 40.8% | 47.1% | 1,202 (paid 45%) | +226 | +370 |
| NQ1 G1 k=0.5 OR30 | 17.5% | 8.6% | 2.2% | 29.4% | 42.2% | 394 (paid 25%) | -51 | -4 |
| NQ1 ORB30 unconditional | 45.3% | 31.1% | 15.7% | 49.1% | 52.6% | 2,472 (paid 48%) | +1,000 | +1,094 |
| NQ1 ORB15 unconditional | 45.3% | 29.1% | 19.2% | 47.1% | 49.1% | 3,255 (paid 46%) | +1,356 | +1,414 |
DPDONE
