"""Reproducible diagnostics of the existing research; NOT a production backtester.

Run from repo root: .venv/bin/python research/independent_audit.py
Writes audit tables without replacing any historical results or strategy code.
The sensitivity reruns retain the original 5-minute fill assumptions. Only time
cutoffs, trend partitioning and missing MA warmup are corrected in that comparison.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
import pretests
from orb_variants import trades, _mfe_for
from exit_study import replay
from eval_dp import dp_pass_prob
from multi_account import sim as copied_accounts_sim

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "independent_audit"


def bug_reproductions():
    day = pd.Timestamp("2025-01-02").date()
    # A fixed-TP strategy can only earn 0.5R; an unrelated later MFE is 2R.
    bad = dp_pass_prob(np.array([0.5]), np.array([2.0]), 1, 1, 1.5,
                       grid=0.05)[0]
    fixed = dp_pass_prob(np.array([0.5]), np.array([0.5]), 1, 1, 1.5,
                         grid=0.05, exit_modes=("hold",))[0]
    assert bad == 1 and fixed == 0
    # Mirror-identical paths must have identical BE results at zero costs.
    sig = pd.DataFrame([dict(date=day, side=1, entry=100., R=10., t_entry=600)])
    bars = pd.DataFrame(dict(minute_of_day=[605, 610], high=[106., 101.],
                             low=[99., 99.], close=[105., 100.5]))
    long = replay(sig, {day: bars}, dict(be=0.5), 0)[0][0]
    short_sig = sig.assign(side=-1)
    mirror = bars.assign(high=200-bars.low, low=200-bars.high, close=200-bars.close)
    short = replay(short_sig, {day: mirror}, dict(be=0.5), 0)[0][0]
    assert long == 0 and short == 0.5
    # A stop touched during entry bar is entirely ignored by exit_study.replay.
    entry_bars = pd.DataFrame(dict(minute_of_day=[600, 605], open=[100., 95.], high=[101., 106.],
                                   low=[89., 95.], close=[95., 105.]))
    skipped_stop = replay(sig, {day: entry_bars}, {}, 0)[0][0]
    assert skipped_stop == 5
    # No market trades, one eval cycle, five identical accounts, $1 activation:
    # a copied outcome must charge either $0 or $5, never a partial number.
    copied = copied_accounts_sim([], [450]*5, 4500, 150, 0, 1, 0.5,
                                 horizon=5, n_sims=10000, correlated=True)
    assert copied["p25"] == -3 and copied["p75"] == -2
    return dict(impossible_one_day_pass=bad, fixed_tp_one_day_pass=fixed,
                mirror_long_BE_points=long, mirror_short_BE_points=short,
                reported_profit_ignoring_entry_bar_stop=skipped_stop,
                copied_eval_net_p25=copied["p25"], copied_eval_net_p75=copied["p75"])


def sensitivity(rth, D, tp=0.5, flat=900, trend=False, **kwargs):
    # Original bars are labelled by OPEN time. Close at 15:00 needs the 14:55
    # bar close, not the 15:00 bar close. This remains an ideal scheduled fill.
    t = trades(rth, D, or_min=30, tp_r=tp, t_exit=flat-pretests.BAR,
               last_entry=870, trend=None, **kwargs)
    if trend:
        direction = np.sign(D.prev_close-D.ma20).reindex(t.date).values
        t = t.loc[t.side.values == direction].copy()
    return t


def block_ci(t, calendar, block=20, repeats=3000):
    """Circular moving-block bootstrap of session (return, trade count) pairs.

    Interval is for mean R per trade, includes zero-trade days and serial
    clusters. It is NOT corrected for strategy selection or execution errors.
    """
    r = t.set_index("date").r_pnl.reindex(calendar).fillna(0).values
    count = pd.Series(1., index=t.date).reindex(calendar).fillna(0).values
    rng = np.random.default_rng(20260913)
    n = len(r)
    starts = rng.integers(0, n, (repeats, int(np.ceil(n/block))))
    idx = ((starts[..., None]+np.arange(block)) % n).reshape(repeats, -1)[:, :n]
    means = r[idx].sum(axis=1) / count[idx].sum(axis=1)
    return np.quantile(means, [0.025, 0.975]).tolist()


def metrics(t, D, label, symbol):
    r = t.r_pnl
    ci = block_ci(t, D.index)
    return dict(symbol=symbol, variant=label, n=len(t), mean_pts=t.pts.mean(),
                mean_R=r.mean(), WR=(r>0).mean(), t_naive=r.mean()/r.std(ddof=1)*np.sqrt(len(t)),
                ci_low=ci[0], ci_high=ci[1],
                mean_R_without_top_10=r.sort_values().iloc[:-10].mean())


def main():
    OUT.mkdir(exist_ok=True)
    evidence = {"synthetic": bug_reproductions(), "data": {}, "diagnostics": {}}
    summaries, years, funded = [], [], {}
    for symbol in ["NQ1_tv5", "ES1_tv5"]:
        df, rth, D = pretests.prep(symbol)
        cost = pretests.COST[symbol]
        file = ROOT / "data" / "parquet" / (symbol+".parquet")
        evidence["data"][symbol] = dict(bars=len(df), sessions=len(D),
            start=str(df.index.min()), end=str(df.index.max()), timezone=str(df.index.tz),
            duplicated=int(df.index.duplicated().sum()),
            invalid_ohlc=int(((df.high<df[["open","low","close"]].max(axis=1)) |
                              (df.low>df[["open","high","close"]].min(axis=1))).sum()),
            incomplete_kept_sessions=int((D.nbars != 78).sum()),
            sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        base = trades(rth, D, cost=cost)
        with_trend = trades(rth, D, trend="with", cost=cost)
        against = trades(rth, D, trend="against", cost=cost)
        m = _mfe_for(rth, D, 30, None, cost)
        evidence["diagnostics"][symbol] = dict(base_n=len(base), with_n=len(with_trend),
            against_n=len(against), duplicated_filtered_dates=len(set(with_trend.date)&set(against.date)),
            mfe_n=len(m), pnl_n=len(base), unrestricted_mfe_gt_fixed_tp=float((m>0.5).mean()))
        variants = [
            ("original TP0.5 stated15:00", base),
            ("TP0.5 cutoff15:00", sensitivity(rth,D,cost=cost)),
            ("original trend noTP stated15:55", trades(rth,D,tp_r=None,t_exit=955,trend="with",cost=cost)),
            ("trend noTP cutoff15:55", sensitivity(rth,D,tp=None,flat=955,trend=True,cost=cost)),
            ("trend TP1 cutoff15:55", sensitivity(rth,D,tp=1.,flat=955,trend=True,cost=cost)),
            ("trend noTP trail1 cutoff15:55", sensitivity(rth,D,tp=None,flat=955,trend=True,trail_r=1.,cost=cost)),
        ]
        for label, t in variants:
            summaries.append(metrics(t,D,label,symbol))
            for year, g in t.groupby(pd.to_datetime(t.date).dt.year):
                years.append(dict(symbol=symbol,variant=label,year=int(year),n=len(g),mean_R=g.r_pnl.mean()))
            if label == "trend noTP cutoff15:55":
                funded[symbol] = t.set_index("date")
                t.to_csv(OUT/(symbol+"_funded_trades.csv"),index=False)
        no_tp = variants[3][1].set_index("date")
        tp_one = variants[4][1].set_index("date")
        assert no_tp.index.equals(tp_one.index)
        difference = no_tp.reset_index().copy()
        difference.r_pnl = (no_tp.r_pnl-tp_one.r_pnl).values
        evidence["diagnostics"][symbol]["noTP_minus_TP1_mean_R"] = float(difference.r_pnl.mean())
        evidence["diagnostics"][symbol]["noTP_minus_TP1_CI"] = block_ci(difference,D.index)
        recent = no_tp[pd.to_datetime(no_tp.index).year >= 2025]
        evidence["diagnostics"][symbol]["funded_2025_2026_mean_R"] = float(recent.r_pnl.mean())
        # Fee/slippage stress: total RT point costs are scenario assumptions,
        # not a quote for any particular broker. No extra simulations needed.
        for stress_cost in ([1.25,2.,3.] if symbol.startswith("NQ") else [1.,1.5,2.]):
            t = funded[symbol].reset_index().copy()
            t.pts -= stress_cost-cost
            t.r_pnl = t.pts/t.R
            summaries.append(metrics(t,D,f"trend noTP total_cost={stress_cost}pt",symbol))
        # Actual MNQ/MES dollar drift under the existing zero-R-mean stress.
        t = funded[symbol]
        pv = 2. if symbol.startswith("NQ") else 5.
        risk = np.floor(450/(t.R*pv))*t.R*pv
        evidence["diagnostics"][symbol]["zero_mean_R_stress_mean_dollars_per_signal"] = float(((t.r_pnl-t.r_pnl.mean())*risk).mean())
    shared = funded["NQ1_tv5"].index.union(funded["ES1_tv5"].index)
    # Use all eligible dates, including sessions with neither signal.
    _,_,D = pretests.prep("NQ1_tv5")
    _,_,E = pretests.prep("ES1_tv5")
    shared = D.index.intersection(E.index)
    columns = {}
    for symbol,t in funded.items():
        pv=2. if symbol.startswith("NQ") else 5.
        columns[symbol]=(t.r_pnl*np.floor(450/(t.R*pv))*t.R*pv).reindex(shared).fillna(0)
    daily=pd.DataFrame(columns)
    evidence["portfolio"] = dict(daily_dollar_correlation=daily.corr().iloc[0,1],
        shared_sessions=len(daily), risk_cap_per_instrument=450,
        std_actual_sum=(daily.sum(axis=1)).std(),
        std_if_independent=np.sqrt((daily.std()**2).sum()))
    evidence["DST_examples"] = {
        date: str(pd.Timestamp(date+" 15:00",tz="America/New_York").tz_convert("Europe/Warsaw"))
        for date in ["2026-03-06","2026-03-09","2026-03-30","2026-10-23","2026-10-26","2026-11-02"]}
    daily.to_csv(OUT/"paired_daily_pnl.csv")
    pd.DataFrame(summaries).to_csv(OUT/"summary.csv",index=False)
    pd.DataFrame(years).to_csv(OUT/"years.csv",index=False)
    (OUT/"evidence.json").write_text(json.dumps(evidence,indent=2)+"\n")
    print(json.dumps(evidence,indent=2))
    print(pd.DataFrame(summaries).to_string(index=False))


if __name__ == "__main__":
    raise SystemExit('Historical v2 audit: saved evidence is in research/independent_audit/. To reproduce original bugs use commit 323668b. Current analysis: research/run_validated_analysis.py')
