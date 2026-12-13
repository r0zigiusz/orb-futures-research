# Fast-pass engine: P(pass within k days), 1 trade/day, empirical G1/ORB paths (BE@1R, hold), proxies 2005–2020

| Strategy | P(signal/day) | E (R) | WR | P(MFE≥1R) | P(MFE≥2R) | P(MFE≥3R) |
|---|---|---|---|---|---|---|
| NAS G1 k=0.3 OR30 | 25% | +0.200 | 45% | 44% | 17% | 6% |
| NAS G1 k=0.5 OR30 | 11% | +0.191 | 45% | 44% | 16% | 5% |
| NAS ORB30 unconditional | 66% | +0.037 | 39% | 39% | 14% | 5% |
| NAS ORB15 unconditional | 74% | +0.029 | 30% | 46% | 21% | 10% |
| SPX G1 k=0.5 OR30 | 15% | +0.174 | 41% | 49% | 17% | 8% |
| SPX ORB30 unconditional | 69% | -0.039 | 33% | 43% | 16% | 6% |

## 50K EOD-trail T/D=1.5 (T=3000,D=2000)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NAS G1 k=0.3 OR30 | 24.6% | 13.3% | 4.3% | 35.8% | 42.8% | 1,814 (paid 62%) | +327 | +530 |
| NAS G1 k=0.5 OR30 | 12.5% | 7.4% | 2.1% | 22.0% | 34.1% | 489 (paid 32%) | -59 | -12 |
| NAS ORB30 unconditional | 35.3% | 21.9% | 9.6% | 37.7% | 37.9% | 1,082 (paid 32%) | +262 | +287 |
| NAS ORB15 unconditional | 38.8% | 25.5% | 14.3% | 39.7% | 39.8% | 1,056 (paid 25%) | +290 | +299 |
| SPX G1 k=0.5 OR30 | 16.3% | 8.8% | 4.1% | 27.0% | 38.0% | 688 (paid 29%) | -8 | +66 |
| SPX ORB30 unconditional | 36.6% | 20.8% | 11.9% | 37.9% | 38.0% | 502 (paid 17%) | +63 | +70 |

## 50K intraday-trail T/D=1.2 (T=3000,D=2500)

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NAS G1 k=0.3 OR30 | 28.9% | 16.1% | 6.0% | 38.7% | 43.6% | 2,287 (paid 62%) | +512 | +735 |
| NAS G1 k=0.5 OR30 | 16.2% | 9.3% | 3.6% | 26.6% | 37.6% | 612 (paid 34%) | -51 | +13 |
| NAS ORB30 unconditional | 36.2% | 19.7% | 10.2% | 37.6% | 37.8% | 1,353 (paid 32%) | +340 | +359 |
| NAS ORB15 unconditional | 40.2% | 21.5% | 14.2% | 40.6% | 40.7% | 1,318 (paid 25%) | +380 | +385 |
| SPX G1 k=0.5 OR30 | 19.5% | 10.2% | 4.9% | 30.0% | 38.7% | 865 (paid 30%) | +19 | +109 |
| SPX ORB30 unconditional | 38.6% | 18.7% | 11.2% | 39.3% | 39.4% | 624 (paid 17%) | +91 | +95 |

## 50K EOD-trail T/D=1.2

| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |
|---|---|---|---|---|---|---|---|---|
| NAS G1 k=0.3 OR30 | 30.8% | 18.0% | 7.1% | 42.7% | 49.1% | 2,287 (paid 62%) | +584 | +857 |
| NAS G1 k=0.5 OR30 | 16.7% | 9.8% | 3.9% | 28.3% | 41.6% | 612 (paid 34%) | -18 | +53 |
| NAS ORB30 unconditional | 41.2% | 25.9% | 13.7% | 43.1% | 43.3% | 1,353 (paid 32%) | +438 | +464 |
| NAS ORB15 unconditional | 44.4% | 27.9% | 19.1% | 45.0% | 45.3% | 1,318 (paid 25%) | +465 | +473 |
| SPX G1 k=0.5 OR30 | 20.5% | 11.1% | 5.4% | 32.8% | 44.3% | 865 (paid 30%) | +57 | +163 |
| SPX ORB30 unconditional | 43.1% | 24.4% | 15.1% | 44.0% | 44.1% | 624 (paid 17%) | +149 | +155 |
