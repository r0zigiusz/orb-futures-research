"""DST sanity checks for the NQ 5-min dataset and for the '21:00 Warsaw' exit."""
from __future__ import annotations
import sys
import pandas as pd
sys.path.insert(0, "research")
from data_loader import get

df = get(sys.argv[1] if len(sys.argv) > 1 else "NQ1_tv5")
mod = df.index.hour * 60 + df.index.minute
rth = df[(mod >= 570) & (mod < 960)]
g = rth.groupby(rth.index.date)
cnt = g.size()
first = g.apply(lambda x: x.index[0].strftime("%H:%M"))
last = g.apply(lambda x: x.index[-1].strftime("%H:%M"))
print("## RTH session integrity (bars are 5-min, full session = 78 bars)\n")
print("bars/session value counts:", dict(cnt.value_counts().head(6)))
print("first RTH bar timestamps (ET):", dict(first.value_counts().head(4)))
print("last  RTH bar timestamps (ET):", dict(last.value_counts().head(4)))
full = cnt[cnt == 78]
print(f"full sessions: {len(full)} / {len(cnt)}")
# sessions around US DST switches
for y in range(2022, 2027):
    for label, dates in [("US spring", pd.date_range(f"{y}-03-10", f"{y}-03-16")),
                         ("US autumn", pd.date_range(f"{y}-11-01", f"{y}-11-08"))]:
        sub = cnt[[d for d in dates.date if d in cnt.index]]
        if len(sub):
            print(f"  {label} {y}: bars/session {list(sub.values)} on {[str(d) for d in sub.index]}")

print("\n## '15:00 ET' vs Warsaw wall clock (US and EU DST switch on different dates)\n")
probe = pd.to_datetime(["2026-01-15", "2026-03-10", "2026-03-25", "2026-06-15",
                        "2026-10-28", "2026-11-04", "2026-12-15"])
rows = []
for d in probe:
    t_et = pd.Timestamp(f"{d.date()} 15:00", tz="America/New_York")
    rows.append((str(d.date()), t_et.tz_convert("Europe/Warsaw").strftime("%H:%M"),
                 pd.Timestamp(f"{d.date()} 16:00", tz="America/New_York").tz_convert("Europe/Warsaw").strftime("%H:%M")))
print("| date | 15:00 ET = Warsaw | 16:00 ET (RTH close) = Warsaw |\n|---|---|---|")
for r in rows:
    print(f"| {r[0]} | {r[1]} | {r[2]} |")
