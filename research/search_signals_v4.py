"""Small declared extension, not an unconstrained strategy optimizer."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from orb_engine import load_sessions,build_bank,trace_trade
from run_validated_analysis import stats,subset
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'reports/prop_v4'

def custom_bank(days,m,kind,pv,cost):
    traces=[];rows=[]
    for a,(date,r) in zip(days,m.iterrows()):
        t=None
        if r.valid and r.full and np.isfinite(r.atr) and np.isfinite(r.ma20):
            close10=a[a[:,0]==595][0,4];close1530=a[a[:,0]==925][0,4]
            signal=(close1530 if kind=='MOM_LATE' else close10)-r.prev_close
            allowed=abs(signal)>=.5*r.atr if kind=='MR_OPEN' else signal!=0
            if allowed:
                side=int(np.sign(signal))*(-1 if kind=='MR_OPEN' else 1)
                minute=600 if kind=='MR_OPEN' else 930
                bars=a[a[:,0]>=minute];entry=bars[0,1]
                distance=np.ceil(.25*r.atr/.25)*.25
                # Synthetic triggers implement a market entry at the next bar open.
                # Direction/stop distance are known from the completed prior bar.
                hi,lo=(entry-.25,entry-distance) if side==1 else (entry+distance,entry+.25)
                t=trace_trade(bars,hi,lo,side=side,point_value=pv,rt_cost=cost,
                    tp=1 if kind=='MR_OPEN' else None,flat=690 if kind=='MR_OPEN' else 955,last_entry=minute+1)
        traces.append(t)
        rows.append(dict(date=date,traded=t is not None,net=t['net'] if t else 0.,
                         risk=t['risk'] if t else 0.,r=t['net']/(t['R']*pv) if t else 0.,
                         entry_time=t['entry_time'] if t else np.nan,exit_time=t['exit_time'] if t else np.nan))
    width=max([len(t['pnl']) for t in traces if t]+[1]);p=np.zeros((len(m),width));j=np.zeros_like(p,bool);l=np.zeros(len(m),int);risk=np.zeros(len(m))
    for i,t in enumerate(traces):
        if t:l[i]=len(t['pnl']);p[i,:l[i]]=t['pnl'];j[i,:l[i]]=t['jumps'];risk[i]=t['risk']
    return dict(pnl=p,jumps=j,lengths=l,risk=risk,table=pd.DataFrame(rows))

def main():
    OUT.mkdir(exist_ok=True,parents=True);cfg=json.loads((ROOT/'research/strategy_protocol_v4.json').read_text())
    (OUT/'protocol.json').write_text(json.dumps(cfg,indent=2)+'\n')
    rows=[]
    for symbol,pv,cost in [('NQ1',2.,cfg['cost_MNQ_RT']),('ES1',5.,cfg['cost_MES_RT'])]:
        days,m=load_sessions(symbol)
        bank={name:build_bank(days,m,v,point_value=pv,rt_cost=cost) for name,v in {
            'ORB_HOLD':{'trend':True},'ORB_TP1':{'trend':True,'tp':1},'ORB_TRAIL1':{'trend':True,'trail':1},
            'ORB_RELVOL':{'trend':True,'relvol':1}}.items()}
        small=m.copy();small['valid']=small.valid & np.array([(a[:6,2].max()-a[:6,3].min())<=.5*r.atr for a,(_,r) in zip(days,m.iterrows())])
        bank['ORB_SMALL']=build_bank(days,small,{'trend':True},point_value=pv,rt_cost=cost)
        for kind in ['MOM_LATE','MOM_FIRST30','MR_OPEN']:bank[kind]=custom_bank(days,m,kind,pv,cost)
        for name,b in bank.items():
            b['table'].to_csv(OUT/f'{symbol}_{name}.csv',index=False)
            for period,mask in [('all',np.ones(len(m),bool)),('train',m.index<=cfg['train_end']),('recent',m.index>=cfg['assessment_start'])]:
                rows.append(stats(subset(b,mask),symbol+'_'+name,period,seed=cfg['seed']))
        print('Finished',symbol,flush=True)
    pd.DataFrame(rows).to_csv(OUT/'signal_search.csv',index=False)
    print(pd.DataFrame(rows).query("period=='recent'")[['variant','n','mean_R','CI_low','CI_high','WR']].to_string(index=False))
if __name__=='__main__':main()
