"""Sensitivity on the audit's v4 first-cycle engine: account geometry x cost, HOLD exit, beta=1, NQ."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "research")
from orb_engine import load_sessions, build_bank, block_indices
from first_cycle import simulate_cycle
from run_validated_analysis import subset
days, m = load_sessions("NQ1")
rows = []
for cost in [3.22, 1.50]:
    eb = build_bank(days, m, {"trend": False, "flat": 900}, rt_cost=cost)
    fb = build_bank(days, m, {"trend": True}, rt_cost=cost)
    for period, mask in [("all", np.ones(len(m), bool)), ("recent", m.index >= "2025-01-01")]:
        e = subset(eb, mask); f = subset(fb, mask)
        idx = block_indices(len(e["risk"]), 250, 4000, 20, 20260915)
        for geo, kw in [("150K T/D=2.0 (D4500,T9000, cap 0.55T)", dict(drawdown=4500., target=9000., daily_gain_cap=4950., risk=450.)),
                        ("50K-like T/D=1.5 (D2000,T3000, cap 0.55T)", dict(drawdown=2000., target=3000., daily_gain_cap=1650., risk=200., payout_cap=2000.)),
                        ("150K T/D=1.5 (D4500,T6750, cap 0.55T)", dict(drawdown=4500., target=6750., daily_gain_cap=3700., risk=450.))]:
            r = simulate_cycle(e, f, idx, beta=1.0, fee=199, activation=149, **kw)
            x = r[:, 3] * 5 - 14.5 * 12
            rows.append(dict(cost=cost, period=period, geometry=geo, p_pass=r[:, 0].mean(), p_payout=(r[:, 6] > 0).mean(),
                             EV_five=x.mean(), median=np.median(x), p95=np.quantile(x, .95)))
df = pd.DataFrame(rows)
print(df.to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
