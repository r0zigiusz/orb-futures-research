"""
Monte Carlo of a prop-firm futures evaluation / funded account.

Goal: quantify how P(pass), time-to-pass and P(first payout) depend on the
per-trade edge, win rate, number of trades per day and drawdown geometry.
Everything is expressed in "R units" (R = $ risked per trade) so that results
transfer across ES / MES / GC / MGC and across account sizes.

Model
-----
* Each trade: +b*R with probability p, -1*R with probability 1-p, minus cost c*R
  (commission + slippage). Expectancy per trade E = p*b - (1-p) - c  [in R].
* n trades per day, independent (no intraday autocorrelation).
* Drawdown types:
    static      : equity < start - D  -> fail
    eod         : trailing high-water-mark updated on end-of-day equity
    intraday    : trailing HWM updated after every trade using the *unrealized*
                  peak inside the trade (winners: +b*R; losers: MFE ~ U(0, mfe_frac*b*R))
  Trailing stops once HWM >= start + D + lock_buffer (Firm B-style "lock").
* Optional daily loss limit (soft: stop trading for the day) and consistency
  rule (best day <= cons * total profit, otherwise keep trading).
* Max days -> "timeout" (neither pass nor fail).

This is a *geometry* model, not a market model. It answers: given a strategy
with edge E and win rate p, what does the prop-firm option look like?
"""
from __future__ import annotations

import argparse
import itertools
import numpy as np


def simulate(
    n_sims: int,
    p: float,
    b: float,
    c: float,
    n_trades_day: int,
    D: float,           # drawdown in R
    T: float,           # profit target in R
    dd_type: str = "eod",
    lock_buffer: float = 0.0,   # R above D at which trailing locks (Firm B: $100)
    dll: float | None = None,   # daily loss limit in R (soft)
    cons: float | None = None,  # consistency: best day <= cons * total
    max_days: int = 120,
    mfe_frac: float = 0.6,
    seed: int = 0,
):
    rng = np.random.default_rng(seed)
    eq = np.zeros(n_sims)                # realized equity (R), start = 0
    hwm = np.zeros(n_sims)               # high-water mark for trailing
    alive = np.ones(n_sims, dtype=bool)
    passed = np.zeros(n_sims, dtype=bool)
    pass_day = np.full(n_sims, -1)
    best_day = np.zeros(n_sims)
    floor_static = -D

    for day in range(1, max_days + 1):
        day_pnl = np.zeros(n_sims)
        trading_today = alive & ~passed
        for _ in range(n_trades_day):
            active = trading_today.copy()
            if dll is not None:
                active &= day_pnl > -dll
            if not active.any():
                break
            win = rng.random(n_sims) < p
            pnl = np.where(win, b, -1.0) - c
            # unrealized peak inside the trade (for intraday trailing)
            mfe = np.where(win, b, rng.random(n_sims) * mfe_frac * b)
            if dd_type == "intraday":
                peak = eq + mfe
                upd = active & (peak > hwm)
                hwm[upd] = peak[upd]
            eq[active] += pnl[active]
            day_pnl[active] += pnl[active]
            if dd_type in ("intraday",):
                # trailing floor (locks once hwm >= D + lock_buffer)
                floor = np.where(hwm >= D + lock_buffer, 0.0, hwm - D)
                fail = active & (eq <= floor)
            elif dd_type == "static":
                fail = active & (eq <= floor_static)
            else:  # eod: intraday only static floor vs current hwm (computed EOD)
                floor = np.where(hwm >= D + lock_buffer, 0.0, hwm - D)
                fail = active & (eq <= floor)
            alive[fail] = False
            trading_today &= alive
        # end of day
        best_day = np.where(trading_today, np.maximum(best_day, day_pnl), best_day)
        if dd_type == "eod":
            upd = trading_today & (eq > hwm)
            hwm[upd] = eq[upd]
        # pass check
        cand = trading_today & (eq >= T)
        if cons is not None:
            cand &= best_day <= cons * eq
        newly = cand & ~passed
        passed[newly] = True
        pass_day[newly] = day
        if not (alive & ~passed).any():
            break

    failed = ~alive
    timeout = alive & ~passed
    return {
        "p_pass": passed.mean(),
        "p_fail": failed.mean(),
        "p_timeout": timeout.mean(),
        "median_days_to_pass": float(np.median(pass_day[passed])) if passed.any() else np.nan,
        "mean_days_to_pass": float(pass_day[passed].mean()) if passed.any() else np.nan,
    }


def b_for_expectancy(p: float, E: float, c: float) -> float:
    """payoff ratio b such that p*b - (1-p) - c = E"""
    return (E + (1 - p) + c) / p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sims", type=int, default=20000)
    ap.add_argument("--markdown", action="store_true")
    args = ap.parse_args()

    # Geometry examples (in R units, R = $ risk per trade).
    # 50K accounts: target $3,000, drawdown $2,000 (EOD) or $2,500 (intraday).
    # With R = $250 (e.g. 1 ES x 5 pts or 1 MES x 50 pts): D = 8 or 10, T = 12.
    geometries = [
        # name, dd_type, D, T, lock_buffer, dll, cons
        ("EOD-trail  D=8R T=12R (Firm A-like 50K, R=$250)", "eod", 8, 12, 0.0, None, None),
        ("Intraday-trail D=10R T=12R (Firm B-like 50K, R=$250)", "intraday", 10, 12, 0.4, None, None),
        ("Static D=8R T=12R (static-DD firm, R=$250)", "static", 8, 12, 0.0, None, None),
        ("EOD-trail  D=16R T=24R (same 50K, R=$125 -> half size)", "eod", 16, 24, 0.0, None, None),
        ("EOD-trail  D=8R T=12R + cons 50%", "eod", 8, 12, 0.0, None, 0.5),
    ]
    cost = 0.04  # ~1 tick slippage/side + commission vs R = 20 ticks ES ($250)
    edges = [-0.05, 0.0, 0.05, 0.10, 0.20]
    wrs = [0.40, 0.55, 0.70]
    ntd = [1, 3]

    rows = []
    for gname, ddt, D, T, lock, dll, cons in geometries:
        for E, p, n in itertools.product(edges, wrs, ntd):
            b = b_for_expectancy(p, E, cost)
            r = simulate(args.sims, p, b, cost, n, D, T, ddt, lock, dll, cons, seed=42)
            rows.append((gname, E, p, b, n, r))

    if args.markdown:
        cur = None
        for gname, E, p, b, n, r in rows:
            if gname != cur:
                cur = gname
                print(f"\n### {gname}\n")
                print("| E/trade (R) | WR | payoff b | trades/day | P(pass) | P(fail) | P(timeout 120d) | median days to pass |")
                print("|---|---|---|---|---|---|---|---|")
            print(f"| {E:+.2f} | {p:.0%} | {b:.2f} | {n} | {r['p_pass']:.1%} | {r['p_fail']:.1%} | {r['p_timeout']:.1%} | {r['median_days_to_pass']:.0f} |")
    else:
        for gname, E, p, b, n, r in rows:
            print(gname, E, p, round(b, 2), n, {k: round(v, 3) for k, v in r.items()})


if __name__ == "__main__":
    main()
