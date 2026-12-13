"""ML day-filter (OOS walk-forward, top tercile of p̂ for the +1R label) pushed through the audit's
first-cycle prop engine. Years >= 2023 only (first OOS year). Same block indices for filtered and
unfiltered runs, so the comparison is paired."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "research")
import ml_feasibility as mf
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from orb_engine import load_sessions, build_bank, block_indices
from first_cycle import simulate_cycle
from run_validated_analysis import subset

X, y, r, yrs = mf.dataset(1.0)
p, m = mf.walk_forward(X, y, r, yrs, lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=500)))
q = np.nanquantile(p[m], 2 / 3)
dates = np.array(mf.DATES)
sel_dates = set(dates[m & (p >= q)])
oos_dates = set(dates[m])
print(f"OOS sessions with a break: {len(oos_dates)}, selected by ML (top tercile): {len(sel_dates)}")

days, meta = load_sessions("NQ1")
mask = (meta.index >= "2023-01-01")
def apply_filter(bank, keep):
    b = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in bank.items()}
    for i, d in enumerate(meta.index):
        if d not in keep:
            b["lengths"][i] = 0; b["risk"][i] = 0.0; b["pnl"][i, :] = 0.0; b["jumps"][i, :] = False
    return b

rows = []
for cost in [3.22]:
    eb = build_bank(days, meta, {"trend": False, "flat": 900}, rt_cost=cost)
    banks = {"HOLD": build_bank(days, meta, {"trend": True}, rt_cost=cost),
             "TP1": build_bank(days, meta, {"trend": True, "tp": 1}, rt_cost=cost)}
    for filt, keep in [("no filter", None), ("ML top-tercile", sel_dates)]:
        e = subset(eb if keep is None else apply_filter(eb, keep), mask)
        idx = block_indices(len(e["risk"]), 250, 4000, 20, 20260915)
        for name, bank in banks.items():
            f = subset(bank if keep is None else apply_filter(bank, keep), mask)
            tr = f["risk"] > 0
            for geo, kw in [("150K T/D 2.0", dict(drawdown=4500., target=9000., daily_gain_cap=4950., risk=450.)),
                            ("150K T/D 1.5", dict(drawdown=4500., target=6750., daily_gain_cap=3700., risk=450.))]:
                res = simulate_cycle(e, f, idx, beta=1.0, fee=199, activation=149, **kw)
                x = res[:, 3] * 5 - 14.5 * 12
                rows.append(dict(filter=filt, funded=name, geometry=geo, funded_trades=int(tr.sum()),
                                 p_pass=res[:, 0].mean(), p_payout=(res[:, 6] > 0).mean(),
                                 EV_five=x.mean(), median=np.median(x), p95=np.quantile(x, .95)))
df = pd.DataFrame(rows)
print(df.to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
print("\n# Funded-only (start_funded=True, no evaluation cost): value of the ML filter on an already funded account")
rows2 = []
eb = build_bank(days, meta, {"trend": False, "flat": 900}, rt_cost=3.22)
for filt, keep in [("no filter", None), ("ML top-tercile", sel_dates)]:
    e = subset(eb if keep is None else apply_filter(eb, keep), mask)
    idx = block_indices(len(e["risk"]), 250, 4000, 20, 20260915)
    for name in ["HOLD", "TP1"]:
        bank = build_bank(days, meta, {"trend": True} if name == "HOLD" else {"trend": True, "tp": 1}, rt_cost=3.22)
        f = subset(bank if keep is None else apply_filter(bank, keep), mask)
        res = simulate_cycle(e, f, idx, beta=1.0, fee=199, activation=149, drawdown=4500., target=9000.,
                             daily_gain_cap=4950., risk=450., start_funded=True)
        x = res[:, 3] * 5
        rows2.append(dict(filter=filt, funded=name, p_payout=(res[:, 6] > 0).mean(), EV_five=x.mean(),
                          median=np.median(x), p05=np.quantile(x, .05), p95=np.quantile(x, .95)))
print(pd.DataFrame(rows2).to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
