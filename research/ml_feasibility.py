"""
ML feasibility check: do features known at 10:00 ET predict whether an ORB30 break on NQ reaches
+1R (or +0.5R) before -1R by 15:55?  Walk-forward by calendar year, no tuning, two simple models,
a shuffled-label placebo, and the economic value of a probability threshold.
"""
from __future__ import annotations
import sys, numpy as np, pandas as pd
sys.path.insert(0, "research")
from pretests import prep, COST
from orb_variants import trades
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, brier_score_loss

name = sys.argv[1] if len(sys.argv) > 1 else "NQ1_tv5"
df, rth, D = prep(name)
cost = COST[name]
rng = np.random.default_rng(0)
DATES = []          # calendar dates of the rows returned by dataset(), filled on each call

def dataset(tp):
    t = trades(rth, D, or_min=30, tp_r=tp, t_exit=955, last_entry=870, cost=cost)
    t = t[t.hold > 0].copy()                          # drop both-sides-in-one-bar artefacts
    X = pd.DataFrame(index=t.date.values)
    X["gap_atr"] = ((D.open - D.prev_close) / D.atr).reindex(X.index).values * t.side.values   # signed in trade direction
    X["or_atr"] = (t.R.values / D.atr.reindex(X.index).values)
    X["relvol"] = D.relvol.reindex(X.index).values
    X["prev_range_atr"] = (D.range.shift(1) / D.atr).reindex(X.index).values
    X["trend"] = (np.sign(D.prev_close - D.ma20).reindex(X.index).values * t.side.values)
    X["rv20"] = D.rv20.reindex(X.index).values
    X["on_range_atr"] = ((D.on_high - D.on_low) / D.atr).reindex(X.index).values
    X["t_entry"] = t.t_entry.values
    X["dow"] = pd.to_datetime(X.index).dayofweek
    X["side"] = t.side.values
    y = (t.exit.values == "tp").astype(int)
    r = t.r_pnl.values
    yrs = pd.to_datetime(X.index).year
    ok = X.notna().all(axis=1).values
    DATES.clear(); DATES.extend(str(d)[:10] for d in X.index[ok])
    return X[ok].reset_index(drop=True), y[ok], r[ok], yrs[ok]

def walk_forward(X, y, r, yrs, model_fn, placebo=False):
    p_all = np.full(len(y), np.nan)
    yy = y.copy()
    for Y in sorted(set(yrs))[1:]:
        tr, te = yrs < Y, yrs == Y
        if tr.sum() < 150 or te.sum() < 30:
            continue
        ytr = rng.permutation(yy[tr]) if placebo else yy[tr]
        m = model_fn(); m.fit(X[tr], ytr)
        p_all[te] = m.predict_proba(X[te])[:, 1]
    m = ~np.isnan(p_all)
    return p_all, m

def report(tp):
    X, y, r, yrs = dataset(tp)
    be = (1 + cost / 124) / (1 + tp)                  # break-even hit rate for tp vs 1R
    print(f"\n## TP = {tp}R  —  n = {len(y)}, base rate P(tp before stop) = {y.mean():.1%}, break-even ≈ {be:.1%}, "
          f"unconditional E = {r.mean():+.4f}R\n")
    print("| model | OOS n | AUC | Brier | AUC placebo | E(all) | E(p̂ > base) / n | E(p̂ > base+5pp) / n | E(top tercile) / n |")
    print("|---|---|---|---|---|---|---|---|---|")
    models = {"logistic (L2)": lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=500)),
              "HGB depth-2": lambda: HistGradientBoostingClassifier(max_depth=2, max_iter=60, learning_rate=0.05, l2_regularization=1.0, min_samples_leaf=40)}
    for lab, fn in models.items():
        p, m = walk_forward(X, y, r, yrs, fn)
        pp, _ = walk_forward(X, y, r, yrs, fn, placebo=True)
        auc = roc_auc_score(y[m], p[m]); auc_p = roc_auc_score(y[m], pp[m]); bs = brier_score_loss(y[m], p[m])
        base = y[m].mean()
        sel1 = m & (p > base); sel2 = m & (p > base + 0.05)
        q = np.nanquantile(p[m], 2 / 3); sel3 = m & (p >= q)
        f = lambda s: f"{r[s].mean():+.3f} / {s.sum()}" if s.sum() else "—"
        print(f"| {lab} | {m.sum()} | {auc:.3f} | {bs:.3f} | {auc_p:.3f} | {r[m].mean():+.3f} | {f(sel1)} | {f(sel2)} | {f(sel3)} |")
    # per-year OOS for logistic top-tercile
    p, m = walk_forward(X, y, r, yrs, models["logistic (L2)"])
    print("\nper-year OOS (logistic, trade if p̂ ≥ top tercile): " + ", ".join(
        f"{Y}: {r[(yrs==Y)&m&(p>=np.nanquantile(p[m],2/3))].mean():+.3f} (n={((yrs==Y)&m&(p>=np.nanquantile(p[m],2/3))).sum()})"
        for Y in sorted(set(yrs[m]))))
    # feature importance proxy: univariate AUC
    print("\nunivariate AUC per feature (full sample, descriptive): " + ", ".join(
        f"{c}={max(roc_auc_score(y, X[c]), 1-roc_auc_score(y, X[c])):.3f}" for c in X.columns))

if __name__ == "__main__":
    for tp in [1.0, 0.5]:
        report(tp)
