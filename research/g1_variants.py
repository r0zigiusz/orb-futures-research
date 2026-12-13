"""G1 variants: gap threshold x OR length x exit, for signal frequency vs quality; per-year and RV-tercile split."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "research")
from pretests import prep, COST
from exit_study import signals_G1, replay

EXIT = dict(stop_mult=1.0, be=1.0, t_exit=959)   # chosen: BE @+1R, hold to close
rows = ["| instrument | OR | gap k | n | n/yr | E net (R) | WR | σ | E/σ | years>0 |", "|---|---|---|---|---|---|---|---|---|---|"]
yearly = {}
NAMES = sys.argv[1:] or ["SPX500_USD", "NAS100_USD"]
for name in NAMES:
    df, rth, D = prep(name); cost = COST[name]
    nyears = D.year.nunique()
    for orlen in [15, 30]:
        for k in [0.0, 0.3, 0.4, 0.5, 0.7]:
            sig, days = signals_G1(rth, D, orlen=orlen, gap_k=k)
            pnl, hold = replay(sig, days, EXIT, cost)
            R = pnl / sig.R.values[:len(pnl)]
            yrs = pd.to_datetime(sig.date).dt.year.values[:len(pnl)]
            yy = pd.Series(R).groupby(yrs).sum()
            rows.append(f"| {name[:3]} | {orlen} | {k} | {len(R)} | {len(R)/nyears:.0f} | {R.mean():+.3f} | {(R>0).mean():.0%} | {R.std():.2f} | {R.mean()/R.std():+.3f} | {(yy>0).sum()}/{len(yy)} |")
            if orlen == 30 and k == 0.5:
                yearly[name[:3]] = yy
                terc = D.rv_terc.reindex(sig.date.values[:len(pnl)]).values
                for tc in [0, 1, 2]:
                    m = terc == tc
                    rows.append(f"| {name[:3]} |  ↳ RV tercile {tc} | 0.5 | {m.sum()} | | {R[m].mean():+.3f} | {(R[m]>0).mean():.0%} | {R[m].std():.2f} | {R[m].mean()/R[m].std():+.3f} | |")
print("\n".join(rows))
print("\n### G1 (OR30, k=0.5, BE@1R, hold) — yearly sum of R per instrument and combined\n")
Y = pd.DataFrame(yearly).fillna(0); cols = list(Y.columns); Y["both"] = Y[cols].sum(axis=1)
print("| year | " + " | ".join(f"{c} (R)" for c in cols) + " | combined (R) |\n|---|" + "---|" * (len(cols) + 1))
for y, r in Y.iterrows():
    print(f"| {y} | " + " | ".join(f"{r[c]:+.1f}" for c in cols) + f" | {r['both']:+.1f} |")
print("\nTotal: " + ", ".join(f"{c} {Y[c].sum():+.1f}R" for c in cols) + f", combined {Y['both'].sum():+.1f}R over {len(Y)} years; worst year combined {Y['both'].min():+.1f}R")
