"""
FAST-PASS evaluation engine: dynamic programming for the bet size that maximises
P(pass within k trading days) with ONE trade per day, using EMPIRICAL per-signal paths
(MFE before stop, final P&L under BE@1R + hold-to-close) from the 1-min proxies.

State: (equity e, high-water mark h) on a grid in units of D (drawdown). Day loop k..1.
Actions: size s = fraction of the current cushion c = e - (h - D)  [bold play = 1.0],
         exit mode: 'hold' (empirical final P&L) or 'pass-target' (take profit exactly at
         the level that passes, if MFE reaches it; else empirical hold outcome).
Pass: e >= T at end of day.  Fail: e <= h - D (stop-loss with s >= c; or for intraday
trailing, the HWM rises with unrealised MFE during the day and the floor catches the giveback).

Usage: python research/eval_dp.py
"""
from __future__ import annotations
import sys, numpy as np, pandas as pd
sys.path.insert(0, "research")
from pretests import prep, COST
from exit_study import signals_G1


def replay_paths(sig, days, cost, be=1.0, stop_mult=1.0, t_exit=959):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


def dp_pass_prob(pnl, mfe, p_signal, k_days, T_over_D, trail="eod", sizes=(0.25, 0.5, 0.75, 1.0),
                 grid=0.02, exit_modes=("hold", "pass-target"), max_e=None):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


def funded_value(pnl, p_signal, D_usd=2000, R_usd=333, horizon=250, n_sims=4000, seed=1,
                 pay_every=5, pay_min=500, buffer=100, split=0.9, cons=0.4):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


def main(names=None):
    firms = {"50K EOD-trail T/D=1.5 (T=3000,D=2000)": dict(T_over_D=1.5, trail="eod", D=2000, fee=120),
             "50K intraday-trail T/D=1.2 (T=3000,D=2500)": dict(T_over_D=1.2, trail="intraday", D=2500, fee=150),
             "50K EOD-trail T/D=1.2": dict(T_over_D=1.2, trail="eod", D=2500, fee=120)}
    strategies = []
    full = [("G1 k=0.3 OR30", 30, 0.3), ("G1 k=0.5 OR30", 30, 0.5), ("ORB30 unconditional", 30, 0.0), ("ORB15 unconditional", 15, 0.0)]
    plan = [("NAS100_USD", full), ("SPX500_USD", [("G1 k=0.5 OR30", 30, 0.5), ("ORB30 unconditional", 30, 0.0)])] if not names else [(n, full) for n in names]
    for name, cfgs in plan:
        df, rth, D = prep(name); cost = COST[name]
        for lab, orlen, k in cfgs:
            sig, days = signals_G1(rth, D, orlen=orlen, gap_k=k)
            pnl, mfe = replay_paths(sig, days, cost)
            p_sig = len(sig) / len(D)
            strategies.append((f"{name[:3]} {lab}", pnl, mfe, p_sig))
    print(f"# Fast-pass engine: P(pass within k days), 1 trade/day, empirical G1/ORB paths (BE@1R, hold) — {', '.join(n for n, _ in plan)}\n")
    print("| Strategy | P(signal/day) | E (R) | WR | P(MFE≥1R) | P(MFE≥2R) | P(MFE≥3R) |\n|---|---|---|---|---|---|---|")
    for lab, pnl, mfe, p in strategies:
        print(f"| {lab} | {p:.0%} | {pnl.mean():+.3f} | {(pnl>0).mean():.0%} | {(mfe>=1).mean():.0%} | {(mfe>=2).mean():.0%} | {(mfe>=3).mean():.0%} |")
    for fname, f in firms.items():
        print(f"\n## {fname}\n")
        print("| Strategy | k=5d: P(pass) bold-DP | k=5d: fixed 1.0c hold | k=5d: fixed 0.5c hold | k=10d: DP | k=20d: DP | V_funded 12m ($, R=D/6) | EV/attempt k=5 ($) | EV k=10 |\n|---|---|---|---|---|---|---|---|---|")
        for lab, pnl, mfe, p in strategies:
            r5, *_ = dp_pass_prob(pnl, mfe, p, 5, f["T_over_D"], f["trail"])
            r5b, *_ = dp_pass_prob(pnl, mfe, p, 5, f["T_over_D"], f["trail"], sizes=(1.0,), exit_modes=("hold",))
            r5h, *_ = dp_pass_prob(pnl, mfe, p, 5, f["T_over_D"], f["trail"], sizes=(0.5,), exit_modes=("hold",))
            r10, *_ = dp_pass_prob(pnl, mfe, p, 10, f["T_over_D"], f["trail"])
            r20, *_ = dp_pass_prob(pnl, mfe, p, 20, f["T_over_D"], f["trail"])
            vf, ppaid, surv = funded_value(pnl, p, D_usd=f["D"], R_usd=f["D"] / 6)
            print(f"| {lab} | {r5:.1%} | {r5b:.1%} | {r5h:.1%} | {r10:.1%} | {r20:.1%} | {vf:,.0f} (paid {ppaid:.0%}) | {r5*vf - f['fee']:+,.0f} | {r10*vf - f['fee']:+,.0f} |")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
