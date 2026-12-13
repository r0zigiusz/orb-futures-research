"""
Full prop-firm account lifecycle Monte Carlo: is the EV of ONE account positive?

Cash flows over a horizon (default 250 trading days ≈ 12 months):
  - evaluation fee (monthly, charged every 21 trading days while in eval, or one-time per attempt)
  - reset fee on evaluation failure (new attempt)
  - activation fee on pass
  - payouts × profit split while funded
  - funded account blow-up -> new evaluation attempt (fee again)

Trade model: per trade +b*R with prob p, -R otherwise, minus cost c*R; n trades/day.
R can differ between evaluation and funded phase (micros make any R feasible).

Firm archetypes are APPROXIMATIONS of public rule sets (see docs/03); numbers are
parameters, not facts — change them in FIRMS.

Run: python research/mc_account_ev.py --markdown
"""
from __future__ import annotations
import argparse
import numpy as np

COST = 0.12  # R per round trip (ES-like: 2.4 ticks on a 20-tick stop)

FIRMS = {
    "A_monthly_eodtrail": dict(  # Firm A-like
        fee=49, fee_monthly=True, reset=49, activation=149,
        ev_T=3000, ev_D=2000, ev_type="eod", ev_lock=False, ev_deadline=None, ev_min_days=2, ev_dll=1000,
        fu_D=2000, fu_type="eod", fu_lock_extra=0,        # MLL locks at start balance (extra=0)
        pay_every=5, pay_min=125, pay_frac=0.5, pay_cap=5000, pay_buffer=0, split=0.9, cons=None, fu_dll=1000),
    "B_onetime_intraday_30d": dict(  # Firm B-like (4.0 snapshot: one-time fee, 30-day limit — unverified)
        fee=150, fee_monthly=False, reset=80, activation=99,
        ev_T=3000, ev_D=2500, ev_type="intraday", ev_lock=True, ev_deadline=30, ev_min_days=5, ev_dll=None,
        fu_D=2500, fu_type="intraday", fu_lock_extra=100,
        pay_every=8, pay_min=500, pay_frac=1.0, pay_cap=25000, pay_buffer=100, split=0.9, cons=0.30, fu_dll=None),
    "C_onetime_eodtrail_nodeadline": dict(  # Firm C / Firm D-like
        fee=120, fee_monthly=False, reset=80, activation=0,
        ev_T=3000, ev_D=2000, ev_type="eod", ev_lock=True, ev_deadline=None, ev_min_days=1, ev_dll=None,
        fu_D=2000, fu_type="eod", fu_lock_extra=100,
        pay_every=5, pay_min=500, pay_frac=1.0, pay_cap=25000, pay_buffer=100, split=0.9, cons=0.40, fu_dll=None),
}


def simulate(firm: dict, p: float, b: float, R_eval: float, R_fund: float, n_day: int = 3,
             horizon: int = 250, n_sims: int = 20000, seed: int = 0, mfe_frac: float = 0.6):
    rng = np.random.default_rng(seed)
    f = firm
    N = n_sims
    cash = np.zeros(N)                     # net cash to trader
    phase = np.zeros(N, dtype=int)         # 0 eval, 1 funded
    bal = np.zeros(N)                      # P&L relative to start balance
    hwm = np.zeros(N)
    locked = np.zeros(N, dtype=bool)
    days_phase = np.zeros(N, dtype=int)
    days_since_pay = np.zeros(N, dtype=int)
    best_day_sp = np.zeros(N)              # best day since last payout
    profit_sp = np.zeros(N)                # profit since last payout
    attempts = np.ones(N, dtype=int)
    n_payouts = np.zeros(N, dtype=int)
    ever_funded = np.zeros(N, dtype=bool)
    paid_total = np.zeros(N)
    # initial fee
    cash -= f["fee"]

    for day in range(1, horizon + 1):
        day_pnl = np.zeros(N)
        days_phase += 1
        days_since_pay += 1
        # monthly fee while in eval
        if f["fee_monthly"] and day % 21 == 0:
            cash[phase == 0] -= f["fee"]
        blown = np.zeros(N, dtype=bool)
        for _ in range(n_day):
            R = np.where(phase == 0, R_eval, R_fund)
            active = ~blown
            dll = np.where(phase == 0, f["ev_dll"] or np.inf, f["fu_dll"] or np.inf)
            active &= day_pnl > -dll
            if not active.any():
                break
            win = rng.random(N) < p
            pnl = (np.where(win, b, -1.0) - COST) * R
            mfe = np.where(win, b, rng.random(N) * mfe_frac * b) * R
            typ = np.where(phase == 0, f["ev_type"] == "intraday", f["fu_type"] == "intraday")
            # intraday trailing: HWM sees unrealized peak
            peak = bal + mfe
            upd = active & typ & ~locked & (peak > hwm)
            hwm[upd] = peak[upd]
            bal[active] += pnl[active]
            day_pnl[active] += pnl[active]
            D = np.where(phase == 0, f["ev_D"], f["fu_D"])
            fl = np.where(locked, 0.0, hwm - D)
            hit = active & (bal <= fl)
            blown |= hit
        # end of day: EOD trailing update
        typ_eod = np.where(phase == 0, f["ev_type"] == "eod", f["fu_type"] == "eod")
        upd = ~blown & typ_eod & ~locked & (bal > hwm)
        hwm[upd] = bal[upd]
        # lock
        D = np.where(phase == 0, f["ev_D"], f["fu_D"])
        lock_level = np.where(phase == 0, D + (100 if f["ev_lock"] else np.inf), D + f["fu_lock_extra"])
        newly_locked = ~blown & ~locked & (hwm >= lock_level)
        locked[newly_locked] = True
        best_day_sp = np.maximum(best_day_sp, day_pnl)
        profit_sp += day_pnl

        # ---- blow-ups -> restart eval
        if blown.any():
            cash[blown] -= f["reset"]
            attempts[blown] += 1
            phase[blown] = 0; bal[blown] = 0; hwm[blown] = 0; locked[blown] = False
            days_phase[blown] = 0; days_since_pay[blown] = 0; best_day_sp[blown] = 0; profit_sp[blown] = 0
        # ---- eval deadline
        if f["ev_deadline"] is not None:
            to = (phase == 0) & (days_phase >= f["ev_deadline"]) & ~blown
            if to.any():
                cash[to] -= f["reset"]; attempts[to] += 1
                bal[to] = 0; hwm[to] = 0; locked[to] = False; days_phase[to] = 0
        # ---- pass
        ps = (phase == 0) & ~blown & (bal >= f["ev_T"]) & (days_phase >= f["ev_min_days"])
        if ps.any():
            cash[ps] -= f["activation"]
            phase[ps] = 1; ever_funded[ps] = True
            bal[ps] = 0; hwm[ps] = 0; locked[ps] = False
            days_phase[ps] = 0; days_since_pay[ps] = 0; best_day_sp[ps] = 0; profit_sp[ps] = 0
        # ---- payouts
        el = (phase == 1) & ~blown & (days_since_pay >= f["pay_every"])
        if f["cons"] is not None:
            el &= best_day_sp <= f["cons"] * np.maximum(profit_sp, 1e-9)
        if el.any():
            # available: keep buffer above locked floor if locked, else fraction of profit
            # buffer-type firms: withdraw everything above (D + buffer) profit; fraction-type: pay_frac of profit
            if f["pay_buffer"] > 0:
                avail = bal - (f["fu_D"] + f["pay_buffer"])
            else:
                avail = f["pay_frac"] * bal
            amt = np.minimum(avail, f["pay_cap"])
            ok = el & (amt >= f["pay_min"])
            if ok.any():
                bal[ok] -= amt[ok]
                paid = amt[ok] * f["split"]
                cash[ok] += paid; paid_total[ok] += paid
                n_payouts[ok] += 1
                days_since_pay[ok] = 0; best_day_sp[ok] = 0; profit_sp[ok] = 0
    return dict(
        ev=cash.mean(), median=np.median(cash), p_profit=(cash > 0).mean(),
        p5=np.percentile(cash, 5), p95=np.percentile(cash, 95),
        p_funded=ever_funded.mean(), p_paid=(n_payouts > 0).mean(),
        payouts=n_payouts.mean(), attempts=attempts.mean(), paid_total=paid_total.mean(),
    )


def b_for(p, E):
    return (E + (1 - p) + COST) / p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sims", type=int, default=20000)
    ap.add_argument("--markdown", action="store_true")
    args = ap.parse_args()
    edges = [-0.05, 0.0, 0.05, 0.10, 0.15]
    wrs = [0.40, 0.55, 0.70]
    sizes = [(100, 100), (150, 150), (250, 250), (150, 250)]
    for fname, firm in FIRMS.items():
        print(f"\n### Firm archetype {fname}\n")
        print("| E/trade (R) | WR | R eval / funded ($) | EV 12m ($) | median | P(net>0) | p5 | p95 | P(funded) | P(≥1 payout) | payouts/yr | attempts/yr |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for E in edges:
            for p in wrs:
                b = b_for(p, E)
                for Re, Rf in sizes:
                    r = simulate(firm, p, b, Re, Rf, n_sims=args.sims, seed=1)
                    print(f"| {E:+.2f} | {p:.0%} | {Re}/{Rf} | {r['ev']:+,.0f} | {r['median']:+,.0f} | {r['p_profit']:.0%} | {r['p5']:+,.0f} | {r['p95']:+,.0f} | {r['p_funded']:.0%} | {r['p_paid']:.0%} | {r['payouts']:.1f} | {r['attempts']:.1f} |")


if __name__ == "__main__":
    main()
