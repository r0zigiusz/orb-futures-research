"""
Funded payouts by ACCOUNT SIZE, with INTEGER micro contracts (the previous sweep in
funded_opt.py assumed continuous sizing, which over-states small accounts on NQ).

Per trade:  contracts = floor(R_usd / (ORB_width_pts * micro_point_value))
            realised risk = contracts * width * micro_point_value      (<= R_usd)
            policy 'skip'  -> no trade when contracts == 0
            policy 'min1'  -> always take 1 contract, accepting risk > R_usd
"""
from __future__ import annotations
import sys
import numpy as np
sys.path.insert(0, "research")
from orb_variants import trades
from pretests import prep, COST

MICRO_PV = {"NQ1_tv5": 2.0, "ES1_tv5": 5.0}          # $ per index point, MNQ / MES
FIRM = dict(buffer=100, dll=None, pay_every=5, pay_min=500, pay_frac=1.0,
            pay_cap=25000, cons=0.40, split=0.9)
# account size -> (drawdown $, micro contract cap)  — Firm A/Firm C-like EOD-trailing geometry
ACCOUNTS = {"25K": (1500, 20), "50K": (2000, 50), "75K": (2500, 75),
            "100K": (3000, 100), "150K": (4500, 150), "250K": (6500, 270)}


def sim(pools, D_usd, cap, R_usd, policy="skip", horizon=250, n_sims=6000, seed=7):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


def build():
    pools = {}
    for name in ["NQ1_tv5", "ES1_tv5"]:
        df, rth, D = prep(name)
        t = trades(rth, D, or_min=30, tp_r=None, t_exit=955, last_entry=870,
                   trend="with", cost=COST[name])
        pools[name] = (t.r_pnl.values, t.R.values, MICRO_PV[name], len(t) / len(D))
    return pools


def main():
    P = build()
    print("# Wypłaty z JEDNEGO konta funded wg wielkości konta (mikro-kontrakty, całkowite)\n")
    print("Strategia: ORB30 + filtr trendu 20-d, bez TP, flat 15:55 ET. Firma: trailing EOD, lock +$100,\n"
          "wypłaty co 5 dni ponad bufor, consistency 40 %, split 90/10. 12 miesięcy, 6 000 ścieżek.\n")
    print(f"1 MNQ = ${P['NQ1_tv5'][1].mean() * 2:.0f} ryzyka średnio (mediana ${np.median(P['NQ1_tv5'][1]) * 2:.0f}); "
          f"1 MES = ${P['ES1_tv5'][1].mean() * 5:.0f} (mediana ${np.median(P['ES1_tv5'][1]) * 5:.0f})\n")
    for plab, pools in [("NQ + ES", [P["NQ1_tv5"], P["ES1_tv5"]]), ("tylko NQ", [P["NQ1_tv5"]])]:
        print(f"\n## {plab}, R = D/10\n")
        print("| Konto | D ($) | R = D/10 | EV 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | wypłat/rok | trade'ów/rok | pominięte (za mały R) |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for acc, (D_usd, cap) in ACCOUNTS.items():
            s = sim(pools, D_usd, cap, D_usd / 10)
            print(f"| {acc} | {D_usd:,} | ${D_usd/10:.0f} | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | "
                  f"{s['p_alive']:.0%} | {s['npay']:.1f} | {s['trades']:.0f} | {s['skip']:.0f} |")
    print("\n## 50K: polityka przy zbyt małym R na NQ (skip vs zawsze 1 mikro)\n")
    print("| Portfel | polityka | R | EV 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | trade'ów/rok |")
    print("|---|---|---|---|---|---|---|---|")
    for plab, pools in [("NQ + ES", [P["NQ1_tv5"], P["ES1_tv5"]]), ("tylko ES", [P["ES1_tv5"]]), ("tylko NQ", [P["NQ1_tv5"]])]:
        for pol in ["skip", "min1"]:
            s = sim(pools, 2000, 50, 200, policy=pol)
            print(f"| {plab} | {pol} | $200 | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | {s['p_alive']:.0%} | {s['trades']:.0f} |")
    print("\n## 50K: jaki R jest realnie osiągalny (NQ + ES, polityka skip)\n")
    print("| R ($) | R / D | EV 12 m ($) | mediana | P(≥1 wypłata) | P(konto żyje) | trade'ów/rok | pominięte |")
    print("|---|---|---|---|---|---|---|---|")
    for R in [150, 200, 250, 300, 400, 500]:
        s = sim([P["NQ1_tv5"], P["ES1_tv5"]], 2000, 50, R)
        print(f"| {R} | D/{2000/R:.1f} | **{s['ev']:,.0f}** | {s['med']:,.0f} | {s['p_paid']:.0%} | {s['p_alive']:.0%} | {s['trades']:.0f} | {s['skip']:.0f} |")


if __name__ == "__main__":
    main()
