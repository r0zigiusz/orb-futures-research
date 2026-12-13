"""Compatibility adapter to the ordered v3 engine.

All times are actual ET boundaries. Funded trend arms only the eligible side.
The old P&L + unrestricted MFE evaluation API is intentionally retired.
Run research/run_validated_analysis.py for the current reproducible analysis.
"""
import numpy as np
import pandas as pd
import pretests
from orb_engine import trace_trade


def trades(rth,D,or_min=30,tp_r=.5,t_exit=900,last_entry=870,be_r=None,
           trail_r=None,width_cap_atr=None,trend=None,cost=.75,optimistic=False,
           order='nearest'):
    if pretests.BAR!=5:
        raise ValueError('v3 adapter requires 5-minute bars; use an explicit lower-timeframe engine otherwise')
    if optimistic:
        raise ValueError('An optimistic bound is not identifiable from OHLC. Use order=HL or LH scenarios.')
    rows=[]
    days={d:g for d,g in rth.groupby('date')}
    for d,row in D.iterrows():
        g=days.get(d)
        if g is None or not np.isfinite(row.atr): continue
        if trend and not np.isfinite(row.ma20): continue
        opening=g[(g.minute_of_day>=570)&(g.minute_of_day<570+or_min)]
        if len(opening)!=or_min//5: continue
        h,l=opening.high.max(),opening.low.min()
        if width_cap_atr is not None and h-l>width_cap_atr*row.atr: continue
        side=0 if trend is None else int(np.sign(row.prev_close-row.ma20))
        if trend=='against': side=-side
        if trend and not side: continue
        after=g[g.minute_of_day>=570+or_min]
        a=after[['minute_of_day','open','high','low','close']].to_numpy()
        t=trace_trade(a,h,l,side=side,point_value=1,rt_cost=cost,tp=tp_r,
                      trail=trail_r,be=be_r,flat=t_exit,last_entry=last_entry,order=order)
        if t is not None:
            rows.append(dict(date=d,side=t['side'],R=t['R'],r_pnl=t['net']/t['R'],
                             pts=t['net'],exit=t['exit'],hold=t['exit_time']-t['entry_time'],
                             t_entry=t['entry_time'],mfe_R=t['mfe']/t['R'],mae_R=t['mae']/t['R']))
    return pd.DataFrame(rows,columns=['date','side','R','r_pnl','pts','exit','hold','t_entry','mfe_R','mae_R'])


def _mfe_for(rth,D,or_min,trend,cost):
    t=trades(rth,D,or_min=or_min,trend=trend,cost=cost,tp_r=None,t_exit=955)
    return t.mfe_R.to_numpy()  # bounded by the actual stop/time exit; not an account API


def dp_compare(name):
    raise RuntimeError('Audited v2 model retired. Use prop_engine with ordered paths.')


if __name__=='__main__':
    raise SystemExit('Run: .venv/bin/python research/run_validated_analysis.py')
