"""
RETIRED multi-account correlation model: N funded accounts traded by ONE copied strategy, with dead accounts
re-evaluated and re-funded over a 12-month horizon.

Reality that matters: copy-trading means the accounts are PERFECTLY correlated. A bad streak
kills all live accounts on the same day, and you then pay N evaluation fees at once. The only
real diversification is trading different risk sizes / variants on different accounts.

Per day:
  * each FUNDED slot trades the same signal set (same random draw), sized by its own R;
  * a slot whose balance touches its trailing floor dies -> goes to EVAL state;
  * an EVAL slot pays the fee once, then passes with p_pass after `eval_days` days
    (from the doc 14 DP: 53.5 % within 5 days on an EOD-trailing 50K-style geometry),
    otherwise pays a reset fee and tries again;
  * payouts follow the firm rules (buffer, cadence, consistency, split).

Usage: python research/multi_account.py
"""
from __future__ import annotations
import sys
import numpy as np
sys.path.insert(0, "research")
from orb_variants import trades
from pretests import prep, COST

MICRO_PV = {"NQ1_tv5": 2.0, "ES1_tv5": 5.0}
FIRM = dict(buffer=100, pay_every=5, pay_min=500, cons=0.40, split=0.9, pay_cap=25000)


def build():
    P = {}
    for name in ["NQ1_tv5", "ES1_tv5"]:
        df, rth, D = prep(name)
        t = trades(rth, D, or_min=30, tp_r=None, t_exit=955, last_entry=870,
                   trend="with", cost=COST[name])
        P[name] = (t.r_pnl.values, t.R.values, MICRO_PV[name], len(t) / len(D))
    return P


def sim(pools, slots, D_usd, cap, eval_fee, act_fee, p_pass, eval_days=5,
        horizon=250, n_sims=4000, seed=13, correlated=True):
    """Retired: this legacy interface cannot retain ordered account/trade paths."""
    raise RuntimeError("Audited v2 model retired. Run research/run_validated_analysis.py; use orb_engine and prop_engine with ordered paths.")


def main():
    P = build()
    pools = [P["NQ1_tv5"], P["ES1_tv5"]]
    D, cap = 4500, 150                      # 150K account: drawdown $4,500, ~150 micros
    fee, act = 250, 150                     # evaluation + activation, approximate for a 150K tier
    pp = 0.535                              # P(pass <= 5 days), doc 14
    print("# Pięć kont 150K, jedna strategia kopiowana (ORB30 + trend, bez TP, NQ+ES)\n")
    print(f"Konto: drawdown ${D:,}, limit {cap} mikro. Ewaluacja ${fee} + aktywacja ${act}, "
          f"P(pass ≤ 5 dni) = {pp:.0%}. Horyzont 12 miesięcy, 4 000 ścieżek.\n")
    print("## 1. Ile kont i jaki R — wszystkie konta z tym samym R\n")
    print("| Konta | R każde | brutto wypłaty | opłaty | **netto EV** | mediana | p5 | p25 | p75 | p95 | P(netto>0) | zgonów/rok | żywych na koniec |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n_acc in [1, 3, 5]:
        for frac in [12, 10, 8]:
            s = sim(pools, [D / frac] * n_acc, D, cap, fee, act, pp)
            print(f"| {n_acc} × 150K | D/{frac} = ${D/frac:.0f} | ${s['gross']:,.0f} | ${s['fees']:,.0f} | "
                  f"**${s['ev']:,.0f}** | ${s['med']:,.0f} | ${s['p5']:,.0f} | ${s['p25']:,.0f} | ${s['p75']:,.0f} | "
                  f"${s['p95']:,.0f} | {s['p_profit']:.0%} | {s['deaths']:.1f} | {s['live_end']:.1f} |")

    print("\n## 2. Pięć kont: ten sam R vs zróżnicowany R (dywersyfikacja momentu zgonu)\n")
    print("| Konfiguracja | netto EV | mediana | p5 | p95 | P(netto>0) | zgonów/rok |")
    print("|---|---|---|---|---|---|---|")
    configs = [("wszystkie D/10 ($450)", [450] * 5),
               ("wszystkie D/8 ($563)", [562.5] * 5),
               ("mieszane: 2×D/12, 2×D/10, 1×D/8", [375, 375, 450, 450, 562.5]),
               ("mieszane: 1×D/14, 2×D/12, 1×D/10, 1×D/6", [321, 375, 375, 450, 750]),
               ("piramida: D/16..D/6", [281, 375, 450, 562.5, 750])]
    for lab, sl in configs:
        s = sim(pools, sl, D, cap, fee, act, pp)
        print(f"| {lab} | **${s['ev']:,.0f}** | ${s['med']:,.0f} | ${s['p5']:,.0f} | ${s['p95']:,.0f} | "
              f"{s['p_profit']:.0%} | {s['deaths']:.1f} |")

    print("\n## 3. Ile kosztuje korelacja: kopiowanie vs (nierealne) niezależne ścieżki\n")
    print("| Wariant | netto EV | mediana | p5 | p95 | P(netto>0) |")
    print("|---|---|---|---|---|---|")
    for lab, corr in [("5 kont kopiowanych (rzeczywistość)", True), ("5 kont niezależnych (górna granica)", False)]:
        s = sim(pools, [450] * 5, D, cap, fee, act, pp, correlated=corr)
        print(f"| {lab} | **${s['ev']:,.0f}** | ${s['med']:,.0f} | ${s['p5']:,.0f} | ${s['p95']:,.0f} | {s['p_profit']:.0%} |")

    print("\n## 4. Wrażliwość na edge (5 kont D/10) — co jeśli przewaga jest słabsza\n")
    print("| Skala edge'u | netto EV | mediana | p5 | P(netto>0) |")
    print("|---|---|---|---|---|")
    for scale, lab in [(1.0, "100 % (jak w backteście)"), (0.66, "66 %"), (0.5, "50 %"), (0.33, "33 %"), (0.0, "0 % (brak przewagi)")]:
        sc = []
        for r, w, mpv, p in pools:
            rr = r - r.mean() + r.mean() * scale
            sc.append((rr, w, mpv, p))
        s = sim(sc, [450] * 5, D, cap, fee, act, pp)
        print(f"| {lab} | **${s['ev']:,.0f}** | ${s['med']:,.0f} | ${s['p5']:,.0f} | {s['p_profit']:.0%} |")


if __name__ == "__main__":
    main()
