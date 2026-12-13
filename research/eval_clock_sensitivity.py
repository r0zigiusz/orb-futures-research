"""v3 engine: how the evaluation clock and account rules change 5-account net cash (250 sessions)."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "research")
from orb_engine import load_sessions, build_bank, block_indices
from prop_engine import simulate, DEFAULT
from run_validated_analysis import subset
cfg = json.load(open("research/analysis_config.json"))
rules = {k: v for k, v in cfg["account_rules"].items() if k in DEFAULT}
days, m = load_sessions("NQ1")
eb = build_bank(days, m, {"trend": False, "tp": None, "flat": 900}, rt_cost=3.3)        # E2 account-target eval
fb = build_bank(days, m, {"trend": True, "tp": None, "flat": 955}, rt_cost=3.3)          # F0 hold funded
rows = []
for period, mask in [("all", np.ones(len(m), bool)), ("2025+", m.index >= "2025-01-01")]:
    e, f = subset(eb, mask), subset(fb, mask)
    ix = block_indices(len(e["risk"]), 250, 3000, 20, 20260915)
    for label, change in [("base (5 sess., cons 40%, sizing 10% cushion)", {}),
                          ("eval 10 sessions", {"eval_days": 10}),
                          ("eval 20 sessions", {"eval_days": 20}),
                          ("eval 40 sessions", {"eval_days": 40}),
                          ("eval 20 + funded fixed 450", {"eval_days": 20, "funded_cushion_fraction": 1.0}),
                          ("eval 20 + fixed 450 + no consistency", {"eval_days": 20, "funded_cushion_fraction": 1.0, "consistency": 1.0}),
                          ("eval 20 + fixed 450 + T/D 1.5", {"eval_days": 20, "funded_cushion_fraction": 1.0, "target": 6750.}),
                          ("eval 40 + fixed 450 + T/D 1.5 + no cons", {"eval_days": 40, "funded_cushion_fraction": 1.0, "target": 6750., "consistency": 1.0})]:
        r = simulate(e, f, ix, {**rules, **change})
        net = r["net"] * 5
        att = r["attempts"]; ps = r["passes"]
        rows.append(dict(period=period, scenario=label, EV_five=net.mean(), median=np.median(net),
                         p_profit=(net > 0).mean(), pass_rate=(ps.sum() / max(att.sum(), 1)),
                         payouts=r["payouts"].mean(), deaths=r["deaths"].mean(), p05=np.quantile(net, .05)))
df = pd.DataFrame(rows)
print(df.to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
