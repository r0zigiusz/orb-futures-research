"""
FUNDED-phase optimisation: what maximises expected payouts over 12 months?

Objective is NOT P(pass) but the money actually withdrawn: the account can be blown, and
payouts are throttled by the buffer, the consistency rule and the payout cadence.

Simulator (per firm archetype):
  * start at balance 0 relative to the funded starting balance; trailing floor = HWM - D
    (EOD update), locking at D + buffer as most firms do;
  * `n_inst` instruments, each firing with its own probability, each drawing from its own
    empirical R-distribution, scaled by R_usd;
  * optional daily loss limit (blocks the rest of the day);
  * payout every `pay_every` *winning-or-any* days once profit above the buffer exceeds
    `pay_min`, capped by `pay_cap`, subject to consistency (best day <= cons * profit since
    last payout), split `split` to the trader;
  * blow-up = floor touched -> account over (no restart; the eval cost is handled in doc 08/11).

Usage: python research/funded_opt.py
"""
from __future__ import annotations
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, "research")
import pretests
from pretests import prep, COST
from orb_variants import trades

FIRMS = {
    # name: EOD-trailing 50K-style geometry
    "A Firm A-like (D=2000, lock at start, DLL 1000, payout 50 % every 5 d, cap 3000)":
        dict(D=2000, buffer=0, dll=1000, pay_every=5, pay_min=125, pay_frac=0.5,
             pay_cap=3000, cons=None, split=0.9),
    "B Firm C/Firm D-like (D=2000, lock +100, no DLL, all above buffer every 5 d, cons 40 %)":
        dict(D=2000, buffer=100, dll=None, pay_every=5, pay_min=500, pay_frac=1.0,
             pay_cap=25000, cons=0.40, split=0.9),
    "C Firm B-like (D=2500 intraday trail, lock +100, every 8 d, cons 30 %)":
        dict(D=2500, buffer=100, dll=None, pay_every=8, pay_min=500, pay_frac=1.0,
             pay_cap=25000, cons=0.30, split=0.9, intraday=True),
}


def sim_funded(pools, firm, R_usd, horizon=250, n_sims=6000, seed=5):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


CONFIGS = [
    ("OR30 TP=0.5R flat15:00 (eval spec)", dict(or_min=30, tp_r=0.5, t_exit=900)),
    ("OR30 TP=1R flat15:00", dict(or_min=30, tp_r=1.0, t_exit=900)),
    ("OR30 TP=1R flat15:55", dict(or_min=30, tp_r=1.0, t_exit=955)),
    ("OR30 TP=1.5R flat15:55", dict(or_min=30, tp_r=1.5, t_exit=955)),
    ("OR30 no TP flat15:55", dict(or_min=30, tp_r=None, t_exit=955)),
    ("OR30 TP=1R + trend flat15:55", dict(or_min=30, tp_r=1.0, t_exit=955, trend="with")),
    ("OR30 no TP + trend flat15:55", dict(or_min=30, tp_r=None, t_exit=955, trend="with")),
    ("OR30 TP=0.5R + trend flat15:00", dict(or_min=30, tp_r=0.5, t_exit=900, trend="with")),
    ("OR30 no TP + trend + trail1R", dict(or_min=30, tp_r=None, t_exit=955, trend="with", trail_r=1.0)),
    ("OR60 TP=0.5R flat15:00", dict(or_min=60, tp_r=0.5, t_exit=900)),
    ("OR60 TP=1R + trend flat15:55", dict(or_min=60, tp_r=1.0, t_exit=955, trend="with")),
]


def build(name):
    df, rth, D = prep(name)
    cost = COST[name]
    out = {}
    for lab, kw in CONFIGS:
        t = trades(rth, D, last_entry=870, cost=cost, **kw)
        out[lab] = (t.r_pnl.values, len(t) / len(D), t)
    return out, len(D)


def main():
    nq, nq_days = build("NQ1_tv5")
    es, es_days = build("ES1_tv5")
    print("# FUNDED phase — what maximises 12-month payouts (NQ1! 5-min, 2021-11 → 2026-09)\n")
    print("Firm B (EOD trail, lock +$100, payouts every 5 days above buffer, consistency 40 %, 90/10), R = D/6 = $333\n")
    print("| Wariant | sygnał/dzień | E (R) | WR | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | wypłat | p5 / p95 |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    firm = FIRMS["B Firm C/Firm D-like (D=2000, lock +100, no DLL, all above buffer every 5 d, cons 40 %)"]
    rank = []
    for lab, kw in CONFIGS:
        r, p, t = nq[lab]
        s = sim_funded([(r, p)], firm, 2000 / 6)
        rank.append((s["ev"], lab))
        print(f"| {lab} | {p:.0%} | {r.mean():+.4f} | {(r>0).mean():.0%} | **{s['ev']:,.0f}** | {s['med']:,.0f} | "
              f"{s['p_paid']:.0%} | {s['p_alive']:.0%} | {s['npay']:.1f} | {s['p5']:,.0f} / {s['p95']:,.0f} |")
    best_lab = max(rank)[1]
    print(f"\n**Najlepszy: {best_lab}**\n")

    print("\n## Wielkość ryzyka R (najlepszy wariant, firma B)\n")
    print("| R ($) | R jako % D | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | p5 / p95 |")
    print("|---|---|---|---|---|---|---|")
    r, p, _ = nq[best_lab]
    for frac in [12, 10, 8, 6, 5, 4, 3]:
        R = 2000 / frac
        s = sim_funded([(r, p)], firm, R)
        print(f"| {R:,.0f} | D/{frac} | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | "
              f"{s['p_alive']:.0%} | {s['p5']:,.0f} / {s['p95']:,.0f} |")

    print("\n## Archetypy firm (najlepszy wariant, R = D/6)\n")
    print("| Firma | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | wypłat |")
    print("|---|---|---|---|---|---|")
    for fname, f in FIRMS.items():
        s = sim_funded([(r, p)], f, f["D"] / 6)
        print(f"| {fname} | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | {s['p_alive']:.0%} | {s['npay']:.1f} |")

    print("\n## NQ sam vs NQ + ES (dwa sygnały dziennie, ten sam wariant, R = D/8 na instrument)\n")
    print("| Portfel | wypłaty 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | p5 / p95 |")
    print("|---|---|---|---|---|---|")
    rn, pn, _ = nq[best_lab]
    re_, pe, _ = es[best_lab]
    for lab, pools, R in [("NQ sam, R=D/6", [(rn, pn)], 2000 / 6),
                          ("NQ sam, R=D/8", [(rn, pn)], 2000 / 8),
                          ("NQ + ES, R=D/8 każdy", [(rn, pn), (re_, pe)], 2000 / 8),
                          ("NQ + ES, R=D/10 każdy", [(rn, pn), (re_, pe)], 2000 / 10)]:
        s = sim_funded(pools, firm, R)
        print(f"| {lab} | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | {s['p_alive']:.0%} | "
              f"{s['p5']:,.0f} / {s['p95']:,.0f} |")
    print(f"\n(ES na tym wariancie: E = {re_.mean():+.4f}R, WR {(re_>0).mean():.0%}, sygnał {pe:.0%} dni)")


if __name__ == "__main__":
    main()
