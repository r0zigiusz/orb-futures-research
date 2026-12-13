"""Authoritative ORB v3 research engine: ordered OHLC paths, whole micro contracts.

OHLC interpolation is a declared scenario, never a claim to know tick ordering.
P&L is liquidation equity: the full round-trip friction is reserved at entry.
No trade path contains prices occurring after its exit. Cash-session features are
lagged and include scheduled early closes. No broker or external orders are sent.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit

ROOT=Path(__file__).resolve().parents[1]


def contracts(budget,risk,cap):
    return max(0,min(int(cap),int(np.floor(max(0,budget)/risk)))) if risk>0 else 0


def copy_portfolio(values,count):
    return np.asarray(values)*count


def block_indices(n,horizon,sims,block,seed):
    if not 1<=block<=n: raise ValueError('Invalid block length')
    starts=np.random.default_rng(seed).integers(0,n-block+1,(sims,int(np.ceil(horizon/block))))
    return (starts[:,:,None]+np.arange(block)).reshape(sims,-1)[:,:horizon].copy()


def trace_trade(bars,or_high,or_low,side=0,tick=.25,point_value=2.,rt_cost=3.30,
                tp=None,trail=None,be=None,flat=955,last_entry=870,order='nearest',
                time_stop=None,scale_out=False):
    """One first eligible breakout. side=0: both sides, ±1: only that side armed.

    bars: minute/open/high/low/close, labels are bar starts, fixed 5 minutes.
    HL/LH or nearest-open-extreme (TradingView-style) piecewise-linear scenarios.
    Targets use trigger-to-stop distance; friction is charged for all exit types.
    Scale-out is deliberately excluded here: fractional lots require lot paths.
    """
    if scale_out: raise ValueError('Fractional micro scale-out is not supported')
    up,down=or_high+tick,or_low-tick
    planned=or_high-or_low+tick
    if planned<=0: return None
    active=False; direction=side; entry=None; stop=None; target=None
    times=[]; pnl=[]; jumps=[]; maxfav=0.; exit_kind=None; last_price=None
    entry_time=None

    def add(t,px,gap=False):
        times.append(float(t)); pnl.append(direction*(px-entry)*point_value-rt_cost); jumps.append(gap)

    for bar in bars:
        minute,o,h,l,c=bar
        if minute>=flat: break
        if minute+5>flat: raise ValueError('Flat must align with a bar boundary')
        seq=[o,h,l,c] if order=='HL' or (order=='nearest' and abs(o-h)<abs(o-l)) else [o,l,h,c]
        if order not in ('HL','LH','nearest'): raise ValueError(order)
        # Overnight/interbar jumps have no fictitious fills at skipped prices.
        if not active:
            if minute>=last_entry: break
            if (side>=0 and o>=up) or (side<=0 and o<=down):
                direction=1 if side>=0 and o>=up else -1
                entry=o; entry_time=minute; active=True
                stop=or_low if direction==1 else or_high
                trigger=up if direction==1 else down
                target=trigger+direction*tp*planned if tp else None
                if target is not None and tick:
                    target=(np.ceil(target/tick) if direction==1 else np.floor(target/tick))*tick
                add(minute,o,True)
        else:
            if direction*(o-stop)<=0:
                add(minute,o,True); exit_kind='stop_gap'; break
            if target is not None and direction*(o-target)>=0:
                add(minute,o,True); exit_kind='tp_gap'; break
            add(minute,o,True)
        if active and target is not None and direction*(o-target)>=0:
            # A new stop entry beyond its resting TP immediately exits at open.
            exit_kind='tp_gap'; break
        for j in range(3):
            x,y=seq[j],seq[j+1]; ta=minute+j*5/3; tb=minute+(j+1)*5/3
            if not active:
                candidates=[]
                if side>=0 and x<=up<=y and y>x: candidates.append(((up-x)/(y-x),1,up))
                if side<=0 and y<=down<=x and y<x: candidates.append(((down-x)/(y-x),-1,down))
                if not candidates: continue
                f,direction,entry=min(candidates)
                entry_time=ta+f*(tb-ta)
                if entry_time>=last_entry: continue
                active=True; stop=or_low if direction==1 else or_high
                target=entry+direction*tp*planned if tp else None
                if target is not None and tick:
                    target=(np.ceil(target/tick) if direction==1 else np.floor(target/tick))*tick
                add(entry_time,entry); x=entry; ta=entry_time
            hits=[]
            if direction*(y-stop)<=0 and direction*(x-stop)>=0 and x!=y:
                hits.append(((stop-x)/(y-x),stop,'stop'))
            if target is not None and direction*(y-target)>=0 and direction*(x-target)<=0 and x!=y:
                hits.append(((target-x)/(y-x),target,'tp'))
            if hits:
                f,px,exit_kind=min(hits); add(ta+f*(tb-ta),px); break
            add(tb,y); maxfav=max(maxfav,direction*(y-entry))
        if exit_kind: break
        if active:
            last_price=c
            if time_stop is not None and minute+5-entry_time>=time_stop and or_low<=c<=or_high:
                exit_kind='time_stop'; break
            if be is not None and maxfav>=be*planned:
                stop=max(stop,entry) if direction==1 else min(stop,entry)
            if trail is not None and maxfav>trail*planned:
                level=entry+direction*(maxfav-trail*planned)
                if tick: level=(np.floor(level/tick) if direction==1 else np.ceil(level/tick))*tick
                stop=max(stop,level) if direction==1 else min(stop,level)
    if not active: return None
    if not exit_kind: exit_kind='time'
    return dict(times=np.array(times),pnl=np.array(pnl),jumps=np.array(jumps),
                net=float(pnl[-1]),risk=planned*point_value+rt_cost,R=planned,
                side=int(direction),entry=float(entry),entry_time=float(entry_time),
                exit_time=float(times[-1]),exit=exit_kind,
                mfe=max(0,max(pnl)+rt_cost)/point_value,
                mae=min(0,min(pnl)+rt_cost)/point_value,rt_cost=rt_cost)


@njit(cache=True)
def walk_account(pnl,jumps,length,quantity,balance,hwm,drawdown,target,intraday,lock):
    floor=min(hwm-drawdown,lock)
    result=balance
    for i in range(length):
        result=balance+quantity*pnl[i]
        if result<=floor:
            # Continuous crossing liquidates at floor; gaps can exceed it.
            return 0,result if jumps[i] else floor,hwm
        if result>=target:
            return 2,target,hwm
        if intraday:
            hwm=max(hwm,result); floor=min(hwm-drawdown,lock)
    hwm=max(hwm,result)
    return 1,result,hwm


def account_path(pnl,quantity,balance,hwm,drawdown,target,intraday=False,lock=100,jumps=None):
    a=np.asarray(pnl,float)
    j=np.zeros(len(a),dtype=np.bool_) if jumps is None else np.asarray(jumps,dtype=np.bool_)
    status,b,h=walk_account(a,j,len(a),quantity,balance,hwm,drawdown,target,intraday,lock)
    return dict(status=['failed','alive','passed'][status],balance=b,hwm=h)


def load_sessions(symbol):
    import pandas_market_calendars as mcal
    df=pd.read_parquet(ROOT/'data'/'parquet'/f'{symbol}_tv5.parquet')
    if df.index.tz is None: raise ValueError('Naive timestamps are not permitted')
    df=df.tz_convert('America/New_York').sort_index()
    if df.index.duplicated().any(): raise ValueError('Duplicate bars')
    schedule=mcal.get_calendar('NYSE').schedule(start_date=df.index.min().date(),end_date=df.index.max().date())
    groups={str(d):g for d,g in df.groupby(df.index.date)}
    days=[]; meta=[]
    for d,s in schedule.iterrows():
        key=str(d.date()); g=groups.get(key)
        start=s.market_open.tz_convert('America/New_York'); end=s.market_close.tz_convert('America/New_York')
        expected=pd.date_range(start,end,freq='5min',inclusive='left')
        if g is None: segment=pd.DataFrame(columns=df.columns,index=expected)
        else: segment=g.reindex(expected)
        valid=not segment[['open','high','low','close']].isna().any().any()
        a=np.column_stack([segment.index.hour*60+segment.index.minute,segment[['open','high','low','close']].values])
        days.append(a)
        meta.append(dict(date=key,valid=valid,full=len(expected)==78,
                         close=segment.close.iloc[-1] if valid else np.nan,
                         open=segment.open.iloc[0] if valid else np.nan,
                         high=segment.high.max() if valid else np.nan,
                         low=segment.low.min() if valid else np.nan,
                         volume=segment.volume.iloc[:6].sum() if valid else np.nan))
    m=pd.DataFrame(meta).set_index('date')
    m['prev_close']=m.close.shift(1); m['ma20']=m.close.rolling(20).mean().shift(1)
    tr=pd.concat([m.high-m.low,(m.high-m.prev_close).abs(),(m.low-m.prev_close).abs()],axis=1).max(axis=1)
    tr=tr.where(m.valid)
    m['atr']=tr.rolling(14).mean().shift(1)
    m['relvol']=m.volume/m.volume.rolling(20).median().shift(1)
    m['trend']=np.sign(m.prev_close-m.ma20)
    return days,m


def build_bank(days,meta,variant,point_value=2,rt_cost=3.3,order='nearest'):
    rows=[]; traces=[]
    for a,(date,m) in zip(days,meta.iterrows()):
        t=None
        if m.valid and m.full and np.isfinite(m.atr) and np.isfinite(m.ma20):
            o=a[a[:,0]<600]; orh,orl=o[:,2].max(),o[:,3].min()
            side=int(m.trend) if variant.get('trend',False) else 0
            allowed=not variant.get('trend',False) or side!=0
            if variant.get('relvol') is not None: allowed &= m.relvol>=variant['relvol']
            if allowed:
                t=trace_trade(a[a[:,0]>=600],orh,orl,side=side,point_value=point_value,
                              rt_cost=rt_cost,order=order,tp=variant.get('tp'),
                              trail=variant.get('trail'),flat=variant.get('flat',955),
                              time_stop=variant.get('time_stop'))
        traces.append(t)
        row=dict(date=date,traded=t is not None,net=0.,r=0.,risk=0.,side=0,
                 entry_time=np.nan,exit_time=np.nan,exit='none',mfe=0.,mae=0.,R=np.nan)
        if t is not None:
            for k in ['net','risk','side','entry_time','exit_time','exit','mfe','mae','R']: row[k]=t[k]
            row['r']=t['net']/(t['R']*point_value)
        rows.append(row)
    width=max([len(t['pnl']) for t in traces if t is not None]+[1])
    pnl=np.zeros((len(traces),width)); jumps=np.zeros_like(pnl,dtype=np.bool_)
    lengths=np.zeros(len(traces),dtype=np.int64); risk=np.zeros(len(traces))
    for i,t in enumerate(traces):
        if t is not None:
            n=len(t['pnl']); lengths[i]=n; pnl[i,:n]=t['pnl']; jumps[i,:n]=t['jumps'];risk[i]=t['risk']
    return dict(pnl=pnl,jumps=jumps,lengths=lengths,risk=risk,table=pd.DataFrame(rows))
