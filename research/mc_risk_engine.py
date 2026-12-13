"""
Risk-management engine study (Monte Carlo).

Two questions, both in R units (R = initial stop distance = $ risk per unit):

PART A — trade-level exit rules.
  Given the SAME underlying signal quality (drift profile), how do exit rules
  (fixed target, breakeven, trailing, scale-out, scale-in, time exit) change
  expectancy E, win rate, payoff, sigma, E/sigma and — via a bootstrap into the
  evaluation simulator — P(pass)?
  Drift profiles:
    constant   : drift spread evenly over the holding window (generic edge)
    frontload  : drift decays exponentially (mean-reversion-like: edge realised early)
    mixture    : with prob q the trade is a "trend" trade with large drift, else pure
                 noise (breakout-like: fat right tail, most trades are noise)
    zero       : no edge (control — all rules must give E = -cost)
  Optional-stopping check: for 'constant' drift, E of any rule ≈ drift × E[holding]
  minus costs; rules only reshape WR vs payoff. For 'frontload' and 'mixture' the
  rules matter.

PART B — account-level sizing during the evaluation.
  Fixed trade distribution (WR 60 %, payoff 0.8, E ≈ +0.1R net), 3 trades/day,
  50K-like geometry (EOD-trailing D = 8R, T = 12R), with and without a 30-day
  deadline. Rules: fixed size, half-size-until-buffer, cut-after-losing-day,
  size ∝ cushion to barrier (Browne/Kelly-like), bold 2x, anti-martingale.

Run:  python research/mc_risk_engine.py --markdown
"""
from __future__ import annotations

import argparse
import numpy as np

COST = 0.12   # round-trip cost per unit, in R (ES: 2.4 ticks / 20-tick stop)
H = 120       # steps per trade (e.g. minutes)
NOISE = 1.5   # total path sigma over H steps, in R (noise of 1.5 stops per trade)


# --------------------------------------------------------------------------
# PART A
# --------------------------------------------------------------------------
def make_paths(n: int, profile: str, edge: float, rng, q: float = 0.3):
    """Return (n, H+1) cumulative price paths relative to entry, in R."""
    s = NOISE / np.sqrt(H)
    noise = rng.standard_normal((n, H)) * s
    if profile == "zero":
        drift = np.zeros((n, H))
    elif profile == "constant":
        drift = np.full((n, H), edge / H)
    elif profile == "frontload":
        k = np.arange(H)
        w = np.exp(-k / (H / 4))
        w = w / w.sum() * edge
        drift = np.tile(w, (n, 1))
    elif profile == "mixture":
        is_trend = rng.random(n) < q
        per = np.where(is_trend, edge / q / H, 0.0)  # unconditional mean = edge
        drift = np.repeat(per[:, None], H, axis=1)
    else:
        raise ValueError(profile)
    steps = drift + noise
    paths = np.concatenate([np.zeros((n, 1)), np.cumsum(steps, axis=1)], axis=1)
    return paths


def run_rule(paths: np.ndarray, rule: dict):
    """
    Simulate one exit rule on all paths. Returns pnl per trade (net, in R,
    normalised per 1 unit of *initial* risk) and holding time.
    rule keys:
      stop (float, <0), target (float or None), be (MFE level to move stop to 0, or None),
      trail (distance from MFE, or None), scale_out (level, or None) -> exit half,
      scale_in (level, or None) -> add half unit, time_exit (bool)
    """
    n, _ = paths.shape
    size = np.ones(n) * (0.5 if rule.get("scale_in") else 1.0)
    entry_avg = np.zeros(n)          # avg entry price of open size (0 for first unit)
    stop = np.full(n, rule["stop"])
    realized = np.zeros(n)
    traded_units = size.copy()       # for cost
    mfe = np.zeros(n)
    alive = np.ones(n, dtype=bool)
    exit_t = np.full(n, H)
    scaled_out = np.zeros(n, dtype=bool)
    scaled_in = np.zeros(n, dtype=bool)
    tgt = rule.get("target")
    for t in range(1, H + 1):
        p = paths[:, t]
        a = alive
        # stop hit
        hit_stop = a & (p <= stop)
        # stop = market order after the level is crossed -> fill at p (includes overshoot)
        realized[hit_stop] += size[hit_stop] * (p[hit_stop] - entry_avg[hit_stop])
        alive[hit_stop] = False
        exit_t[hit_stop] = t
        a = alive
        # target hit
        if tgt is not None:
            hit_tgt = a & (p >= tgt)
            realized[hit_tgt] += size[hit_tgt] * (tgt - entry_avg[hit_tgt])
            alive[hit_tgt] = False
            exit_t[hit_tgt] = t
            a = alive
        mfe = np.where(a, np.maximum(mfe, p), mfe)
        # scale-out half at level
        so = rule.get("scale_out")
        if so is not None:
            do = a & ~scaled_out & (p >= so)
            realized[do] += 0.5 * size[do] * (so - entry_avg[do])
            size[do] *= 0.5
            scaled_out[do] = True
            if rule.get("scale_out_be", True):
                stop[do] = np.maximum(stop[do], 0.0)
        # scale-in: add half unit at level, same stop
        si = rule.get("scale_in")
        if si is not None:
            do = a & ~scaled_in & (p >= si)
            entry_avg[do] = (size[do] * entry_avg[do] + 0.5 * p[do]) / (size[do] + 0.5)
            size[do] += 0.5
            traded_units[do] += 0.5
            scaled_in[do] = True
        # breakeven
        be = rule.get("be")
        if be is not None:
            do = a & (mfe >= be)
            stop[do] = np.maximum(stop[do], 0.0)
        # trailing
        tr = rule.get("trail")
        if tr is not None:
            do = a & (mfe - tr > stop)
            stop[do] = mfe[do] - tr
    # time exit
    p = paths[:, H]
    realized[alive] += size[alive] * (p[alive] - entry_avg[alive])
    pnl = realized - COST * traded_units
    return pnl, exit_t


RULES = {
    "A0 stop -1R, time exit":            dict(stop=-1.0, target=None),
    "A1 stop -1R, target +1R":           dict(stop=-1.0, target=1.0),
    "A2 stop -1R, target +0.5R":         dict(stop=-1.0, target=0.5),
    "A3 stop -1R, target +2R":           dict(stop=-1.0, target=2.0),
    "A4 breakeven @+0.5R, time exit":    dict(stop=-1.0, target=None, be=0.5),
    "A5 breakeven @+1R, time exit":      dict(stop=-1.0, target=None, be=1.0),
    "A6 trailing 1R":                    dict(stop=-1.0, target=None, trail=1.0),
    "A7 trailing 0.5R":                  dict(stop=-1.0, target=None, trail=0.5),
    "A8 scale-out 1/2 @+0.5R, BE, trail 1R": dict(stop=-1.0, target=None, scale_out=0.5, trail=1.0),
    "A9 scale-out 1/2 @+1R, rest target +2R": dict(stop=-1.0, target=2.0, scale_out=1.0),
    "A10 scale-in +1/2 @+0.5R, target +1R":  dict(stop=-1.0, target=1.0, scale_in=0.5),
    "A11 scale-in +1/2 @+0.5R, trail 1R":    dict(stop=-1.0, target=None, scale_in=0.5, trail=1.0),
    "A12 wide stop -2R, target +1R":     dict(stop=-2.0, target=1.0),
}


def stats(pnl: np.ndarray, exit_t: np.ndarray, max_risk: float):
    wins = pnl > 0
    return dict(
        E=pnl.mean(), WR=wins.mean(),
        avg_win=pnl[wins].mean() if wins.any() else 0.0,
        avg_loss=pnl[~wins].mean() if (~wins).any() else 0.0,
        sigma=pnl.std(), E_sigma=pnl.mean() / pnl.std(),
        hold=exit_t.mean(), worst=pnl.min(), max_risk=max_risk,
    )


# --------------------------------------------------------------------------
# Evaluation simulator (bootstrap from an empirical trade distribution)
# --------------------------------------------------------------------------
def eval_sim(pnl_pool: np.ndarray, rng, n_sims=20000, n_day=3, D=8.0, T=12.0,
             max_days=120, deadline=None, size_rule="fixed", dll=None, cons=None):
    eq = np.zeros(n_sims); hwm = np.zeros(n_sims)
    alive = np.ones(n_sims, bool); passed = np.zeros(n_sims, bool)
    pass_day = np.full(n_sims, -1); best_day = np.zeros(n_sims)
    prev_day = np.zeros(n_sims); dll_hits = np.zeros(n_sims, bool)
    for day in range(1, max_days + 1):
        day_pnl = np.zeros(n_sims)
        active = alive & ~passed
        floor = hwm - D
        cushion = eq - floor
        # --- sizing rule (multiplier on R) ---
        if size_rule == "fixed":
            m = np.ones(n_sims)
        elif size_rule == "half_until_buffer":
            m = np.where(eq >= 2.0, 1.0, 0.5)
        elif size_rule == "cut_after_loss_day":
            m = np.where(prev_day < 0, 0.5, 1.0)
        elif size_rule == "cushion":          # size ∝ cushion/D, capped [0.25, 2]
            m = np.clip(cushion / D * 1.0, 0.25, 2.0)
        elif size_rule == "cushion_conservative":
            m = np.clip(cushion / D * 0.75, 0.25, 1.5)
        elif size_rule == "bold2x":
            m = np.full(n_sims, 2.0)
        elif size_rule == "anti_martingale":
            m = np.where(prev_day > 0, 1.5, 1.0)
        else:
            raise ValueError(size_rule)
        for _ in range(n_day):
            a = active.copy()
            if dll is not None:
                a &= day_pnl > -dll
            if not a.any():
                break
            x = rng.choice(pnl_pool, size=n_sims) * m
            eq[a] += x[a]; day_pnl[a] += x[a]
            fail = a & (eq <= floor)
            alive[fail] = False; active &= alive
        if dll is not None:
            dll_hits |= (day_pnl <= -dll)
        best_day = np.where(active, np.maximum(best_day, day_pnl), best_day)
        prev_day = day_pnl
        upd = active & (eq > hwm); hwm[upd] = eq[upd]
        cand = active & (eq >= T)
        if cons is not None:
            cand &= best_day <= cons * eq
        newly = cand & ~passed
        passed[newly] = True; pass_day[newly] = day
        if deadline is not None and day >= deadline:
            break
        if not (alive & ~passed).any():
            break
    return dict(
        p_pass=passed.mean(), p_fail=(~alive).mean(),
        p_timeout=(alive & ~passed).mean(),
        med_days=float(np.median(pass_day[passed])) if passed.any() else float("nan"),
        p_pass_30d=(passed & (pass_day <= 30)).mean(),
        p_dll_hit=dll_hits.mean(),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", type=int, default=200000)
    ap.add_argument("--sims", type=int, default=20000)
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--edge", type=float, default=0.30, help="gross edge per trade over the window, in R")
    ap.add_argument("--noise", type=float, default=1.5, help="path sigma over the window, in R")
    ap.add_argument("--skip-b", action="store_true")
    args = ap.parse_args()
    global NOISE
    NOISE = args.noise
    rng = np.random.default_rng(7)

    # ---------------- PART A ----------------
    print(f"## PART A — exit rules × signal profile (gross edge per trade = +{args.edge:.2f}R over the window, noise {args.noise:.1f}R, cost 0.12R)\n")
    profiles = [("zero", 0.0), ("constant", args.edge), ("frontload", args.edge), ("mixture", args.edge)]
    for prof, edge in profiles:
        paths = make_paths(args.trades, prof, edge, rng)
        print(f"### Profile: {prof} (gross edge {edge:+.2f}R)\n")
        print("| Rule | E net (R) | WR | avg win | avg loss | σ | E/σ | hold (steps) | P(pass) EOD-trail 8R/12R, 3/day |")
        print("|---|---|---|---|---|---|---|---|---|")
        for name, rule in RULES.items():
            pnl, et = run_rule(paths, rule)
            si = rule.get("scale_in")
            max_risk = abs(rule["stop"]) if si is None else 0.5 * abs(rule["stop"]) + 0.5 * (si - rule["stop"])
            # normalise to 1R of max risk so rules are comparable per $ risked
            pnl_n = pnl / max_risk
            s = stats(pnl_n, et, max_risk)
            ev = eval_sim(pnl_n, rng, n_sims=args.sims)
            print(f"| {name} | {s['E']:+.3f} | {s['WR']:.0%} | {s['avg_win']:.2f} | {s['avg_loss']:.2f} | {s['sigma']:.2f} | {s['E_sigma']:+.3f} | {s['hold']:.0f} | {ev['p_pass']:.1%} (med {ev['med_days']:.0f} d) |")
        print()

    # ---------------- PART B ----------------
    if args.skip_b:
        return
    print("## PART B — account-level sizing rules (3 trades/day; EOD-trail D=8R, T=12R)\n")
    rules_b = ["fixed", "half_until_buffer", "cut_after_loss_day", "cushion_conservative", "cushion", "anti_martingale", "bold2x"]
    pools = [
        ("SUPERFAIR: WR 60 %, win +1.0R, loss −1R, cost 0.12R", np.where(rng.random(400000) < 0.60, 1.0, -1.0) - COST),
        ("SUBFAIR (control): WR 60 %, win +0.8R, loss −1R, cost 0.12R", np.where(rng.random(400000) < 0.60, 0.8, -1.0) - COST),
    ]
    for plabel, base in pools:
      print(f"### Pool {plabel}: E = {base.mean():+.3f}R, σ = {base.std():.2f}, E/σ = {base.mean()/base.std():+.3f}\n")
      for deadline, dll, cons, label in [(None, None, None, "no deadline, no DLL"),
                                       (30, None, None, "30-day deadline (Firm B 4.0-like)"),
                                       (None, 4.0, 0.4, "DLL 4R/day (soft) + consistency 40 %")]:
        print(f"#### {label}\n")
        print("| Sizing rule | P(pass) | P(fail) | P(timeout) | P(pass ≤30d) | median days | P(day ≤ −DLL) |")
        print("|---|---|---|---|---|---|---|")
        for r in rules_b:
            ev = eval_sim(base, rng, n_sims=args.sims, deadline=deadline, size_rule=r, dll=dll, cons=cons)
            print(f"| {r} | {ev['p_pass']:.1%} | {ev['p_fail']:.1%} | {ev['p_timeout']:.1%} | {ev['p_pass_30d']:.1%} | {ev['med_days']:.0f} | {ev['p_dll_hit']:.1%} |")
        print()


if __name__ == "__main__":
    main()
