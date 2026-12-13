"""
Exit-rule / position-management study on REAL signals (G1 gap-and-go ORB, G2 opening-drive
continuation) using the 1-min proxies from data_loader.  For each signal we replay the day's
1-min bars under many exit rules and report E (pts and R), WR, sigma, E/sigma, holding time,
plus the mean signed path after entry (drift profile) and a bootstrap P(pass) for a 50K-like
evaluation (EOD trailing D=8R, T=12R, 3 trades/day) via mc_risk_engine.eval_sim.

Usage: python research/exit_study.py SPX500_USD
"""
from __future__ import annotations
import sys
import numpy as np, pandas as pd
sys.path.insert(0, "research")
import pretests
from pretests import prep, COST
from mc_risk_engine import eval_sim


def signals_G1(rth, D, orlen=30, gap_k=0.5, last_entry=870):
    days = {d: g for d, g in rth.groupby("date")}
    out = []
    for d, row in D.iterrows():
        if d not in days or np.isnan(row.atr):
            continue
        gap = (row.open - row.prev_close) / row.atr
        if abs(gap) < gap_k:
            continue
        seg = days[d]
        o = seg[seg.minute_of_day < 570 + orlen]
        if len(o) < 0.6 * orlen / pretests.BAR:
            continue
        orh, orl = o.high.max(), o.low.min(); w = orh - orl
        if w <= 0 or w > row.atr:
            continue
        side = 1 if gap > 0 else -1
        after = seg[(seg.minute_of_day >= 570 + orlen) & (seg.minute_of_day <= last_entry)]
        hit = np.where(after.high.values > orh)[0] if side > 0 else np.where(after.low.values < orl)[0]
        if len(hit) == 0:
            continue
        i = hit[0]
        entry = orh if side > 0 else orl
        R = min(w, row.atr)
        out.append(dict(date=d, side=side, entry=entry, R=R, t_entry=after.minute_of_day.values[i], atr=row.atr))
    return pd.DataFrame(out), days


def signals_G2(rth, D, k=0.4, stop_atr=0.5):
    days = {d: g for d, g in rth.groupby("date")}
    out = []
    for d, row in D.iterrows():
        if d not in days or np.isnan(row.atr) or np.isnan(row.p1000):
            continue
        m = (row.p1000 - row.prev_close) / row.atr
        if abs(m) < k:
            continue
        side = 1 if m > 0 else -1
        out.append(dict(date=d, side=side, entry=row.p1000, R=stop_atr * row.atr, t_entry=600, atr=row.atr))
    return pd.DataFrame(out), days


def replay(sig, days, rule, cost):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


RULES = {
    "stop 1R, time exit 15:59":              dict(stop_mult=1.0, t_exit=959),
    "stop 1R, time exit 15:30":              dict(stop_mult=1.0, t_exit=930),
    "stop 1R, time exit 14:00":              dict(stop_mult=1.0, t_exit=840),
    "stop 1R, time exit 12:00":              dict(stop_mult=1.0, t_exit=720),
    "stop 1R, target 1R":                    dict(stop_mult=1.0, target=1.0, t_exit=959),
    "stop 1R, target 2R":                    dict(stop_mult=1.0, target=2.0, t_exit=959),
    "stop 1R, target 3R":                    dict(stop_mult=1.0, target=3.0, t_exit=959),
    "stop 1R, BE @+0.5R, time 15:59":        dict(stop_mult=1.0, be=0.5, t_exit=959),
    "stop 1R, BE @+1R, time 15:59":          dict(stop_mult=1.0, be=1.0, t_exit=959),
    "stop 1R, trail 0.5R":                   dict(stop_mult=1.0, trail=0.5, t_exit=959),
    "stop 1R, trail 1R":                     dict(stop_mult=1.0, trail=1.0, t_exit=959),
    "stop 1R, trail 1.5R":                   dict(stop_mult=1.0, trail=1.5, t_exit=959),
    "stop 1R, trail 2R":                     dict(stop_mult=1.0, trail=2.0, t_exit=959),
    "stop 1R, scale-out ½ @+1R + BE, rest time": dict(stop_mult=1.0, scale_out=1.0, t_exit=959),
    "stop 1R, scale-out ½ @+1R + BE, rest trail 1R": dict(stop_mult=1.0, scale_out=1.0, trail=1.0, t_exit=959),
    "stop 1R, scale-out ½ @+2R, rest trail 1.5R": dict(stop_mult=1.0, scale_out=2.0, trail=1.5, t_exit=959),
    "stop 0.5R (tight), time 15:59":         dict(stop_mult=0.5, t_exit=959),
    "stop 2R (wide), time 15:59":            dict(stop_mult=2.0, t_exit=959),
    "stop 2R, BE @+1R, trail 1.5R":          dict(stop_mult=2.0, be=1.0, trail=1.5, t_exit=959),
}


def drift_profile(sig, days, cost):
    """Mean signed path after entry in R units at fixed offsets, plus MFE/MAE."""
    offs = [5, 15, 30, 60, 90, 120, 180, 240, 300, 360]
    acc = {o: [] for o in offs}; mfe_l, mae_l = [], []
    for s in sig.itertuples():
        seg = days[s.date]
        bars = seg[seg.minute_of_day > s.t_entry]
        if len(bars) == 0: continue
        for o in offs:
            b = bars[bars.minute_of_day <= s.t_entry + o]
            if len(b): acc[o].append(s.side * (b.close.values[-1] - s.entry) / s.R)
        mfe_l.append((s.side * (bars.high.values - s.entry)).max() / s.R)
        mae_l.append((s.side * (bars.low.values - s.entry)).min() / s.R)
    line = " | ".join(f"{np.mean(acc[o]):+.3f}" for o in offs)
    return f"| {' | '.join(str(o) for o in offs)} |\n|{'---|'*len(offs)}\n| {line} |\n\nMean MFE {np.mean(mfe_l):+.2f}R, mean MAE {np.mean(mae_l):+.2f}R; P(MFE ≥ 1R) = {(np.array(mfe_l) >= 1).mean():.0%}, P(MFE ≥ 2R) = {(np.array(mfe_l) >= 2).mean():.0%}, P(MAE ≤ −1R) = {(np.array(mae_l) <= -1).mean():.0%}"


def run(name, bar=None):
    df, rth, D = prep(name, bar)
    cost = COST[name]
    rng = np.random.default_rng(3)
    out = [f"# Exit-rule study on real signals — {name} ({pretests.BAR}-min bars, net of {cost} pts RT)\n"]
    for label, (sig, days) in {"G1 gap-and-go ORB 30-min (|gap|>0.5·ATR)": signals_G1(rth, D),
                               "ORB30 unconditional (first break either side)": signals_G1(rth, D, orlen=30, gap_k=0.0),
                               "G2 opening-drive continuation (|m10|>0.4·ATR, R=0.5·ATR)": signals_G2(rth, D)}.items():
        out.append(f"\n## {label}: {len(sig)} signals, mean R = {sig.R.mean():.2f} pts\n")
        out.append("### Drift profile after entry (mean signed path, R units, minutes after entry)\n")
        out.append(drift_profile(sig, days, cost))
        out.append("\n### Exit rules\n")
        out.append("| Rule | n | E net (pts) | E net (R) | WR | σ (R) | E/σ | mean hold (min) | P(pass) EOD-trail 8R/12R, 3/day | years>0 |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        years = pd.to_datetime(sig.date).dt.year.values
        for rn, rule in RULES.items():
            pnl, hold = replay(sig, days, rule, cost)
            pnlR = pnl / sig.R.values[:len(pnl)]
            yy = pd.Series(pnlR).groupby(years[:len(pnl)]).mean()
            ev = eval_sim(pnlR, rng, n_sims=5000)
            out.append(f"| {rn} | {len(pnl)} | {pnl.mean():+.3f} | {pnlR.mean():+.3f} | {(pnl > 0).mean():.0%} | {pnlR.std():.2f} | {pnlR.mean()/pnlR.std():+.3f} | {hold.mean():.0f} | {ev['p_pass']:.0%} | {(yy > 0).sum()}/{len(yy)} |")
    print("\n".join(out))


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
