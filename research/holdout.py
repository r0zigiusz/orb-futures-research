"""
Hold-out runner for TradingView 5-min data (2022-01 → now): builds parquet from data/raw/*.csv and
runs the frozen pre-tests, exit study, G1 variants and the fast-pass DP on the new data.

  python research/holdout.py            # NQ1_5m.csv + ES1_5m.csv -> NQ1_tv5 / ES1_tv5
"""
import os, subprocess, sys
sys.path.insert(0, "research")
from data_loader import build_tv, OUT_DIR

PAIRS = [("data/raw/NQ1_5m.csv", "NQ1_tv5"), ("data/raw/ES1_5m.csv", "ES1_tv5")]
names = []
for csv, name in PAIRS:
    if os.path.exists(csv):
        build_tv(csv, name); names.append(name)
py = sys.executable
for name in names:
    for script, out in [("research/pretests.py", f"research/results_pretests_{name}.md"),
                        ("research/exit_study.py", f"research/results_exit_study_{name}.md")]:
        print("running", script, name)
        with open(out, "w") as f:
            subprocess.run([py, script, name], stdout=f, check=True)
with open("research/results_g1_variants_tv5.md", "w") as f:
    subprocess.run([py, "research/g1_variants.py", *names], stdout=f, check=True)
with open("research/results_eval_dp_tv5.md", "w") as f:
    subprocess.run([py, "research/eval_dp.py", *names], stdout=f, check=True)
print("done:", names)
