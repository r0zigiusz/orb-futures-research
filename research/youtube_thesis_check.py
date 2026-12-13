"""
YouTube thesis on real NQ 5-min data (v3 engine): Firm A-50K-like geometry, ORB30 with
high-WR/low-RR exits as the evaluation vehicle, NO one-week limit, then the value of a passed account.
Cycle EV = P(pass) * V_funded - fee_per_pass - activation.
"""
import sys, math, numpy as np, pandas as pd
sys.path.insert(0, "research")
from orb_engine import load_sessions, build_bank, block_indices
from prop_engine import simulate, DEFAULT
from run_validated_analysis import subset

COST = 3.3
days, m = load_sessions("NQ1")
E = {"E0 TP0.5R": {"trend": False, "tp": 0.5, "flat": 900},
     "E1 TP1R":   {"trend": False, "tp": 1.0, "flat": 900},
     "E2 acct-target": {"trend": False, "tp": None, "flat": 900}}
F = {"F0 hold+trend": {"trend": True, "tp": None, "flat": 955},
     "F1 TP1R+trend": {"trend": True, "tp": 1.0, "flat": 955},
     "F4 TP0.5R+trend": {"trend": True, "tp": 0.5, "flat": 955}}
EB = {k: build_bank(days, m, v, rt_cost=COST) for k, v in E.items()}
FB = {k: build_bank(days, m, v, rt_cost=COST) for k, v in F.items()}
# Firm A-50K-like contract (approximation of published rules; verify before use)
R50 = dict(drawdown=2000., target=3000., lock=1., fee=49., activation=149., reserve=50., cap=50,
           split=.9, payout_buffer=0., payout_min=125., payout_cap=2000., payout_days=5,
           winning_day=150., consistency=1.0, fee_budget=100000., intraday=False)
SIMS = 3000
out = []
print("# YouTube thesis check — NQ real data, Firm A-50K-like rules, v3 engine\n")
for period, mask in [("all", np.ones(len(m), bool)), ("2025+", m.index >= "2025-01-01")]:
    n = int(mask.sum())
    print(f"\n## Evaluation, period = {period}  (P(pass) per single attempt; fee ≈ $49 per 21 sessions)\n")
    print("| variant | fraction of cushion | 5 sess. | 20 sess. | 60 sess. | 120 sess. | cost/pass @120 |")
    print("|---|---|---|---|---|---|---|")
    pp_store = {}
    for name, bank in EB.items():
        b = subset(bank, mask)
        for frac in [0.5, 0.9]:
            cells = []
            for ed in [5, 20, 60, 120]:
                ix = block_indices(n, ed, SIMS, min(20, ed), 20260915)
                res = simulate(b, b, ix, {**R50, "eval_days": ed, "eval_fraction": frac, "eval_fraction": frac,
                                          "funded_risk": 250., "funded_cushion_fraction": 1.0, "start_funded": False, "restart": False})
                pp = (res["passes"] > 0).mean(); cells.append(pp); pp_store[(name, frac, ed)] = pp
            fee120 = 49 * math.ceil(120 / 21)
            cpp = fee120 / max(cells[-1], 1e-9)
            print(f"| {name} | {frac} | {cells[0]:.1%} | {cells[1]:.1%} | {cells[2]:.1%} | {cells[3]:.1%} | ${cpp:,.0f} |")
    print(f"\n## Funded value per passed account, period = {period} (250 sessions, risk $250 = D/8 fixed, whole MNQ)\n")
    print("| funded variant | net cash / account | median | P(≥1 payout) | payouts | P(alive 250) |")
    print("|---|---|---|---|---|---|")
    vf = {}
    for name, bank in FB.items():
        b = subset(bank, mask)
        ix = block_indices(n, 250, SIMS, 20, 20260915)
        res = simulate(b, b, ix, {**R50, "eval_days": 5, "eval_fraction": .9, "funded_risk": 250., "funded_cushion_fraction": 1.0,
                                  "start_funded": True, "restart": False})
        net = res["net"]; vf[name] = net.mean()
        print(f"| {name} | **${net.mean():,.0f}** | ${np.median(net):,.0f} | {(res['payouts']>0).mean():.0%} | {res['payouts'].mean():.1f} | {res['live'].mean():.0%} |")
    print(f"\n## Cycle EV per account, period = {period}: P(pass) × V_funded − fee/P(pass) − activation\n")
    print("| eval | clock | P(pass) | funded | V_funded | fees to pass | **cycle EV** |")
    print("|---|---|---|---|---|---|---|")
    for (ename, frac, ed), pp in pp_store.items():
        if frac != 0.9 or ed not in (20, 120):
            continue
        fee = 49 * math.ceil(ed / 21)
        for fname, v in vf.items():
            ev = pp * v - fee / max(pp, 1e-9) - 149
            print(f"| {ename} | {ed} | {pp:.1%} | {fname} | ${v:,.0f} | ${fee/max(pp,1e-9):,.0f} | **${ev:+,.0f}** |")
