"""Cashflow simulation of a declared account contract, not a firm's rulebook.

Uses the same sampled dates for evaluation and funded and exact copies for five
identical accounts. Every intratrade path node is monitored, even with EOD trail.
"""
import numpy as np
from numba import njit
from orb_engine import walk_account

DEFAULT=dict(drawdown=4500.,target=9000.,lock=100.,fee=250.,activation=150.,
             eval_days=5,eval_fraction=.90,reserve=50.,funded_risk=450.,
             funded_cushion_fraction=.10,cap=150,split=.90,payout_buffer=4600.,
             payout_min=500.,payout_cap=2500.,payout_days=5,winning_day=100.,
             consistency=.40,fee_budget=2000.,intraday=False,start_funded=False,
             restart=True)
KEYS=list(DEFAULT)


@njit(cache=True)
def _simulate(ep,ej,el,er,fp,fj,fl,fr,indices,c):
    D,T,lock,fee,activation,evaldays,efrac,reserve,frisk,fcush,cap,split,buffer,pmin,pcap,pdays,wday,cons,budget,intra,startfund,restart=c
    sims,horizon=indices.shape
    values=np.zeros((sims,14)); history=np.zeros((sims,horizon))
    firstpay=np.full(sims,-1,dtype=np.int64)
    for s in range(sims):
        b=0.; h=0.; cash=0.; fees=0.; attempts=0; passes=0; deaths=0; timeouts=0; payouts=0
        state=1 if startfund else 0  # 0 eval, 1 funded, 2 inactive
        new_attempt=not startfund; age=0; win_days=0; best=0.; cycle=0.
        funded_trades=0; skipped=0; last_funded_trade=-1000
        for d in range(horizon):
            if state==2:
                history[s,d]=cash-fees; continue
            if new_attempt:
                if fees+fee>budget:
                    state=2; history[s,d]=cash-fees; continue
                fees+=fee; attempts+=1; b=0.;h=0.;age=0;new_attempt=False
            date=indices[s,d]; funded=state==1; before=b
            floor=min(h-D,lock); cushion=max(0.,b-floor-reserve)
            if funded:
                risk=fr[date]; n=fl[date]
                rb=min(frisk,fcush*cushion)
            else:
                risk=er[date]; n=el[date]
                rb=efrac*cushion; age+=1
            qty=0
            if n and risk>0: qty=int(min(cap,np.floor(rb/risk)))
            if funded and n>0 and qty==0: skipped+=1
            if funded and qty>0: funded_trades+=1;last_funded_trade=d
            status=1
            if qty>0:
                if funded: status,b,h=walk_account(fp[date],fj[date],n,qty,b,h,D,1e100,intra!=0,lock)
                else: status,b,h=walk_account(ep[date],ej[date],n,qty,b,h,D,T,intra!=0,lock)
            if status==0:
                if funded: deaths+=1
                state=0 if restart else 2; new_attempt=restart!=0
                win_days=0;best=0.;cycle=0.
            elif not funded and status==2:
                passes+=1
                if fees+activation<=budget:
                    fees+=activation;state=1;b=0.;h=0.;win_days=0;best=0.;cycle=0.
                else: state=2
                # No funded trade is executed on this day's evaluation path.
            elif not funded and age>=evaldays:
                timeouts+=1;state=0 if restart else 2;new_attempt=restart!=0
            elif funded:
                profit=b-before; cycle+=profit;best=max(best,profit)
                if profit>=wday and profit>0: win_days+=1
                available=b-buffer
                if win_days>=pdays and available>=pmin and cycle>0 and best<=cons*cycle:
                    amount=min(available,pcap)
                    b-=amount;cash+=amount*split;payouts+=1
                    win_days=0;best=0.;cycle=0.
                    if firstpay[s]<0: firstpay[s]=d+1
                    if b<=min(h-D,lock):
                        deaths+=1;state=0 if restart else 2;new_attempt=restart!=0
            history[s,d]=cash-fees
        values[s]=np.array([cash,fees,cash-fees,b,attempts,passes,deaths,timeouts,payouts,1.0 if state==1 else 0.0,1.0 if state==2 else 0.0,funded_trades,skipped,1.0 if state==1 and horizon-1-last_funded_trade>=20 else 0.0])
    return values,history,firstpay


def simulate(eval_bank,funded_bank,indices,config=None):
    cfg={**DEFAULT,**(config or {})}
    if set(cfg)!=set(KEYS): raise ValueError(f'Unknown configuration keys: {set(cfg)-set(KEYS)}')
    if cfg['drawdown']<=0 or cfg['target']<=0: raise ValueError('Invalid geometry')
    if not 0<cfg['split']<=1: raise ValueError('Invalid split')
    if cfg['fee_budget']<0: raise ValueError('Negative fee budget')
    i=np.asarray(indices,dtype=np.int64)
    if i.ndim!=2 or i.min()<0 or i.max()>=len(eval_bank['lengths']) or i.max()>=len(funded_bank['lengths']):
        raise ValueError('Invalid sampled dates')
    args=[]
    for b in [eval_bank,funded_bank]:
        args.extend([np.ascontiguousarray(b['pnl']),np.ascontiguousarray(b['jumps']),
                     np.asarray(b['lengths'],dtype=np.int64),np.asarray(b['risk'],dtype=float)])
    a,h,f=_simulate(*args,i,np.array([cfg[k] for k in KEYS],dtype=float))
    names=['gross','fees','net','balances','attempts','passes','deaths','timeouts','payouts','live','inactive','funded_trades','skipped_sizing','funded_idle20']
    result={k:a[:,j] for j,k in enumerate(names)}
    result['history']=h;result['firstpay']=f
    return result
