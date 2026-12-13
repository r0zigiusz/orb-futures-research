"""One eval attempt -> first standard funded account payout. Not a full business/lifetime model.
Fees and mechanics sourced separately. Firm discretion and real fills are not modeled.
"""
import numpy as np
from numba import njit

@njit(cache=True)
def _cycle(ep,ej,el,er,fp,fj,fl,fr,idx,c):
 D,T,fee,act,frac,reserve,risk,beta,ecap,fcap,wmin,pcap,pmin,wire,split,gcap,dll,start=c
 out=np.zeros((len(idx),9))
 for s in range(len(idx)):
  b=0.;h=0.;passed=0.;cash=0.;fees=0. if start else fee;dead=0.;payday=0.;timeout=0.;trades=0.
  funded=start!=0;wins=0
  for d in range(idx.shape[1]):
   i=idx[s,d];before=b;floor=min(h-D,0.)
   cushion=max(0.,b-floor-reserve)
   rb=min(risk,beta*cushion) if funded else frac*cushion
   rb=min(rb,max(0.,dll-reserve))
   n=fl[i] if funded else el[i];cr=fr[i] if funded else er[i]
   q=int(min(fcap if funded else ecap,np.floor(rb/cr))) if n and cr>0 else 0
   if q:
    if funded:trades+=1
    limit=max(floor,b-dll)
    gain=1e99 if funded else min(gcap,max(0.,T-b))
    for j in range(n):
     pnl=fp[i,j] if funded else ep[i,j];jump=fj[i,j] if funded else ej[i,j]
     value=before+q*pnl
     if value<=limit:
      b=value if jump else limit
      if b<=floor:dead=1.
      break
     if value>=before+gain:
      b=before+gain;break
     b=value
    h=max(h,b)
   if dead:break
   if not funded:
    if b>=T-1e-8:
     passed=1.;funded=True;fees+=act;b=0.;h=0.;wins=0
    elif d+1>=5:timeout=1.;break
   else:
    if b-before>=wmin and q:wins+=1
    if wins>=5:
     amount=min(.5*b,pcap,b-reserve)
     if amount>=pmin and b-amount>0:
      cash=amount*split-wire;b-=amount;payday=d+1;break
  out[s]=np.array([passed,cash,fees,cash-fees,dead,b,payday,timeout,trades])
 return out

def simulate_cycle(eb,fb,indices,drawdown=4500.,target=9000.,fee=199.,activation=149.,
                   eval_fraction=.9,reserve=50.,risk=450.,beta=.1,cap_eval=150,cap_funded=30,
                   win_min=150.,payout_cap=5000.,payout_min=125.,wire_fee=30.,split=.9,
                   daily_gain_cap=4500.,dll=1e99,start_funded=False):
 cfg=[drawdown,target,fee,activation,eval_fraction,reserve,risk,beta,cap_eval,cap_funded,
      win_min,payout_cap,payout_min,wire_fee,split,daily_gain_cap,dll,start_funded]
 if not 0<daily_gain_cap<=.55*target:raise ValueError('Daily profit cap must enforce eval consistency')
 args=[]
 for b in [eb,fb]:args.extend([np.ascontiguousarray(b['pnl']),np.ascontiguousarray(b['jumps']),np.asarray(b['lengths']),np.asarray(b['risk'])])
 return _cycle(*args,np.asarray(indices,dtype=np.int64),np.array(cfg,float))
