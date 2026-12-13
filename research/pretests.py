"""
Empirical pre-tests of the pre-registered candidate rules on free 1-min CFD proxies
(SPX500_USD ~ ES, NAS100_USD ~ NQ, XAU_USD ~ GC; 2005–2020-05; see data_loader.py).

Everything reported NET of an ES/NQ/GC-equivalent round-trip cost (commission + 1 tick
slippage per side) expressed in index points:  SPX 0.625, NAS 0.75, XAU 0.30.
Signals are evaluated at bar closes; fills at the next bar's open where relevant.
Times are America/New_York. Session = RTH 09:30–16:00; prev_close = last RTH close.

Usage: python research/pretests.py SPX500_USD > research/results_pretests_SPX500.md
"""
from __future__ import annotations
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, "research")
from data_loader import get

class _Cost(dict):
    """cost in points per round trip; lookup by exact name or by prefix (e.g. 'NQ1_tv5' -> 'NQ1')."""
    _prefix = {"SPX500": 0.625, "SPXUSD": 0.625, "NAS100": 0.75, "XAU": 0.30,
               "ES1": 0.625, "MES1": 0.625, "NQ1": 0.75, "MNQ1": 0.75, "GC1": 0.30, "MGC1": 0.30}
    def __getitem__(self, k):
        for pre, v in self._prefix.items():
            if k.startswith(pre):
                return v
        raise KeyError(k)
COST = _Cost()
BAR = 1   # bar size in minutes of the loaded data (set by prep)


def prep(name, bar: int | None = None):
    """Load parquet; optionally resample 1-min data to `bar` minutes (control experiments).
    All time-of-day thresholds are bar-open based and scaled by the detected bar size."""
    global BAR
    df = get(name)
    if bar and bar > 1:
        df = df.resample(f"{bar}min", label="left", closed="left").agg(
            {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna(subset=["open"])
    diffs = pd.Series(df.index[1:] - df.index[:-1]).dt.total_seconds() / 60
    BAR = int(max(1, round(diffs[diffs > 0].mode().iloc[0])))
    mod = df.index.hour * 60 + df.index.minute
    df = df.assign(minute_of_day=mod, date=df.index.date)
    rth = df[(df.minute_of_day >= 570) & (df.minute_of_day < 960)]
    g = rth.groupby("date")
    D = pd.DataFrame({
        "open": g.open.first(), "high": g.high.max(), "low": g.low.min(), "close": g.close.last(),
        "nbars": g.size(), "vol": g.volume.sum(),
    })
    D = D[D.nbars >= 0.77 * 390 / BAR]          # drop half sessions / broken days
    D["prev_close"] = D.close.shift(1)
    tr = np.maximum(D.high - D.low, np.maximum((D.high - D.prev_close).abs(), (D.low - D.prev_close).abs()))
    D["atr"] = tr.rolling(14).mean().shift(1)   # ATR of previous 14 days (known at open)
    D["range"] = D.high - D.low
    D["nr7"] = (D.range.shift(1) <= D.range.shift(1).rolling(7).min())  # yesterday narrowest of 7
    D["inside"] = (D.high.shift(1) <= D.high.shift(2)) & (D.low.shift(1) >= D.low.shift(2))
    D["ma20"] = D.close.rolling(20).mean().shift(1)
    D["rv20"] = (D.range / D.prev_close).rolling(20).mean().shift(1)
    D["rv_terc"] = pd.qcut(D.rv20.rank(method="first"), 3, labels=[0, 1, 2]).astype(float)
    # price at/before given minutes
    for t, lab in [(575, "p0935"), (585, "p0945"), (600, "p1000"), (630, "p1030"), (690, "p1130"),
                   (750, "p1230"), (870, "p1430"), (930, "p1530")]:
        D[lab] = rth[rth.minute_of_day <= t - BAR].groupby("date").close.last()
    D["p1559"] = rth.groupby("date").close.last()
    # first-15-min volume vs 20-day median
    v15 = rth[rth.minute_of_day < 585].groupby("date").volume.sum()
    D["v15"] = v15
    D["relvol"] = D.v15 / D.v15.rolling(20).median().shift(1)
    # overnight: bars from 18:00 prev calendar day to 09:29 -> attach to session date
    on = df[(df.minute_of_day >= 1080) | (df.minute_of_day < 570)].copy()
    on_date = pd.to_datetime(on.index.date)
    on_date = on_date.where(on.minute_of_day < 570, on_date + pd.Timedelta(days=1))
    # map to next available session date
    sess = pd.Series(pd.to_datetime(list(D.index)))
    idx = np.searchsorted(sess.values, on_date.values)
    ok = idx < len(sess)
    on = on[ok]; on["sdate"] = sess.values[idx[ok]]
    og = on.groupby("sdate")
    ON = pd.DataFrame({"on_high": og.high.max(), "on_low": og.low.min()})
    ON.index = ON.index.date
    D = D.join(ON)
    # 02:00-05:00 ET window return (NY Fed overnight drift check)
    w = df[(df.minute_of_day >= 120) & (df.minute_of_day < 300)]
    wg = w.groupby("date")
    D["r_0205"] = (wg.close.last() - wg.open.first())
    D["year"] = pd.to_datetime(D.index).year
    return df, rth, D


COST_NOW = 0.0


def stats(x: pd.Series, label: str, by_year: pd.Series | None = None):
    x = x.dropna()
    n = len(x)
    if n == 0:
        return f"| {label} | 0 | — | — | — | — | — |"
    m, s = x.mean(), x.std(ddof=1)
    t = m / (s / np.sqrt(n)) if s > 0 else np.nan
    wr = (x > 0).mean()
    pos_years = ""
    if by_year is not None:
        yy = x.groupby(by_year.loc[x.index]).mean()
        pos_years = f"{(yy > 0).sum()}/{len(yy)}"
    return f"| {label} | {n} | {m:+.3f} | {m + COST_NOW:+.3f} | {t:+.2f} | {wr:.0%} | {pos_years} |"


HDR = "| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 |\n|---|---|---|---|---|---|---|"


def test_late_day(D, cost, out):
    out.append("\n### T1 — Late-day momentum (Gao 2018 / Baltussen 2021)\n")
    out.append("Position at 15:30 in the sign of the day's move, flat 15:59. Net of cost.\n")
    out.append(HDR)
    yr = D.year
    for label, ref in [("sign(15:30 − prev close)", "pc"), ("sign(15:30 − 09:30 open)", "op"),
                       ("sign(10:00 − prev close) [Gao first-30-min]", "gao")]:
        if ref == "gao":
            sig = np.sign(D.p1000 - D.prev_close)
        else:
            sig = np.sign(D.p1530 - (D.prev_close if ref == "pc" else D.open))
        pnl = sig * (D.p1559 - D.p1530) - cost
        out.append(stats(pnl, label, yr))
        if ref == "pc":
            mv = (D.p1530 - D.prev_close).abs() / D.atr
            for k in [0.3, 0.5, 0.8]:
                out.append(stats(pnl[mv > k], f"  … only if |move| > {k}·ATR", yr))
            for tc in [0, 1, 2]:
                out.append(stats(pnl[D.rv_terc == tc], f"  … RV tercile {tc}", yr))
            out.append(stats(pnl[(mv > 0.5) & (D.rv_terc == 2)], "  … |move|>0.5·ATR & high-vol tercile", yr))
            KEEP["lateday |move|>0.5ATR"] = pnl[mv > 0.5]
            KEEP["lateday RV terc2"] = pnl[D.rv_terc == 2]


def path_exit(rth_day, t_entry, side, stop_px, target_px, t_exit):
    """Walk 1-min bars from t_entry (exclusive) to t_exit; return exit price (pessimistic: stop before target)."""
    seg = rth_day[(rth_day.minute_of_day > t_entry) & (rth_day.minute_of_day <= t_exit)]
    if len(seg) == 0:
        return np.nan
    hi, lo, cl = seg.high.values, seg.low.values, seg.close.values
    for i in range(len(seg)):
        if side > 0:
            if stop_px is not None and lo[i] <= stop_px:
                return stop_px
            if target_px is not None and hi[i] >= target_px:
                return target_px
        else:
            if stop_px is not None and hi[i] >= stop_px:
                return stop_px
            if target_px is not None and lo[i] <= target_px:
                return target_px
    return cl[-1]


def test_open_reversal(rth, D, cost, out):
    out.append("\n### T2 — Opening-move reversal (Grant–Wolf–Yu 2005; MR-1)\n")
    out.append("m = (10:00 price − prev close)/ATR. |m| > k → fade at 10:00. Exits: time 12:30, or touch of prev close (limit) else 12:30. Stop 1.5·ATR/4 from entry (catastrophic). Net of cost.\n")
    out.append(HDR)
    days = {d: g for d, g in rth.groupby("date")}
    yr = D.year
    for k in [0.4, 0.6, 0.8]:
        for exit_mode in ["time", "touch"]:
            res = {}
            for d, row in D.iterrows():
                if d not in days or np.isnan(row.atr) or np.isnan(row.p1000):
                    continue
                m = (row.p1000 - row.prev_close) / row.atr
                if abs(m) < k:
                    continue
                side = -1 if m > 0 else 1
                entry = row.p1000
                stop = entry - side * 1.5 * row.atr / 4
                target = row.prev_close if exit_mode == "touch" else None
                ex = path_exit(days[d], 600, side, stop, target, 750)
                res[d] = side * (ex - entry) - cost
            s = pd.Series(res)
            out.append(stats(s, f"k={k}, exit={exit_mode}", yr))
            if exit_mode == "touch" and k == 0.6:
                for tc in [0, 1, 2]:
                    out.append(stats(s[D.rv_terc.reindex(s.index) == tc], f"  … RV tercile {tc}", yr))
                trend_ok = (np.sign(D.prev_close - D.ma20).reindex(s.index) == np.sign(D.prev_close - D.p1000).reindex(s.index))
                out.append(stats(s[trend_ok], "  … fade only towards 20-d trend", yr))
                out.append(stats(s[~trend_ok], "  … fade against 20-d trend", yr))


def test_gap(rth, D, cost, out):
    out.append("\n### T3 — Opening gap: fill statistics and gap fade (MR-2)\n")
    g = (D.open - D.prev_close) / D.atr
    days = {d: g_ for d, g_ in rth.groupby("date")}
    fill1030 = {}; fillclose = {}; pnl = {}
    for d, row in D.iterrows():
        if d not in days or np.isnan(g.get(d, np.nan)):
            continue
        gg = g[d]
        if abs(gg) < 0.1:
            continue
        seg = days[d]
        side = -1 if gg > 0 else 1                     # fade
        tgt = row.prev_close
        s1030 = seg[seg.minute_of_day <= 630]
        fill1030[d] = (s1030.low.min() <= tgt) if gg > 0 else (s1030.high.max() >= tgt)
        fillclose[d] = (seg.low.min() <= tgt) if gg > 0 else (seg.high.max() >= tgt)
        stop = row.open - side * abs(row.open - tgt)   # 1× gap beyond open
        ex = path_exit(seg, 570, side, stop, tgt, 630)
        pnl[d] = side * (ex - row.open) - cost
    f1, fc, p = pd.Series(fill1030), pd.Series(fillclose), pd.Series(pnl)
    gabs = g.abs().reindex(f1.index)
    yr = D.year
    KEEP["gap fade |gap|>0.75"] = p[gabs >= 0.75]
    KEEP["gap fade 0.25-0.75"] = p[(gabs >= 0.25) & (gabs < 0.75)]
    for tc in [0, 1, 2]:
        out.append(stats(p[(gabs >= 0.75) & (D.rv_terc.reindex(p.index) == tc)], f"  … |gap|>0.75 & RV tercile {tc}", yr))
    out.append("| |gap|/ATR bucket | n | P(fill by 10:30) | P(fill by close) |\n|---|---|---|---|")
    for lo, hi in [(0.1, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0), (1.0, 9)]:
        m = (gabs >= lo) & (gabs < hi)
        out.append(f"| {lo}–{hi} | {m.sum()} | {f1[m].mean():.0%} | {fc[m].mean():.0%} |")
    out.append("\nGap fade at 09:30 open, target prev close, stop 1×gap, time exit 10:30. Net of cost.\n")
    out.append(HDR)
    yr = D.year
    for lo, hi in [(0.1, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 9)]:
        m = (gabs >= lo) & (gabs < hi)
        out.append(stats(p[m], f"|gap| in [{lo},{hi})·ATR", yr))
    m = (gabs >= 0.25) & (gabs < 0.75)
    trend = np.sign(D.prev_close - D.ma20).reindex(p.index)
    out.append(stats(p[m & (np.sign(g.reindex(p.index)) != trend)], "  … [0.25,0.75) & gap against 20-d trend", yr))
    out.append(stats(p[m & (np.sign(g.reindex(p.index)) == trend)], "  … [0.25,0.75) & gap with 20-d trend", yr))


def test_orb(rth, D, cost, out, name):
    out.append("\n### T4 — Opening range breakout (ORB-1/2/4, Zarattini 5-min)\n")
    out.append("First breakout (1-min high/low beyond OR) after the OR until 14:30 (90-min OR: until 15:30); fill at OR level + 1 tick already in cost; stop = opposite side of OR (capped at 1·ATR); exit stop or 15:59. One trade/day. Net of cost. 'R' = stop distance.\n")
    days = {d: g for d, g in rth.groupby("date")}
    yr = D.year
    for orlen in [5, 15, 30, 90]:
        out.append(f"\n**OR = {orlen} min**\n")
        out.append("| Rule | n | mean net (pts) | mean gross | t (net) | WR | years>0 | mean net (R) |\n|---|---|---|---|---|---|---|---|")
        res = {}; resR = {}; feat = {}
        for d, row in D.iterrows():
            if d not in days or np.isnan(row.atr):
                continue
            seg = days[d]
            o = seg[seg.minute_of_day < 570 + orlen]
            if len(o) < 0.6 * orlen / BAR:
                continue
            orh, orl = o.high.max(), o.low.min()
            width = orh - orl
            if width <= 0 or width > row.atr:
                continue
            after = seg[(seg.minute_of_day >= 570 + orlen) & (seg.minute_of_day <= (930 if orlen == 90 else 870))]
            br = np.where((after.high.values > orh) | (after.low.values < orl))[0]
            if len(br) == 0:
                continue
            i = br[0]
            side = 1 if after.high.values[i] > orh else -1
            entry = orh if side > 0 else orl
            stop = orl if side > 0 else orh
            t_entry = after.minute_of_day.values[i]
            ex = path_exit(seg, t_entry, side, stop, None, 959)
            pnl = side * (ex - entry) - cost
            res[d] = pnl; resR[d] = pnl / width
            feat[d] = dict(side=side, width=width / row.atr, t_entry=t_entry)
        s = pd.Series(res); sR = pd.Series(resR); F = pd.DataFrame(feat).T
        def row_(x, lab):
            base = stats(x, lab, yr)
            r = sR.reindex(x.dropna().index).mean()
            return base + f" {r:+.3f} |"
        out.append(row_(s, "all"))
        out.append(row_(s[F.side == 1], "  longs"))
        out.append(row_(s[F.side == -1], "  shorts"))
        out.append(row_(s[D.nr7.reindex(s.index).fillna(False)], "  prev day NR7"))
        out.append(row_(s[D.inside.reindex(s.index).fillna(False)], "  prev day inside"))
        for tc in [0, 1, 2]:
            out.append(row_(s[D.rv_terc.reindex(s.index) == tc], f"  RV tercile {tc}"))
        out.append(row_(s[F.width < 0.25], "  OR width < 0.25·ATR"))
        out.append(row_(s[F.width >= 0.25], "  OR width ≥ 0.25·ATR"))
        trend = np.sign(D.prev_close - D.ma20).reindex(s.index)
        out.append(row_(s[F.side == trend], "  breakout with 20-d trend"))
        out.append(row_(s[F.side != trend], "  breakout against 20-d trend"))
        out.append(row_(s[F.t_entry < 630], "  entry before 10:30"))
        out.append(row_(s[F.t_entry >= 630], "  entry after 10:30"))
        if name != "SPXUSD_hist":
            rv = D.relvol.reindex(s.index)
            out.append(row_(s[rv > 1.2], "  first-15-min volume > 1.2× median"))
            out.append(row_(s[rv <= 1.2], "  first-15-min volume ≤ 1.2× median"))
        # gap-and-go
        gap = ((D.open - D.prev_close) / D.atr).reindex(s.index)
        gg = s[(gap.abs() > 0.5) & (np.sign(gap) == F.side)]
        out.append(row_(gg, "  gap > 0.5·ATR, breakout in gap direction"))
        KEEP[f"ORB{orlen} gap-and-go"] = gg
        if orlen == 5:
            KEEP["ORB5 width>=0.25ATR"] = s[F.width >= 0.25]
        if orlen == 90:
            KEEP["ORB90 all"] = s


def test_drive_continuation(rth, D, cost, out):
    out.append("\n### T8 — Opening-drive continuation (exploratory, suggested by T6 paths)\n")
    out.append("m = (10:00 − prev close)/ATR; |m| > k → enter WITH the move at 10:00; stop 0.5·ATR from entry; exit 15:30 or 15:59. Net of cost.\n")
    out.append(HDR)
    days = {d: g for d, g in rth.groupby("date")}
    yr = D.year
    for k in [0.4, 0.6, 0.8]:
        for t_exit, lab in [(930, "15:30"), (959, "15:59")]:
            res = {}
            for d, row in D.iterrows():
                if d not in days or np.isnan(row.atr) or np.isnan(row.p1000):
                    continue
                m = (row.p1000 - row.prev_close) / row.atr
                if abs(m) < k:
                    continue
                side = 1 if m > 0 else -1
                entry = row.p1000
                stop = entry - side * 0.5 * row.atr
                ex = path_exit(days[d], 600, side, stop, None, t_exit)
                res[d] = side * (ex - entry) - cost
            sr = pd.Series(res)
            out.append(stats(sr, f"k={k}, exit {lab}", yr))
            if k == 0.6 and t_exit == 930:
                KEEP["drive k0.6 exit15:30"] = sr
                for tc in [0, 1, 2]:
                    out.append(stats(sr[D.rv_terc.reindex(sr.index) == tc], f"  … RV tercile {tc}", yr))
                trend = np.sign(D.prev_close - D.ma20).reindex(sr.index)
                side_s = np.sign((D.p1000 - D.prev_close).reindex(sr.index))
                out.append(stats(sr[side_s == trend], "  … move with 20-d trend", yr))
                out.append(stats(sr[side_s != trend], "  … move against 20-d trend", yr))
                out.append(stats(sr[side_s > 0], "  … longs", yr))
                out.append(stats(sr[side_s < 0], "  … shorts", yr))


def test_ib_and_smallgap(rth, D, cost, out):
    out.append("\n### T9 — Initial-balance (09:30–10:30) single-break continuation (A9 spec)\n")
    out.append("Entry: first 1-min close beyond IB high/low between 10:30 and 14:30; stop = opposite IB side (cap 1·ATR); exits: target 0.75×IB, or hold to 15:55. Filter IB ≤ 1.2·ATR. Side filter: open vs overnight midpoint. Net of cost.\n")
    out.append(HDR)
    days = {d: g for d, g in rth.groupby("date")}
    yr = D.year
    resT, resH, feat = {}, {}, {}
    for d, row in D.iterrows():
        if d not in days or np.isnan(row.atr):
            continue
        seg = days[d]
        ib = seg[seg.minute_of_day < 630]
        if len(ib) < 0.66 * 60 / BAR:
            continue
        ibh, ibl = ib.high.max(), ib.low.min(); w = ibh - ibl
        if w <= 0 or w > 1.2 * row.atr:
            continue
        after = seg[(seg.minute_of_day >= 630) & (seg.minute_of_day <= 870)]
        br = np.where((after.close.values > ibh) | (after.close.values < ibl))[0]
        if len(br) == 0:
            continue
        i = br[0]; side = 1 if after.close.values[i] > ibh else -1
        entry = after.close.values[i]; t_entry = after.minute_of_day.values[i]
        stop = ibl if side > 0 else ibh
        if abs(entry - stop) > row.atr:
            stop = entry - side * row.atr
        tgt = entry + side * 0.75 * w
        exT = path_exit(seg, t_entry, side, stop, tgt, 955)
        exH = path_exit(seg, t_entry, side, stop, None, 955)
        resT[d] = side * (exT - entry) - cost; resH[d] = side * (exH - entry) - cost
        on_mid = (row.on_high + row.on_low) / 2 if not np.isnan(row.on_high) else np.nan
        feat[d] = dict(side=side, on_side=np.sign(row.open - on_mid) if not np.isnan(on_mid) else 0, w=w / row.atr)
    sT, sH, F = pd.Series(resT), pd.Series(resH), pd.DataFrame(feat).T
    out.append(stats(sT, "target 0.75×IB", yr)); out.append(stats(sH, "hold to 15:55", yr))
    out.append(stats(sT[F.side == F.on_side], "  target, break in direction of open-vs-ON-midpoint", yr))
    out.append(stats(sH[F.side == F.on_side], "  hold, break in direction of open-vs-ON-midpoint", yr))
    out.append(stats(sT[F.side != F.on_side], "  target, break against ON-midpoint side", yr))
    for tc in [0, 1, 2]:
        out.append(stats(sH[D.rv_terc.reindex(sH.index) == tc], f"  hold, RV tercile {tc}", yr))
    out.append(stats(sH[F.w < 0.5], "  hold, IB < 0.5·ATR")); out.append(stats(sH[F.w >= 0.5], "  hold, IB ≥ 0.5·ATR"))
    KEEP["IB break hold"] = sH; KEEP["IB break target0.75"] = sT

    out.append("\n### T10 — Small-gap fill inside prior range (A8/A9 spec)\n")
    out.append("|gap| < 0.3·ATR AND 09:30 open inside prior day's RTH high–low → fade at 09:31 toward prev close; target prev close; stop 1×gap (min 0.1·ATR); time exit 12:00. Net of cost.\n")
    out.append(HDR)
    res = {}; res2 = {}
    for d, row in D.iterrows():
        if d not in days or np.isnan(row.atr):
            continue
        prev = D.shift(1).loc[d] if d in D.index else None
        gap = row.open - row.prev_close
        if abs(gap) < 0.05 * row.atr or abs(gap) >= 0.3 * row.atr:
            continue
        ph, pl = D.high.shift(1).get(d, np.nan), D.low.shift(1).get(d, np.nan)
        inside = (row.open <= ph) and (row.open >= pl)
        seg = days[d]
        e = seg[seg.minute_of_day >= 571]
        if len(e) == 0:
            continue
        entry = e.open.values[0]; side = -1 if gap > 0 else 1
        stopd = max(abs(gap), 0.1 * row.atr); stop = entry - side * stopd
        ex = path_exit(seg, 571, side, stop, row.prev_close, 720)
        pnl = side * (ex - entry) - cost
        (res if inside else res2)[d] = pnl
    s1, s2 = pd.Series(res), pd.Series(res2)
    out.append(stats(s1, "inside prior range", yr)); out.append(stats(s2, "outside prior range (control)", yr))
    for tc in [0, 1, 2]:
        out.append(stats(s1[D.rv_terc.reindex(s1.index) == tc], f"  inside, RV tercile {tc}", yr))
    KEEP["smallgap fill inside"] = s1


def test_event_paths(D, out):
    out.append("\n### T6 — Event study: mean signed path after a large opening gap and after a large 10:00 move (ATR units, + = continuation of the move)\n")
    cols = ["p0935", "p0945", "p1000", "p1030", "p1130", "p1230", "p1430", "p1530", "p1559"]
    g = (D.open - D.prev_close) / D.atr
    out.append("| condition | n | " + " | ".join(c[1:] for c in cols) + " |\n|---|---|" + "---|" * len(cols))
    for lab, m in [("|gap| 0.25–0.5", (g.abs() >= 0.25) & (g.abs() < 0.5)), ("|gap| 0.5–0.75", (g.abs() >= 0.5) & (g.abs() < 0.75)),
                   ("|gap| 0.75–1.0", (g.abs() >= 0.75) & (g.abs() < 1.0)), ("|gap| > 1.0", g.abs() >= 1.0)]:
        sub = D[m]; sg = np.sign(g[m])
        vals = [((sub[c] - sub.open) * sg / sub.atr).mean() for c in cols]
        out.append(f"| gap {lab} ATR (vs 09:30 open) | {m.sum()} | " + " | ".join(f"{v:+.3f}" for v in vals) + " |")
    mv = (D.p1000 - D.prev_close) / D.atr
    for lab, m in [("|m10| 0.4–0.6", (mv.abs() >= 0.4) & (mv.abs() < 0.6)), ("|m10| 0.6–1.0", (mv.abs() >= 0.6) & (mv.abs() < 1.0)), ("|m10| > 1.0", mv.abs() >= 1.0)]:
        sub = D[m]; sg = np.sign(mv[m])
        vals = [((sub[c] - sub.p1000) * sg / sub.atr).mean() for c in cols]
        out.append(f"| 10:00 move {lab} ATR (vs 10:00 price) | {m.sum()} | " + " | ".join(f"{v:+.3f}" for v in vals) + " |")


def per_year_table(series_dict: dict, D, out, title):
    out.append(f"\n### {title} — by year (mean net pts / n)\n")
    keys = list(series_dict)
    out.append("| year | " + " | ".join(keys) + " |\n|---|" + "---|" * len(keys))
    years = sorted(D.year.unique())
    for y in years:
        cells = []
        for k in keys:
            s_ = series_dict[k]; s_ = s_[D.year.reindex(s_.index) == y].dropna()
            cells.append(f"{s_.mean():+.2f} / {len(s_)}" if len(s_) else "—")
        out.append(f"| {y} | " + " | ".join(cells) + " |")


def test_overnight(D, out):
    out.append("\n### T5 — Overnight vs intraday, and the 02:00–05:00 ET window, by year (points, mean per day)\n")
    on = (D.open - D.prev_close); intra = (D.close - D.open)
    tab = pd.DataFrame({"overnight": on, "intraday": intra, "02-05 ET": D.r_0205}).groupby(D.year).agg(["mean", "count"])
    out.append("| year | overnight mean | intraday mean | 02:00–05:00 mean | n |\n|---|---|---|---|---|")
    for y, r in tab.iterrows():
        out.append(f"| {y} | {r[('overnight','mean')]:+.2f} | {r[('intraday','mean')]:+.2f} | {r[('02-05 ET','mean')]:+.2f} | {int(r[('overnight','count')])} |")


KEEP = {}


def main(name, bar=None):
    global COST_NOW
    df, rth, D = prep(name, bar)
    cost = COST[name]
    COST_NOW = cost
    out = [f"# Pre-tests on {name} ({BAR}-min bars), {D.index.min()} → {D.index.max()}, {len(D)} sessions, cost {cost} pts RT\n",
           "Numbers are NET of cost. 'years>0' = number of calendar years with positive mean. CFD proxy caveat applies.\n"]
    test_late_day(D, cost, out)
    test_open_reversal(rth, D, cost, out)
    test_gap(rth, D, cost, out)
    test_orb(rth, D, cost, out, name)
    test_event_paths(D, out)
    test_drive_continuation(rth, D, cost, out)
    test_ib_and_smallgap(rth, D, cost, out)
    per_year_table(KEEP, D, out, "T7 — Candidate rules")
    test_overnight(D, out)
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)   # python pretests.py NAME [bar_minutes]
