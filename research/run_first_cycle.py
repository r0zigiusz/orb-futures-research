from pathlib import Path
import json
import numpy as np
import pandas as pd
from orb_engine import load_sessions,build_bank,block_indices
from first_cycle import simulate_cycle
from run_validated_analysis import subset
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'reports/prop_v4'
def main():
 cfg=json.loads((ROOT/'research/strategy_protocol_v4.json').read_text());days,m=load_sessions('NQ1')
 eb=build_bank(days,m,{'trend':False,'flat':900},rt_cost=cfg['cost_MNQ_RT'])
 banks={k:build_bank(days,m,v,rt_cost=cfg['cost_MNQ_RT']) for k,v in {'HOLD':{'trend':True},'TP1':{'trend':True,'tp':1},'TRAIL1':{'trend':True,'trail':1}}.items()}
 rows=[]
 for period,mask in [('all',np.ones(len(m),bool)),('recent',m.index>=cfg['assessment_start'])]:
  e=subset(eb,mask);idx=block_indices(len(e['risk']),250,4000,20,cfg['seed'])
  for name,bank in banks.items():
   f=subset(bank,mask)
   for beta in [.1,1.]:
    for plan,kw in [('standard',dict(fee=199,activation=149)),('no_activation',dict(fee=229,activation=0)),('no_activation_DLL',dict(fee=199,activation=0,dll=3000,payout_cap=10000))]:
     r=simulate_cycle(e,f,idx,beta=beta,**kw)
     # One API subscription for the entire profile, conservative full 12 months.
     x=r[:,3]*5-14.5*12
     paid=r[:,6]>0
     rows.append(dict(period=period,exit=name,beta=beta,plan=plan,EV_five=x.mean(),median=np.median(x),
                      p05=np.quantile(x,.05),p95=np.quantile(x,.95),p_pass=r[:,0].mean(),p_payout=paid.mean(),
                      mean_payout_five=r[:,1].mean()*5,mean_fees_five=r[:,2].mean()*5+174,
                      median_firstpay_if_paid=np.median(r[paid,6]) if paid.any() else np.nan,
                      MC_SE=x.std(ddof=1)/np.sqrt(len(x)),sims=len(x)))
 pd.DataFrame(rows).to_csv(OUT/'first_cycle.csv',index=False)
 print(pd.DataFrame(rows).to_string(index=False))
if __name__=='__main__':main()
