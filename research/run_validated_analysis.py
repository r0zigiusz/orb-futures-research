"""Rebuild the v3 data analysis and conditional Monte Carlo; all settings in JSON.
Run from any directory: .venv/bin/python research/run_validated_analysis.py
Then: .venv/bin/python research/render_analysis.py
"""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from orb_engine import load_sessions,build_bank,block_indices
from prop_engine import simulate

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports'/'orb_v3'
CONFIG=ROOT/'research'/'analysis_config.json'


def subset(bank,mask):
    idx=np.flatnonzero(mask)
    return {k:(v.iloc[idx].reset_index(drop=True) if k=='table' else v[idx]) for k,v in bank.items()}


def stats(bank,label,period,seed=42):
    t=bank['table'];r=t.loc[t.traded,'r']; n=len(r)
    if n==0: return dict(variant=label,period=period,n=0)
    ix=block_indices(len(t),len(t),3000,min(20,len(t)),seed)
    vals=t.r.to_numpy();counts=t.traded.to_numpy()
    denom=counts[ix].sum(axis=1)
    means=vals[ix].sum(axis=1)/np.maximum(denom,1)
    q=np.floor(450/np.maximum(t.risk.to_numpy(),1))
    dollars=q*t.net.to_numpy(); equity=np.cumsum(dollars)
    dd=equity-np.maximum.accumulate(np.r_[0,equity])[1:]
    return dict(variant=label,period=period,n=n,sessions=len(t),mean_R=r.mean(),
                WR=(r>0).mean(),CI_low=np.quantile(means,.025),CI_high=np.quantile(means,.975),
                profit_factor=r[r>0].sum()/max(1e-9,-r[r<0].sum()),
                t_naive=r.mean()/r.std(ddof=1)*np.sqrt(n),
                mean_usd_per_session=dollars.mean(),historical_max_dd_usd=-dd.min(),
                total_usd=dollars.sum(),without_top10_R=r.sort_values().iloc[:-10].mean())


def mc_stats(result,label,accounts=5):
    x=result['net']*accounts; fees=result['fees']*accounts
    f=result['firstpay']; paid=f>0
    return dict(scenario=label,EV=x.mean(),median=np.median(x),p05=np.quantile(x,.05),
                p25=np.quantile(x,.25),p75=np.quantile(x,.75),p95=np.quantile(x,.95),
                p_profit=(x>0).mean(),p_payout=paid.mean(),p_funded_at_end=result['live'].mean(),
                expected_payout=result['gross'].mean()*accounts,expected_fees=fees.mean(),
                fees_p95=np.quantile(fees,.95),attempts_per_account=result['attempts'].mean(),
                deaths_per_account=result['deaths'].mean(),
                p_funded_idle20=result['funded_idle20'].mean(),
                funded_trades_per_account=result['funded_trades'].mean(),
                skipped_sizing_per_account=result['skipped_sizing'].mean(),
                retained_balance_funded=np.where(result['live']>0,result['balances'],0).mean()*accounts,
                first_payout_median_if_paid=float(np.median(f[paid])) if paid.any() else None,
                mc_se_mean=x.std(ddof=1)/np.sqrt(len(x)),sims=len(x))


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(CONFIG.read_text()); rules=cfg['account_rules']; sims=cfg['monte_carlo_sims']; seed=cfg['seed']
    (OUT/'parameters.json').write_text(json.dumps(cfg,indent=2,ensure_ascii=False)+'\n')
    variants={**cfg['funded_variants'],**cfg['eval_variants']}
    banks={}; summaries=[]; yearly=[]; manifests={}
    for symbol,pv,cost in [('NQ1',2.,cfg['roundtrip_cost_usd_per_micro']),('ES1',5.,6.30)]:
        # MES: same $1.30 RT commission + 2 ticks per side ($5) = $6.30.
        days,m=load_sessions(symbol)
        m.to_csv(OUT/f'{symbol}_sessions.csv')
        path=ROOT/'data'/'parquet'/f'{symbol}_tv5.parquet'
        manifests[symbol]=dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            sessions=len(m),valid=int(m.valid.sum()),full=int(m.full.sum()),
            start=m.index[0],end=m.index[-1])
        if symbol=='NQ1': nqdays,nqm=days,m
        for name,v in variants.items():
            if symbol=='ES1' and name.startswith('E'): continue
            bank=build_bank(days,m,v,point_value=pv,rt_cost=cost)
            bank['table'].to_csv(OUT/f'{symbol}_{name}_trades.csv',index=False)
            banks[symbol+'_'+name]=bank
            for period,mask in [('all',np.ones(len(m),bool)),('train',m.index<=cfg['selection_train_end']),('recent',m.index>=cfg['assessment_start'])]:
                summaries.append(stats(subset(bank,mask),symbol+'_'+name,period,seed))
            for year in sorted(set(pd.to_datetime(m.index).year)):
                ymask=pd.to_datetime(m.index).year==year
                row=stats(subset(bank,ymask),symbol+'_'+name,str(year),seed)
                yearly.append(row)
            print('Built',symbol,name,flush=True)
    pd.DataFrame(summaries).to_csv(OUT/'signal_summary.csv',index=False)
    pd.DataFrame(yearly).to_csv(OUT/'yearly.csv',index=False)
    (OUT/'manifest.json').write_text(json.dumps(manifests,indent=2)+'\n')
    masks={'train':nqm.index<=cfg['selection_train_end'],'recent':nqm.index>=cfg['assessment_start'],'all':np.ones(len(nqm),bool)}
    eval_rows=[]; funded_rows=[]
    # Fixed calendar blocks, no separate Bernoulli signal draw.
    for period in ['train','recent','all']:
        mask=masks[period]; n=int(sum(mask))
        indices=block_indices(n,5,sims,5,seed)
        for name in cfg['eval_variants']:
            b=subset(banks['NQ1_'+name],mask)
            for fraction in cfg['eval_fractions']:
                result=simulate(b,b,indices,{**rules,'eval_fraction':fraction,'restart':False})
                pp=(result['passes']>0).mean()
                eval_rows.append(dict(period=period,variant=name,fraction=fraction,p_pass=pp,
                                      p_timeout=(result['timeouts']>0).mean(),MC_SE=np.sqrt(pp*(1-pp)/sims)))
        indices=block_indices(n,250,sims,min(20,n),seed)
        for name in cfg['funded_variants']:
            b=subset(banks['NQ1_'+name],mask)
            for risk in cfg['funded_risk_usd']:
                result=simulate(b,b,indices,{**rules,'start_funded':True,'restart':False,
                                            'funded_risk':risk,'funded_cushion_fraction':risk/rules['drawdown']})
                row=mc_stats(result,name,accounts=1)
                row.update(period=period,variant=name,risk=risk); funded_rows.append(row)
        print('MC selection / assessment',period,flush=True)
    ev=pd.DataFrame(eval_rows); fu=pd.DataFrame(funded_rows)
    ev.to_csv(OUT/'evaluation.csv',index=False);fu.to_csv(OUT/'funded.csv',index=False)
    winner_e=ev[ev.period=='train'].sort_values(['p_pass','fraction'],ascending=[False,True]).iloc[0]
    eligible=fu[(fu.period=='train')&(fu.risk==450)&fu.variant.isin(['F0_hold','F1_tp1','F2_trail1'])]
    winner_f=eligible.sort_values('EV',ascending=False).iloc[0]
    selection=dict(eval=winner_e.variant,eval_fraction=float(winner_e.fraction),funded=winner_f.variant,
                   training_only=True,training_end=cfg['selection_train_end'],funded_risk=450.)
    (OUT/'selection.json').write_text(json.dumps(selection,indent=2)+'\n')
    print('Frozen selection:',selection,flush=True)
    rules={**rules,'eval_fraction':selection['eval_fraction']}
    mc_rows=[]; fan={}; distributions={}
    for period in ['all','recent']:
        for block in cfg['block_lengths']:
            mask=masks[period]; eb=subset(banks['NQ1_'+selection['eval']],mask);fb=subset(banks['NQ1_'+selection['funded']],mask)
            ix=block_indices(len(eb['risk']),250,sims,block,seed)
            label=f'{period}_block{block}'
            result=simulate(eb,fb,ix,rules);mc_rows.append(mc_stats(result,label))
            if block==20:
                fan[label]=np.quantile(result['history']*5,[.05,.25,.5,.75,.95],axis=0).tolist()
                distributions[label]=result['net']*5
            print('MC cashflow',label,flush=True)
    # Sensitivity only; never feeds the training selection.
    stress=[]
    for order in ['HL','LH']:
        for name in [selection['eval'],selection['funded']]:
            b=build_bank(nqdays,nqm,variants[name],rt_cost=cfg['roundtrip_cost_usd_per_micro'],order=order)
            banks[order+'_'+name]=b
            stress.append({**stats(b,name,'all',seed),'type':'OHLC','setting':order})
        ix=block_indices(len(nqm),250,sims,20,seed)
        result=simulate(banks[order+'_'+selection['eval']],banks[order+'_'+selection['funded']],ix,rules)
        mc_rows.append(mc_stats(result,'all_order_'+order))
    for cost in [2.30,5.30,7.30]:
        eb=build_bank(nqdays,nqm,variants[selection['eval']],rt_cost=cost)
        fb=build_bank(nqdays,nqm,variants[selection['funded']],rt_cost=cost)
        stress.append({**stats(fb,selection['funded'],'all',seed),'type':'cost_USD_RT','setting':cost})
        ix=block_indices(len(nqm),250,sims,20,seed)
        mc_rows.append(mc_stats(simulate(eb,fb,ix,rules),f'all_cost_{cost}'))
    eb=banks['NQ1_'+selection['eval']];fb=banks['NQ1_'+selection['funded']]
    ix=block_indices(len(nqm),250,sims,20,seed)
    for label,change in [('intraday_trail',{'intraday':True}),('target6750',{'target':6750}),
                         ('fee_budget_5000_portfolio',{'fee_budget':1000}),('fee_budget_20000_portfolio',{'fee_budget':4000}),
                         ('payout_min250',{'payout_min':250}),('fee150',{'fee':150}),
                         ('funded_fixed450',{'funded_cushion_fraction':1.0})]:
        mc_rows.append(mc_stats(simulate(eb,fb,ix,{**rules,**change}),'all_'+label))
    # Post-selection sensitivity, evaluated on both histories without selecting a winner.
    for period in ['all','recent']:
        ebp=subset(eb,masks[period]); fbp=subset(fb,masks[period])
        for horizon in [500,750]:
            long_ix=block_indices(len(ebp['risk']),horizon,sims,20,seed)
            mc_rows.append(mc_stats(simulate(ebp,fbp,long_ix,rules),f'{period}_horizon{horizon}'))
        if period=='recent':
            recent_ix=block_indices(len(ebp['risk']),250,sims,20,seed)
            for label,change in [('funded_fixed450',{'funded_cushion_fraction':1.0}),('fee150',{'fee':150})]:
                mc_rows.append(mc_stats(simulate(ebp,fbp,recent_ix,{**rules,**change}),period+'_'+label))
    # Literal historical sequence: cashflows with the same state machine, no resampling.
    hist=simulate(eb,fb,np.arange(len(nqm),dtype=np.int64)[None,:],rules)
    pd.DataFrame({'date':nqm.index,'net_cash_five':hist['history'][0]*5}).to_csv(OUT/'historical_account_cash.csv',index=False)
    pd.DataFrame(mc_rows).to_csv(OUT/'monte_carlo.csv',index=False)
    pd.DataFrame(stress).to_csv(OUT/'stress.csv',index=False)
    (OUT/'fan.json').write_text(json.dumps(fan)+'\n')
    np.savez_compressed(OUT/'distributions.npz',**distributions)
    # Real same-date dependence, with whole micro contracts and baseline risk.
    daily={}
    for symbol in ['NQ1','ES1']:
        t=banks[symbol+'_'+selection['funded']]['table'].set_index('date')
        daily[symbol]=t.net*np.floor(450/np.maximum(t.risk,1))
    pd.DataFrame(daily).to_csv(OUT/'paired_daily_pnl.csv')
    print(pd.DataFrame(mc_rows).to_string(index=False),flush=True)


if __name__=='__main__':main()
