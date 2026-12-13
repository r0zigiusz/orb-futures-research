"""Hybrid eval strategy (G1 when it fires, else unconditional ORB15) + optimal policy table."""
import sys, numpy as np
sys.path.insert(0, "research")
from pretests import prep, COST
from exit_study import signals_G1
from eval_dp import replay_paths, dp_pass_prob, funded_value

name = "NAS100_USD"
df, rth, D = prep(name); cost = COST[name]
sigA, daysA = signals_G1(rth, D, orlen=30, gap_k=0.3); pA, mA = replay_paths(sigA, daysA, cost)
sigB, daysB = signals_G1(rth, D, orlen=15, gap_k=0.0); pB, mB = replay_paths(sigB, daysB, cost)
# hybrid: on G1 days use G1 outcome; on other days use ORB15 outcome (if it fires)
gdays = set(sigA.date.values)
maskB = np.array([d not in gdays for d in sigB.date.values[:len(pB)]])
pnl = np.concatenate([pA, pB[maskB]]); mfe = np.concatenate([mA, mB[maskB]])
p_sig = (len(pA) + maskB.sum()) / len(D)
print(f"# Hybrid NAS: G1(k=0.3, OR30) else ORB15 — P(signal/day) {p_sig:.0%}, E {pnl.mean():+.3f}R, WR {(pnl>0).mean():.0%}, P(MFE≥2R) {(mfe>=2).mean():.0%}\n")
for fname, T_over_D, trail, Dusd, fee in [("EOD-trail T/D=1.5", 1.5, "eod", 2000, 120), ("intraday-trail T/D=1.2", 1.2, "intraday", 2500, 150), ("EOD-trail T/D=1.2", 1.2, "eod", 2500, 120)]:
    r5, V, eg, hg = dp_pass_prob(pnl, mfe, p_sig, 5, T_over_D, trail)
    r10, *_ = dp_pass_prob(pnl, mfe, p_sig, 10, T_over_D, trail)
    vf, ppaid, surv = funded_value(pA, len(pA) / len(D), D_usd=Dusd, R_usd=Dusd / 6)
    print(f"## {fname}: P(pass 5d) = {r5:.1%}, P(pass 10d) = {r10:.1%}; V_funded(G1 calm, R=D/6) = ${vf:,.0f}; EV/attempt 5d = ${r5*vf-fee:+,.0f}\n")
# policy table for EOD-trail T/D=1.5, k=5: optimal action by day and equity (h = max(e,0))
print("## Optimal policy (EOD-trail, T/D = 1.5, k = 5): action = size as fraction of cushion / exit mode\n")
print("| day (of 5) | e = −0.5D | e = 0 | e = +0.25D | e = +0.5D | e = +0.75D | e = +1.0D | e = +1.25D |\n|---|---|---|---|---|---|---|---|")
for k in range(5, 0, -1):
    # re-run DP with k days remaining and read the day-1 (= now) policy
    _, V, eg, hg = dp_pass_prob(pnl, mfe, p_sig, k, 1.5, "eod")
    # recompute best action on the "now" layer via one more step (cheap): reuse dp internals by calling with k=1 on V? simpler: brute force here
    row = []
    for e in [-0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25]:
        h = max(e, 0.0); cushion = e - (h - 1.0)
        best, act = -1, "-"
        for frac in (0.25, 0.5, 0.75, 1.0):
            for mode in ("hold", "pass-target"):
                s = frac * cushion; vals = []
                for j in range(len(pnl)):
                    if mode == "pass-target":
                        need = (1.5 - e) / s; hit = mfe[j] >= need
                        out = need if hit else pnl[j]; peak = need if hit else mfe[j]
                    else:
                        out, peak = pnl[j], mfe[j]
                    e2 = e + s * out
                    if e2 >= 1.5: vals.append(1.0); continue
                    if e2 <= h - 1.0: vals.append(0.0); continue
                    h2 = max(h, e2)
                    ei = int(np.clip(round((e2 + 1.0) / 0.02), 0, len(eg) - 1)); hi = int(np.clip(round(h2 / 0.02), 0, len(hg) - 1))
                    vals.append(V[ei, hi] if k > 1 else 0.0)
                v = p_sig * np.mean(vals) + (1 - p_sig) * (V[int(round((e + 1) / 0.02)), int(round(h / 0.02))] if k > 1 else 0.0)
                if v > best: best, act = v, f"{frac:.2f}c {mode[:4]} ({v:.0%})"
        row.append(act)
    print(f"| {6-k} ({k} left) | " + " | ".join(row) + " |")
