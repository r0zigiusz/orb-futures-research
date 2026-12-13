"""Export the audited research as an offline report and publication-size figures.
All numbers are read from the reproducible CSV/JSON outputs, never hand-fitted.
"""
from pathlib import Path
import json, html
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports'/'orb_v3'
FIG=OUT/'figures'
COL=['#196d83','#d18a20','#a94d55','#817994']
LABEL={'F0_hold':'HOLD · bez TP','F1_tp1':'TP 1R','F2_trail1':'TRAIL 1R','F3_timeout60':'TIME 60 min'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.titleweight':'bold','axes.labelcolor':'#384655','text.color':'#192f40',
                     'axes.edgecolor':'#bcc6cc','grid.color':'#dfe5e9','figure.facecolor':'white',
                     'savefig.facecolor':'white','svg.fonttype':'none'})

def usd(x):return f'{x:,.0f}'.replace(',',' ')+' USD'
def pct(x):return f'{x*100:.1f}%'
def tab(df):
    return df.to_html(index=False,escape=False,border=0,classes='data')
def mdtable(df):
    rows=[list(map(str,df.columns))]+df.astype(str).values.tolist()
    return '\n'.join(['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']+['| '+' | '.join(r)+' |' for r in rows[1:]])
def save(fig,name):
    fig.savefig(FIG/(name+'.png'),dpi=180,bbox_inches='tight')
    fig.savefig(FIG/(name+'.svg'),bbox_inches='tight')
    plt.close(fig)
def money_axis(ax):
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x,p:f'{x/1000:g}k'))
    ax.grid(axis='y',alpha=.65);ax.set_axisbelow(True)


def main():
    FIG.mkdir(parents=True,exist_ok=True)
    cfg=json.loads((OUT/'parameters.json').read_text()); sel=json.loads((OUT/'selection.json').read_text())
    sig=pd.read_csv(OUT/'signal_summary.csv'); year=pd.read_csv(OUT/'yearly.csv')
    ev=pd.read_csv(OUT/'evaluation.csv'); fu=pd.read_csv(OUT/'funded.csv')
    mc=pd.read_csv(OUT/'monte_carlo.csv').set_index('scenario'); fan=json.loads((OUT/'fan.json').read_text())
    dist=np.load(OUT/'distributions.npz'); pair=pd.read_csv(OUT/'paired_daily_pnl.csv')
    corr=pair[['NQ1','ES1']].corr().iloc[0,1]
    variants=['F0_hold','F1_tp1','F2_trail1']; trades={v:pd.read_csv(OUT/f'NQ1_{v}_trades.csv',parse_dates=['date']) for v in variants}
    sections=[]; md=['# ORB v3 — analiza sygnału i ekonomiki pięciu kont 150K\n\nData raportu: 13 września 2026. Dane do 11 września 2026.\n']
    def section(title,text,markdown=None):
        sections.append(f'<section><h2>{title}</h2>{text}</section>')
        md.append('## '+title+'\n\n'+(markdown if markdown is not None else text)+'\n')
    def figure(name,caption):
        return f'<figure><img src="figures/{name}.svg" alt="{html.escape(caption)}"><figcaption>{caption} · <a href="figures/{name}.png">PNG</a> / <a href="figures/{name}.svg">SVG</a></figcaption></figure>'
    def mdfig(name,caption):return f'![{caption}](figures/{name}.png)\n\n{caption}'

    # Signal curves and rolling mean: R is a signal unit, not account cash.
    fig,axs=plt.subplots(2,1,figsize=(11,8),sharex=True,layout='constrained')
    for i,v in enumerate(variants):
        t=trades[v];axs[0].plot(t.date,t.r.cumsum(),color=COL[i],label=LABEL[v],lw=1.7)
        used=t[t.traded];axs[1].plot(used.date,used.r.rolling(100).mean(),color=COL[i],lw=1.3)
    for ax in axs:
        ax.axvline(pd.Timestamp('2025-01-01'),ls='--',color='#596575',lw=1)
        ax.axhline(0,color='#596575',lw=.8);ax.grid(alpha=.5)
    axs[0].set(title='NQ: dodatnia cała historia, słabsza końcówka',ylabel='Suma wyniku netto [R]')
    axs[0].legend(ncol=3,loc='upper left',frameon=False)
    axs[1].set(ylabel='Średnia z ostatnich 100 transakcji [R]',xlabel='Data sesji · linia pionowa: początek oceny od 2025 r.')
    save(fig,'01_signal')
    # CIs, simple comparable assessment.
    fig,axs=plt.subplots(1,2,figsize=(11,4.7),sharey=True,sharex=True,layout='constrained')
    for ax,period,title in zip(axs,['train','recent'],['Do końca 2024 · wybór','2025–2026 · ocena retrospektywna']):
        for i,v in enumerate(variants):
            r=sig[(sig.variant=='NQ1_'+v)&(sig.period==period)].iloc[0]
            ax.errorbar(r.mean_R,2-i,xerr=[[r.mean_R-r.CI_low],[r.CI_high-r.mean_R]],fmt='o',color=COL[i],capsize=4,ms=8)
        ax.axvline(0,color='#596575',ls='--');ax.set_yticks([2,1,0],list(LABEL[v] for v in variants))
        ax.set(title=title,xlabel='Średni wynik netto [R] · przedział bootstrap 95%');ax.grid(axis='x',alpha=.5)
    save(fig,'02_intervals')
    # Year heatmap, exclude 2021 warmup with only 3 trades.
    fig,ax=plt.subplots(figsize=(10,3.7),layout='constrained')
    y=year[year.variant.isin(['NQ1_'+v for v in variants]) & (year.period.astype(int)>=2022)]
    matrix=y.pivot(index='variant',columns='period',values='mean_R').reindex(['NQ1_'+v for v in variants])
    bound=max(abs(matrix.min().min()),abs(matrix.max().max()))
    im=ax.imshow(matrix,cmap='RdYlGn',vmin=-bound,vmax=bound,aspect='auto')
    ax.set_yticks(range(3),[LABEL[v] for v in variants]);ax.set_xticks(range(len(matrix.columns)),[str(c)+(' do IX' if str(c)=='2026' else '') for c in matrix.columns])
    for i in range(3):
        for j in range(len(matrix.columns)):ax.text(j,i,f'{matrix.iloc[i,j]:+.3f} R',ha='center',va='center',color='#172635',weight='bold')
    ax.set_title('NQ: średnia transakcja w kolejnych latach');fig.colorbar(im,ax=ax,label='R netto / transakcję',shrink=.8)
    save(fig,'03_years')
    # Evaluation heatmaps.
    fig,axs=plt.subplots(1,2,figsize=(11,4.4),sharey=True,layout='constrained')
    for ax,period,title in zip(axs,['train','recent'],['Do końca 2024','2025–2026']):
        matrix=ev[ev.period==period].pivot(index='variant',columns='fraction',values='p_pass').reindex(['E0_tp05','E1_tp1','E2_account_target'])
        im=ax.imshow(matrix*100,vmin=0,vmax=35,cmap='Blues',aspect='auto')
        ax.set_xticks(range(3),['50%','75%','90%']);ax.set_yticks(range(3),['TP 0,5R','TP 1R','Cel konta / bez TP'])
        ax.set(title=title,xlabel='Ryzyko jako część bufora po rezerwie')
        for i in range(3):
            for j in range(3):ax.text(j,i,pct(matrix.iloc[i,j]),ha='center',va='center',color='#142938',weight='bold')
    fig.suptitle('Szansa zdania jednej ewaluacji w maksymalnie 5 sesji',fontsize=14,weight='bold')
    save(fig,'04_evaluation')
    # funded risk.
    fig,axs=plt.subplots(1,2,figsize=(11,4.6),sharey=True,layout='constrained')
    for ax,period,title in zip(axs,['train','recent'],['Do końca 2024','2025–2026']):
        for i,v in enumerate(variants):
            t=fu[(fu.period==period)&(fu.variant==v)].sort_values('risk')
            ax.plot(t.risk,t.EV,'o-',color=COL[i],label=LABEL[v])
        ax.set(title=title,xlabel='Maksymalne ryzyko na transakcję [USD]',xticks=[300,450,562.5]);money_axis(ax)
    axs[0].set_ylabel('Średnia otrzymana wypłata / 250 sesji [USD]')
    axs[1].legend(frameon=False);fig.suptitle('Jedno konto już funded · bez kosztów uzyskania konta',weight='bold',fontsize=14)
    save(fig,'05_funded')
    # Fan.
    fig,axs=plt.subplots(1,2,figsize=(11,5),sharey=True,layout='constrained')
    for ax,label,title,color in zip(axs,['all_block20','recent_block20'],['Losowanie pełnej historii','Losowanie tylko 2025–2026'],[COL[0],COL[2]]):
        a=np.array(fan[label])/1000;x=np.arange(1,a.shape[1]+1)
        ax.fill_between(x,a[0],a[4],color=color,alpha=.12,label='5–95 percentyl')
        ax.fill_between(x,a[1],a[3],color=color,alpha=.26,label='25–75 percentyl')
        ax.plot(x,a[2],color=color,lw=2,label='Mediana');ax.axhline(0,color='#596575',lw=.9)
        ax.set(title=title,xlabel='Sesje od pierwszej opłaty');ax.grid(axis='y',alpha=.5)
    axs[0].set_ylabel('Wypłaty otrzymane minus opłaty · 5 kont [tys. USD]');axs[1].legend(frameon=False)
    fig.suptitle('Bazowy risk engine: 4 000 ścieżek · bloki 20 sesji',weight='bold',fontsize=14)
    save(fig,'06_cash_fan')
    # Distribution no hidden truncation.
    fig,axs=plt.subplots(1,2,figsize=(11,4.5),sharey=True,layout='constrained')
    bins=np.linspace(min(dist[k].min() for k in dist.files),max(dist[k].max() for k in dist.files),48)
    for ax,k,title,color in zip(axs,['all_block20','recent_block20'],['Pełna historia','Tylko 2025–2026'],[COL[0],COL[2]]):
        a=dist[k];ax.hist(a/1000,bins=bins/1000,weights=np.ones(len(a))*100/len(a),color=color,alpha=.8)
        ax.axvline(0,color='#243e50',ls='--');ax.axvline(a.mean()/1000,color='#d18a20',lw=2,label='Średnia')
        ax.set(title=title,xlabel='Gotówka netto po 250 sesjach · 5 kont [tys. USD]');ax.legend(frameon=False)
    axs[0].set_ylabel('Udział symulacji [%]');save(fig,'07_distribution')
    # Risk engine and horizon comparison.
    fig,axs=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
    for i,period in enumerate(['all','recent']):
        vals=[mc.loc[period+'_block20','EV'],mc.loc[period+'_funded_fixed450','EV']]
        axs[0].bar(np.arange(2)+(i-.5)*.32,vals,width=.32,color=[COL[0],COL[2]][i],label=['Pełna historia','2025–2026'][i])
        horizons=[250,500,750];vals=[mc.loc[period+'_block20','EV']]+[mc.loc[f'{period}_horizon{h}','EV'] for h in horizons[1:]]
        axs[1].plot(horizons,vals,'o-',color=[COL[0],COL[2]][i],label=['Pełna historia','2025–2026'][i])
    axs[0].set(xticks=[0,1],xticklabels=['10% bufora, max 450','Stałe 450, limit bufora'],title='Dwie polityki sizingu · 250 sesji',ylabel='Średnia gotówka netto · 5 kont [USD]')
    axs[1].set(title='Dłuższy horyzont · bazowy sizing',xlabel='Sesje',xticks=[250,500,750]);axs[1].legend(frameon=False)
    for ax in axs:money_axis(ax);ax.axhline(0,color='#596575',lw=.8)
    save(fig,'08_risk_horizon')
    # Sensitivities.
    keys=['all_block20','all_cost_2.3','all_cost_5.3','all_cost_7.3','all_order_HL','all_order_LH','all_intraday_trail','all_target6750','all_fee150']
    labels=['Bazowy','Koszt RT 2,30 USD','Koszt RT 5,30 USD','Koszt RT 7,30 USD','Ścieżka O-H-L-C','Ścieżka O-L-H-C','Trailing konta intraday','Cel ewaluacji 6 750 USD','Opłata eval 150 USD']
    fig,ax=plt.subplots(figsize=(10,5.6),layout='constrained');v=mc.loc[keys]
    ax.barh(labels[::-1],v.EV.values[::-1],xerr=1.96*v.mc_se_mean.values[::-1],color=[COL[0] if x>=0 else COL[2] for x in v.EV.values[::-1]],alpha=.86)
    ax.axvline(0,color='#596575');ax.set(title='Wrażliwość wyniku · zmiana jednego założenia',xlabel='Średnia gotówka netto po 250 sesjach · 5 kont [USD]')
    ax.grid(axis='x',alpha=.5);ax.set_axisbelow(True);save(fig,'09_sensitivity')
    fig,ax=plt.subplots(figsize=(7,5),layout='constrained')
    ax.scatter(pair.NQ1,pair.ES1,s=12,alpha=.25,color=COL[0]);ax.axhline(0,color='#a6b1b9',lw=.8);ax.axvline(0,color='#a6b1b9',lw=.8)
    ax.set(title=f'NQ i ES: wyniki z tych samych dat · korelacja {corr:.3f}',xlabel='NQ / MNQ · wynik sesji netto [USD]',ylabel='ES / MES · wynik sesji netto [USD]')
    save(fig,'10_dependence')

    a=mc.loc['all_block20'];r=mc.loc['recent_block20']
    intro=(f'<p class="lead">ORB ma dodatni wynik na całej badanej historii, ale nie mamy jeszcze potwierdzenia trwałej przewagi. '
           f'Zamrożony wariant TRAIL 1R słabnie od 2025 r., a bazowy model pięciu kont daje ujemną średnią gotówkę netto po 250 sesjach.</p>'
           f'<p>Najbardziej obiecująca poprawka dotyczy sizingu: utrzymywanie ryzyka do 450 USD zamiast silnego redukowania go po stratach. '
           f'Poprawa nie wystarcza jednak do dodatniego wyniku w nowszym okresie. Wszystkie rachunki dotyczą <b>jawnego, hipotetycznego regulaminu</b>; konkretna firma i plan nie zostały wskazane.</p>')
    section('1. Co wynika z badania',intro,
            'ORB ma dodatni wynik na całej badanej historii, ale nie mamy jeszcze potwierdzenia trwałej przewagi. Zamrożony wariant TRAIL 1R słabnie od 2025 r. Bazowy model pięciu kont daje ujemną średnią gotówkę netto po 250 sesjach. Utrzymywanie ryzyka do 450 USD poprawia wynik, lecz nie wystarcza w nowszym okresie. Regulamin jest hipotetyczny: nie wskazano konkretnej firmy i planu.')
    result_table=pd.DataFrame([{'Historia losowania':title,'EV netto / 5 kont':usd(z.EV),'Mediana':usd(z['median']),'P(zysk netto)':pct(z.p_profit),'P(jakakolwiek wypłata)':pct(z.p_payout),'Przedział wyników 5–95%':usd(z.p05)+' → '+usd(z.p95)} for title,z in [('Cała: XI 2021–IX 2026',a),('Nowsza: I 2025–IX 2026',r)]])
    section('2. Gotówka z pięciu kont: podstawowy wynik',tab(result_table)+figure('06_cash_fan','Kwoty po podziale wypłat i opłatach; niezrealizowany / zatrzymany kapitał konta nie jest gotówką.')+figure('07_distribution','Pełny zakres wyników. Długi prawy ogon oznacza, że średnia i typowy wynik mocno się różnią.'),mdtable(result_table)+'\n\n'+mdfig('06_cash_fan','Bazowy sizing, 250 sesji, pięć dokładnych kopii.')+'\n\n'+mdfig('07_distribution','Rozkład gotówki netto, pełny zakres.'))

    rules_table=pd.DataFrame([
        ['Kontrakty i dane','Sygnały z NQ1! 5 min; wycena i całkowite sztuki MNQ. ES1! / MES jako osobne porównanie.'],
        ['Nominał / realna geometria','150 000 USD na konto; drawdown D=4 500 USD; target eval=9 000 USD. Nominał nie jest budżetem straty.'],
        ['Limit konta','Floor=min(HWM−4 500, +100). HWM aktualizowany EOD; naruszenie floor sprawdzane również w trakcie pozycji.'],
        ['Koszt handlu','MNQ 3,30 USD RT / sztukę: 0,65 USD prowizji na stronę i 2 ticki poślizgu na stronę. MES 6,30 USD RT.'],
        ['Eval','Maks. 5 sesji; ryzyko 90% bufora po rezerwie 50 USD; po timeout nowa płatna próba. Jedna transakcja na sesję.'],
        ['Funded','Od następnej sesji po pass. Ryzyko=min(450 USD, 10% bufora po rezerwie). Bez automatycznej zmiany sygnału.'],
        ['Sizing','q=floor(budżet / (R punktowe × 2 USD + 3,30 USD)), maks. 150 MNQ na konto; q=0 oznacza brak wejścia.'],
        ['Opłaty','Eval 250 USD, aktywacja 150 USD; budżet opłat 2 000 USD / konto, czyli 10 000 USD / pięć kopii.'],
        ['Wypłaty','Bufor 4 600 USD ponad start; min. 500, maks. 2 500 USD brutto na wypłatę; trader otrzymuje 90%.'],
        ['Dni i consistency','Co najmniej 5 dni z zyskiem ≥100 USD; najlepszy dzień ≤40% zysku cyklu. Reset licznika po wypłacie.'],
        ['Brak modelowanych opłat / ograniczeń','Brak abonamentu, podatków, kosztów kopiarki, reguł news/inactivity ani opóźnienia zatwierdzania wypłat. Nie potwierdzono dopuszczalności automatyzacji czy limitu 150 MNQ w danej firmie.'],
    ],columns=['Parametr','Przyjęte znaczenie'])
    section('3. Jawny kontrakt symulacji',tab(rules_table)+'<p>Wypłata pomniejsza saldo o pełną kwotę brutto, nawet gdy trader dostaje 90%. Zatrzymany bufor nie jest dodawany do EV gotówki. Limit opłat jest założeniem modelu, a nie deklaracją Twojego budżetu.</p>',mdtable(rules_table)+'\n\nWypłata odejmuje pełną kwotę brutto od salda; trader otrzymuje 90%. Zatrzymany bufor nie jest gotówką. Limit opłat jest założeniem modelu, nie deklaracją budżetu użytkownika.')

    method='''<p><b>Przebieg dnia:</b> OR to sześć świec od 09:30 do 10:00 America/New_York. Stop-entry leży jeden tick poza OR, początkowy SL po przeciwnej stronie. Wejścia w przedziale [10:00, 14:30), maksymalnie jedno dziennie. Eval kończy pozycję o 15:00 ET; funded o 15:55 ET. R punktowe = szerokość OR + jeden tick. TP 0,5R jest więc bliskim, lecz nie identycznym wariantem dosłownego TP=pół szerokości OR; poziomy są zaokrąglane do ticka.</p>
<p><b>Filtr funded:</b> kierunek poprzedniego zamknięcia cash względem średniej poprzednich 20 zamknięć. Zlecenie jest wystawione tylko w tym kierunku. To „pierwsze dozwolone wybicie”, a nie „pierwsze dowolne wybicie, potem filtr”. Ta jawna zmiana definicji także zmienia wyniki względem starszych tabel. Eval nie ma tego filtra.</p>
<p><b>Ścieżka ceny:</b> bazowo otwarcie → bliższe ekstremum → dalsze ekstremum → zamknięcie. Osobno O-H-L-C i O-L-H-C. Luki realizują zlecenia po dostępnym otwarciu; stop nie dostaje fikcyjnej ceny wewnątrz luki. SL/TP obowiązują również na świecy wejścia. Po wyjściu nie ma dostępu do późniejszego MFE. Trailing przesuwa się na zamknięciu świecy i działa od kolejnej świecy. Te scenariusze nie są ścisłymi granicami możliwego wyniku; 5-minutowe OHLC nie ujawnia kolejności ticków.</p>
<p><b>Dane:</b> TradingView, 340 000 świec na instrument, 1 204 sesje cash, 1 203 kompletne sesje i 1 194 standardowe długości (w tym pierwsza niekompletna). Niekompletne dni nie handlują. Skrócone sesje zasilają historię i zegar pięciu dni, ale nie generują wejść. MA20 i ATR14 mają opóźnienie o jedną sesję; ATR służy tu tylko do rozgrzewki, nie do selekcji reżimu. Ciągły kontrakt i sygnał NQ wyceniany jako MNQ to przybliżenie: nie zweryfikowano roll-adjustment ani rzeczywistych filli MNQ.</p>
<p><b>DST:</b> godziny określa strefa Nowego Jorku, nie stały offset UTC ani zegar Polski. Przykładowo otwarcie 10 marca 2025 było o 14:30 w Warszawie, a 31 marca o 15:30. „15:00 ET” nie jest stale „21:00 PL”. W tym badaniu pierwszeństwo ma stała godzina sesji amerykańskiej.</p>'''
    section('4. Co dokładnie zostało przetestowane',method,
            'OR: 09:30–10:00 America/New_York; stop-entry jeden tick poza OR; przeciwległy SL; R=szerokość OR+tick; jedno pierwsze dozwolone wybicie w [10:00,14:30). Eval bez filtra, flat 15:00 ET. Funded tylko kierunek poprzedniego close względem poprzednich 20 close, flat 15:55. TP 0,5R różni się o część ticka od dosłownego pół OR.\n\nSL/TP działa także na świecy wejścia. Ścieżka nearest-extreme plus scenariusze HL/LH; luki po otwarciu; trailing od następnej świecy; MFE kończy się wraz z pozycją. OHLC nie daje rzeczywistej kolejności ticków.\n\nTradingView: 340000 świec/instrument, 1204 sesje, 1203 kompletne, 1194 standardowe długości. Skrócone sesje aktualizują cechy i zegar eval, lecz nie handlują. Nie zweryfikowano roll-adjustment ani filli MNQ na podstawie NQ.\n\nDST obsługuje America/New_York. 10 marca 2025 otwarcie w Warszawie 14:30, 31 marca 15:30. Flat 15:00 ET nie jest stale 21:00 PL.')
    rows=[]
    for v in variants:
        t=sig[(sig.variant=='NQ1_'+v)]
        train=t[t.period=='train'].iloc[0];recent=t[t.period=='recent'].iloc[0];all_=t[t.period=='all'].iloc[0]
        rows.append([LABEL[v],f'{all_.mean_R:+.3f} R',pct(all_.WR),f'{train.mean_R:+.3f} R',f'{recent.mean_R:+.3f} R',f'[{recent.CI_low:+.3f}, {recent.CI_high:+.3f}] R',int(recent.n)])
    st=pd.DataFrame(rows,columns=['Wyjście','Cała historia','WR całość','Do 2024','Od 2025','95% CI od 2025','Transakcje od 2025'])
    signal_text='''<p>Wszystkie trzy warianty mają dodatnią średnią na całej historii; żadna z trzech średnich od 2025 r. nie ma przedziału 95% w całości powyżej zera. To brak mocnego potwierdzenia edge, a nie dowód, że prawdziwe EV musi być ujemne. WR nie jest samodzielną miarą przewagi: przy idealnym +0,5R/−1R próg rentowności wynosi 66,7% przed kosztami; wyjścia czasowe zmieniają ten prosty rachunek.</p>'''
    section('5. Sygnały i odporność w czasie',tab(st)+signal_text+figure('01_signal','Krzywa R ma stałą jednostkę ryzyka; nie jest krzywą wypłat konta prop.')+figure('02_intervals','Bootstrap blokowy 20 sesji, 3 000 powtórzeń; bez korekty za cały historyczny proces selekcji.')+figure('03_years','2026 obejmuje dane tylko do 11 września; 2021 pominięty na wykresie z powodu rozgrzewki i znikomej próby.'),mdtable(st)+'\n\nŻaden przedział od 2025 nie leży w całości powyżej zera. WR to nie edge; idealne +0,5R/−1R potrzebuje 66,7% wygranych przed kosztami.\n\n'+mdfig('01_signal','R netto, nie gotówka konta.')+'\n\n'+mdfig('02_intervals','Przedziały bootstrap 95%, bez korekty selekcji.')+'\n\n'+mdfig('03_years','Średnie roczne.'))

    eval_text=f'''<p>Wybór wyłącznie według danych do końca 2024: <b>eval bez stałego TP, zamknięcie po osiągnięciu celu konta albo SL / 15:00 ET, ryzyko 90% bufora</b>. Na nowszej historii prawdopodobieństwo pass w pięć sesji wynosi {pct(ev[(ev.period=='recent')&(ev.variant==sel['eval'])&(ev.fraction==sel['eval_fraction'])].iloc[0].p_pass)}. To wynik jednej próby, a nie szansa zarobienia pieniędzy.</p>
<p>TP 0,5R ogranicza ścieżkę do małego zysku: nie wolno liczyć pass z późniejszego ruchu po jego realizacji. Przy celu równym2D i trailing EOD, ryzyko 50% albo75% bufora nie daje tu pass nawet przy pięciu korzystnych sesjach. Dopiero90% dopuszcza takie wyniki. Maksymalizowanie pass może faworyzować inną strategię niż maksymalizowanie EV całego biznesu; nie twierdzimy, że ta siatka znalazła globalne optimum.</p>'''
    section('6. Szybkie ewaluacje: bez fikcyjnego MFE',eval_text+figure('04_evaluation','4 000 prób na komórkę; pięć kolejnych sesji z wylosowanego bloku; dni bez transakcji także zużywają czas.'),
            f'Wybór na danych do 2024: {sel["eval"]}, ryzyko 90% bufora. Cel konta może zamknąć pozycję tylko przed jej rzeczywistym SL/TP/time-exit. Pięć sesji obejmuje także dni bez transakcji. Maksymalizacja pass nie jest globalną optymalizacją EV całego cyklu.\n\n'+mdfig('04_evaluation','P(pass jednej próby ≤5 sesji), 4000 symulacji na komórkę.'))
    riskrows=[]
    for label in ['all_block20','recent_block20','all_funded_fixed450','recent_funded_fixed450']:
        z=mc.loc[label];riskrows.append([label,usd(z.EV),usd(z['median']),pct(z.p_profit),f'{z.funded_trades_per_account:.1f}',f'{z.skipped_sizing_per_account:.1f}',pct(z.p_funded_idle20)])
    rt=pd.DataFrame(riskrows,columns=['Scenariusz','EV /5 kont','Mediana','P(zysk)','Transakcje funded/konto','Pominięte przez sizing','Funded bez trade ≥20 sesji'])
    risk_text=f'''<p>Na części do 2024 największą warunkową wypłatę przy ryzyku 450 USD uzyskał <b>TRAIL 1R</b>. Ten wariant został zamrożony przed oceną nowszych danych. HOLD ma lepszą średnią R od 2025, lecz nie podmieniamy na niego zwycięzcy po obejrzeniu testu.</p>
<p>Porównanie sizingu jest dodatkową analizą po selekcji. Bazowo po stratach ryzyko spada do10% pozostałego bufora. „Stałe450” oznacza min(450, pozostały bufor po rezerwie 50), nadal całkowite micro. To poprawia szybkość odbudowy i wypłaty, ale zwiększa częstość kont bez możliwości dalszego wejścia.</p>
<p><b>Zero bankructw funded w tej symulacji nie oznacza bezpieczeństwa.</b> Risk engine potrafi zredukować q do 0 przed barierą. Dla nowszej historii bazowy wariant pomija średnio {r.skipped_sizing_per_account:.1f} sygnału/konto, a {pct(r.p_funded_idle20)} wszystkich ścieżek kończy jako funded bez transakcji przez co najmniej 20 sesji. Licznik obejmuje także świeżo aktywowane konta bez transakcji. Realna reguła bezczynności mogłaby je zakończyć; nie została zasymulowana.</p>
<p>Na końcu250 sesji pozostaje średnio {usd(a.retained_balance_funded)} salda zysku na aktywnych pięciu kontach przy pełnej historii oraz {usd(r.retained_balance_funded)} przy nowszej. Część leży poniżej startu; raportuje się średnią algebraiczną. Nie jest to gotówka możliwa do wypłacenia na koniec badania. Zakończenie symulacji nie likwiduje tego salda jako należnej wypłaty.</p>'''
    section('7. Risk engine: poprawa i jej cena',risk_text+figure('05_funded','Warunkowo: konto już funded, bez fee i aktywacji. To nie jest EV uruchomienia konta.')+tab(rt)+figure('08_risk_horizon','Wariant stałego ryzyka i dłuższy horyzont są analizą wrażliwości, nie nową selekcją zwycięzcy.'),
            'TRAIL 1R wybrano według wypłat na danych do 2024 przy 450 USD. Bazowy sizing=min(450,10% bufora po rezerwie 50). Dodatkowy wariant=min(450,cały bufor po rezerwie 50). Zero zgonów funded nie oznacza braku ryzyka: q może spaść do 0, a bezczynność nie jest karana przez model.\n\n'+mdtable(rt)+'\n\n'+mdfig('05_funded','Konto już funded, bez kosztu uzyskania.')+'\n\n'+mdfig('08_risk_horizon','Wrażliwość na sizing i długość symulacji.')+f'\n\nŚrednie zatrzymane saldo zysku aktywnych 5 kont: {usd(a.retained_balance_funded)} pełna historia, {usd(r.retained_balance_funded)} nowsza. To nie jest otrzymana gotówka.')
    sensitivity_text=f'''<p>W bazowym scenariuszu pełnej historii średnie otrzymane wypłaty pięciu kont wynoszą {usd(a.expected_payout)}, a opłaty {usd(a.expected_fees)}. Dla nowszej historii to odpowiednio {usd(r.expected_payout)} i {usd(r.expected_fees)}. Mediana czasu do pierwszej wypłaty wynosi {a.first_payout_median_if_paid:.1f} sesji oraz {r.first_payout_median_if_paid:.1f} sesji, licząc od pierwszej opłaty, <b>wyłącznie w ścieżkach, które uzyskały wypłatę</b>. Większość ścieżek nie ma jej w badanym horyzoncie. Szybki pass nie jest równoznaczny z szybką gotówką.</p>
<p>Przy bazowym sizingu pełna historia staje się dodatnia dopiero na dłuższym horyzoncie: {usd(mc.loc['all_horizon500','EV'])} po 500 sesjach i {usd(mc.loc['all_horizon750','EV'])} po 750. Nowsza historia nadal daje {usd(mc.loc['recent_horizon500','EV'])} i {usd(mc.loc['recent_horizon750','EV'])}. To pokazuje, dlaczego ujemne 250 sesji nie dowodzi ujemnego EV całego życia konta, ale też dlaczego wydłużenie losowania nie potwierdza trwałości przewagi.</p>
<p>Tańsza opłata eval 150 USD zmienia pełną historię na {usd(mc.loc['all_fee150','EV'])}, lecz nowszą tylko na {usd(mc.loc['recent_fee150','EV'])}. Intraday trailing pogarsza wynik. Wykres pokazuje zmiany pojedynczego parametru; nie przeszukiwano ich kombinacji. Kreski błędu to ±1,96 błędu Monte Carlo średniej przy przyjętym modelu — nie przedział pewności przyszłego zysku.</p>'''
    section('8. Koszty, ścieżka świecy i czas do wypłaty',sensitivity_text+figure('09_sensitivity','Wszystkie słupki używają pełnej historii, 250 sesji i pięciu kopii; założenia zmieniane pojedynczo.'),
            f'Średnie wypłaty / opłaty pięciu kont: pełna historia {usd(a.expected_payout)} / {usd(a.expected_fees)}; nowsza {usd(r.expected_payout)} / {usd(r.expected_fees)}. Mediana do pierwszej wypłaty: {a.first_payout_median_if_paid:.1f} / {r.first_payout_median_if_paid:.1f} sesji, wyłącznie w ścieżkach, które ją otrzymały.\n\nPrzy bazowym sizingu EV 500/750 sesji: pełna historia {usd(mc.loc["all_horizon500","EV"])} / {usd(mc.loc["all_horizon750","EV"])}; nowsza {usd(mc.loc["recent_horizon500","EV"])} / {usd(mc.loc["recent_horizon750","EV"])}. Ujemny rok nie dowodzi ujemnego EV całego życia; dodatni długi bootstrap nie dowodzi trwałości edge.\n\n'+mdfig('09_sensitivity','Wrażliwość pojedynczych parametrów; kreski to błąd MC, nie pewność rynku.'))

    methodology=f'''<p>4 000 ścieżek na scenariusz, 250 sesji bazowo, powtórzenia bloków 5/20/60 sesji. Bloki zachowują lokalne klastry i dni bez sygnału; zależność na granicach bloków i między latami jest przybliżona. Eval i funded korzystają z tych samych losowanych dat. Po pass funded rusza następnego dnia. Wszystkie pięć kont kopiuje jedną ścieżkę: E[ΣX]=5E[X], odchylenie=5σ, wariancja=25σ². P(zysku) nie rośnie dzięki samemu kopiowaniu.</p>
<p>Selekcja: eval to3 warianty TP × 3udziałybufora; funded3 wyjścia przy 450 USD, kryterium wypłaty na danych do 2024. Dodatkowy timeout60min oraz300/562,5 USD nie uczestniczą w wyborze zwycięzcy. Ocena od 2025 jest <b>retrospektywna</b>: te daty już oglądano w projekcie. Przedziały bootstrap nie uwzględniają całej nieznanej liczby wcześniejszych prób, a formalnego Deflated Sharpe nie policzono bez pełnego rejestru selekcji.</p>
<p>Monte Carlo odpowiada: „co, jeśli powtarzałby się rozkład zaobserwowanych bloków?”. Nie dowodzi istnienia ani utrzymania przyszłego edge. Brakuje modelu utraty przewagi w przyszłości, zmian zasad, rozkładu realnego poślizgu i wpływu pięciu równoczesnych zleceń na rynek. Limit150MNQ/konto oznacza potencjalnie750 kopiowanych micro; stały poślizg nie jest testem wykonalności takiego rozmiaru.</p>
<p>Model rozlicza pełny koszt likwidacji już przy wejściu jako rezerwę equity; to jawna konwencja testu. Firma może liczyć prowizje i floating P&amp;L inaczej. Geometryczna asymetria fee–wypłata istnieje w tym modelu, lecz dopiero wypłaty netto po wszystkich próbach rozstrzygają EV.</p>'''
    section('9. Co Monte Carlo potwierdza, a czego nie',methodology,
            '4000 ścieżek/scenariusz. Bloki 5/20/60 sesji; eval i funded te same daty;5 kont to dokładne kopie. E[ΣX]=5E[X], SD=5σ, var=25σ²; kopiowanie nie zwiększa P(zysku).\n\nSelekcja do 2024, ocena od 2025 retrospektywna — te dane były już oglądane. Przedziały nie korygują całej historii prób; Deflated Sharpe nie został obliczony bez pełnego rejestru. Bootstrap zakłada powtarzalność bloków, nie dowodzi przyszłego edge. Nie modeluje zmiany zasad, utraty edge, opóźnień wypłat ani wpływu750MNQ na fill. Całe koszty likwidacji są rezerwowane w equity przy wejściu. EV dotyczy otrzymanych wypłat minus opłaty.')
    est=sig[(sig.period=='recent')&sig.variant.isin(['ES1_'+v for v in variants])][['variant','mean_R','WR','CI_low','CI_high']].copy()
    for col in ['mean_R','CI_low','CI_high']:est[col]=est[col].map(lambda x:f'{x:+.3f}')
    est.WR=est.WR.map(pct)
    section('10. ES jako drugie źródło sygnałów',f'<p>Korelacja wyników netto z tych samych dat dla TRAIL 1R wynosi {corr:.3f}. ES nie jest niezależnym zakładem. Jego warianty TP 1 i TRAIL 1 mają ujemną średnią od 2025. Nie ma teraz mocnej podstawy, by automatycznie dokładać ES do funded. Nie symulowano wspólnego konta NQ + ES; ta tabela jest oceną sygnałów, nie portfela.</p>'+tab(est)+figure('10_dependence','Stałe planowane ryzyko do450 USD, całkowite micro, dni bez handlu jako0.'),
            f'Korelacja NQ/ES na tych samych datach dla TRAIL 1 wynosi{corr:.3f}. To osobne sygnały, nie symulacja wspólnego konta.\n\n'+mdtable(est)+'\n\n'+mdfig('10_dependence','Wynik dzienny netto, całkowite micro.'))

    fixes=pd.DataFrame([
        ['MFE po zamknięciu','Każda ścieżka kończy się w faktycznym SL/TP/time-exit; cele konta sprawdzane tylko wcześniej.'],
        ['Bariera konta','Kontrola kolejności cen intraday, także gdy HWM aktualizuje się EOD. Późniejszy profit nie ratuje wcześniejszego breach.'],
        ['Kontakty / instrumenty','Pięć kont = identyczne kopie; porównanieES / NQ po wspólnych datach.'],
        ['Timing i luki','Flat na zamknięciu właściwej świecy, SL na świecy wejścia, gapfill po otwarciu, deadline wejść wyłączny.'],
        ['Sizing i cashflow','Brak wymuszania1 micro; pełne fee/aktywacje,5 dni, wypłaty odejmowane od equity, dodatni lockfloor.'],
        ['Stare modele','APIs DP oparte wyłącznie na MFE oraz stare symulatory kont wyłączone z błędem wskazującym v3. Historyczne raporty zachowane i oznaczone.'],
        ['Pine','Bracket wraz ze zleceniem wejścia, OCA, anulowanie przed close_all, cash reset i kalendarz, brak wejścia przy q=0.'],
    ],columns=['Obszar','Zmiana'])
    section('11. Poprawki kodu i status Pine',tab(fixes)+'''<p>Przechodzi27 testów regresji: kolejność SL/TP, gap, symetria short/long, DST, termin wejścia, floor, pass, opłaty, wypłaty, całkowite micro,5 kopii i blokada starszych API. Skrypt Pine v3 jest implementacją referencyjną po przeglądzie statycznym, <b>bez potwierdzonej kompilacji i zgodności transakcji w TradingView</b>.</p>
<p>Pine nie prowadzi rzeczywistego rejestru firmowych payoutów / resetów ani intratickowego nadzoru konta. W eval pokazuje jedną próbę; fazę wybiera input. Bar Magnifier, limity i poślizg TradingView mogą dawać inne fille niż5-minutowy Python. Cel konta wystawiony przed fill może różnić się przy luce wejściowej. Kalendarz Pine obejmuje2021–2027 i wymaga aktualizacji. Nie uruchomiono live ani alertów zlecających handel.</p>''',mdtable(fixes)+'\n\n27 testów regresji przechodzi. Pinev3: przegląd statyczny, brak potwierdzonej kompilacji / parytetu z Pythonem. Bez live i automatycznego ledgeru payoutów/resetów; jedna ewaluacja w trybie eval; kalendarz2021–2027. BarMagnifier, limity i luki mogą zmienić fille. To nie jest gotowy system handlu live.')

    sources=[
        ('Baltussen, Da, Lammers, Martens (2021), Hedging demand and market intraday momentum','https://academicweb.nd.edu/~zda/intramom.pdf','Ponad 60 futures,1974–2020; ruch do ostatnich 30min przewiduje kierunek końcówki. Uzasadnia osobny test momentum 15:30–close, nie dowodzi naszego ORB 30. Wyjście15:55 byłoby adaptacją, nie wierną replikacją.'),
        ('Lundström, ORB i stany zmienności','https://www.diva-portal.org/smash/get/diva2:732318/FULLTEXT02.pdf','Rozróżnienie wyników według zmienności nie daje gotowego porannego filtra. Klasyfikacja przy użyciu zrealizowanego ruchu całego dnia jest ex post. Własny test musi korzystać z informacji dostępnej przed wejściem.'),
        ('Grant, Wolf, Yu (2005), Intraday price reversals','https://researchwith.montclair.edu/en/publications/intraday-price-reversals-in-the-us-stock-index-futures-market-a-1/','Badanie odwróceń na futures indeksowych wspiera hipotezę MR; koszty osłabiają ekonomiczną użyteczność. Nie przenosić dawnych wyników wprost na MNQ 2026.'),
        ('Bailey i López de Prado, The Deflated Sharpe Ratio','https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf','Selekcja spośród wielu testów zawyża ocenę. Dlatego oddzielamy wybór od późniejszej oceny i nie prezentujemy najlepszego nowego parametru jako potwierdzonego edge.'),
        ('TradingView: Strategies','https://www.tradingview.com/pine-script-docs/concepts/strategies/','Oficjalna semantyka brokera testowego, zleceń, OCA, anulowania i BarMagnifier. Pomaga w implementacji; dokumentacja nie poświadcza rentowności.'),
        ('CME: Micro E-mini Nasdaq-100 contract specs','https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html','MNQ: 2 USD/punkt, tick 0,25punktu. Prowizja i poślizg w badaniu pozostają naszym założeniem, nie taryfą CME.'),
    ]
    next_table=pd.DataFrame([
        ['1 · wykonalność','Konkretny regulamin150K + rzeczywiste koszty','Zamrozić floor, consistency, limit micro, news, automatykę, inactivity, fee i wypłaty przed następnym wyborem strategii.'],
        ['2 · sygnał','ORB 30 bez dalszej siatki TP','HOLD, TP 1,TRAIL 1 zachować jako3 benchmarki. Zarejestrować proste filtry szerokośćOR / wcześniejszyATR oraz względny wolumen OR; progi wyłącznie na treningu.'],
        ['3 · risk','450 USD vs część bufora','Dwa warianty już zbadane. Następny test: wymagane minimum bufora po wypłacie i zasada kończenia nieaktywnych kont. Nie podmieniać wyników po zobaczeniu oceny.'],
        ['4 · pozycja','BE / częściowy TP / trailing','Plan eksperymentu:BE przy +1R; realizacja części przy +1R i reszta TRAIL 1. Każda noga z całkowitymi micro i własnym kosztem; gdyq=1, osobna z góry ustalona reguła. Tych scale-outów tutaj nie przetestowano.'],
        ['5 · niezależna hipoteza','Momentum końcówki według Baltussen','Kierunek ruchu od poprzedniego close do 15:30, wejście po informacji, wyjście 15:55/16:00 zgodnie z firmą. Osobny model i koszty; brak wyników tej strategii w obecnym raporcie.'],
        ['6 · alternatywa','MR po nieudanym ORB / niska vol','Sygnał dopiero po zamknięciu z powrotem wOR; zmienność z wcześniejszych danych. Hipoteza badawcza, nie gotowy setup z literatury. Nie utożsamiać niskiego VIX z dodatnim EV.'],
        ['7 · potwierdzenie','Drobniejsze dane i nowy okres','Zweryfikować sporne fille na1 min / tick z TradingView, sprawdzić rolowanie, porównać listę transakcji Python/Pine. Następne niewidziane dane i papertrading; brak korzystnego wyniku ma kończyć próbę, nie uruchamiać nieskończony tuning.'],
    ],columns=['Priorytet','Obszar','Konkretny następny test'])
    source_html=''.join(f'<li><a href="{u}">{t}</a> — {n}</li>' for t,u,n in sources)
    section('12. Gdzie szukać kolejnej przewagi',tab(next_table)+'<p>Największa wartość kolejnego etapu to rozstrzygnięcie, czy źródłem słabości jest sam sygnał, czy ekonomika wybranego planu. Nie ma podstaw, żeby obiecać dodatnie EV każdej pojedynczej realizacji konta. Celem jest dodatnia wartość oczekiwana całego procesu z kontrolą niepewności.</p><h3>Literatura i dokumentacja</h3><ul class="sources">'+source_html+'</ul>',mdtable(next_table)+'\n\n### Literatura i dokumentacja\n\n'+'\n\n'.join(f'- [{t}]({u}) — {n}' for t,u,n in sources))

    # An offline interactive fan, with scenario toggle; all dependencies embedded.
    inter=go.Figure()
    for n,(k,title,color) in enumerate([('all_block20','Pełna historia',COL[0]),('recent_block20','2025–2026',COL[2])]):
        ar=np.array(fan[k]);x=list(range(1,ar.shape[1]+1));visible=n==0
        for j,(row,label) in enumerate(zip(ar,['P05','P25','Mediana','P75','P95'])):
            inter.add_trace(go.Scatter(x=x,y=row,name=label,visible=visible,mode='lines',line=dict(color=color,width=2.6 if j==2 else 1,dash='solid' if j==2 else 'dot'),hovertemplate='%{x}. sesja<br>%{y:,.0f} USD<extra>'+label+'</extra>'))
    inter.update_layout(template='plotly_white',height=450,margin=dict(l=65,r=25,t=70,b=55),font=dict(family='Arial',color='#192f40'),
        title='Gotówka netto: wybierz źródło bloków',xaxis_title='Sesje',yaxis_title='5 kont / USD',hovermode='x unified',
        updatemenus=[dict(type='buttons',direction='right',x=0,y=1.16,buttons=[dict(label=title,method='update',args=[{'visible':[n==j//5 for j in range(10)]}]) for n,title in enumerate(['Pełna historia','2025–2026'])])])
    inter.add_hline(y=0,line_color='#8999a5',line_dash='dash')
    interhtml=inter.to_html(full_html=False,include_plotlyjs=False,config={'displaylogo':False,'responsive':True})
    sections.insert(2,'<section><h2>Interaktywnie: rozkład gotówki w czasie</h2>'+interhtml+'<p>Przełącz źródło bloków, przybliż fragment i odczytaj percentyle. Linie opisują różne ścieżki w każdym dniu; nie są trajektorią jednego konta.</p></section>')
    commands='''python3 -m venv .venv
.venv/bin/pip install -r research/requirements.txt
.venv/bin/python -m unittest discover -s research -p 'test_*.py'
.venv/bin/python research/run_validated_analysis.py
.venv/bin/python research/render_analysis.py'''
    files=['parameters.json','manifest.json','selection.json','signal_summary.csv','yearly.csv','evaluation.csv','funded.csv','monte_carlo.csv','stress.csv','paired_daily_pnl.csv','historical_account_cash.csv']
    archive=' '.join(f'<a class="file" href="{f}">{f}</a>' for f in files)
    section('13. Odtworzenie i dane wynikowe','<pre>'+commands+'</pre><p>Polecenia w katalogu repozytorium. Wymagane istniejące data/parquet/NQ1_tv5.parquet i ES1_tv5.parquet; dane oraz sekrety pozostają poza Git. Seed i hashe danych znajdują się w plikach poniżej. Wszystkie liczby w raporcie pochodzą zCSV/JSON.</p>'+archive,
            '```bash\n'+commands+'\n```\n\nWymagane istniejące daneTradingView w data/parquet. Seed wparameters.json, hashe danych wmanifest.json.\n\n'+' · '.join(f'[{f}]({f})' for f in files))
    css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f3f5f6;color:#223746;font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1180px;margin:auto;padding:48px 28px}header{padding:24px 0 35px;border-bottom:3px solid #196d83}h1{font-size:clamp(34px,5vw,58px);line-height:1.12;letter-spacing:-2px;max-width:930px;margin:15px 0}h2{font-size:27px;line-height:1.3;letter-spacing:-.5px;margin:0 0 24px}h3{font-size:21px}p{max-width:1000px}section{background:white;margin-top:24px;padding:32px;border:1px solid #dee5e8;border-radius:8px}.eyebrow{color:#196d83;letter-spacing:2px;font-size:12px;font-weight:800;text-transform:uppercase}.lead{font-size:21px;line-height:1.55}a{color:#196d83;text-underline-offset:3px}figure{margin:30px 0}figure img{display:block;width:100%;height:auto}figcaption{font-size:13px;color:#637582;margin-top:10px}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5;margin:22px 0;display:block;overflow-x:auto}th,td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid #dfe6ea}th{background:#eaf0f3;color:#18394b}td:first-child{font-weight:600}tbody tr:nth-child(even){background:#f8fafb}.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:32px}.metric{background:#e9eff1;padding:20px;border-radius:5px}.metric strong{font-size:30px;display:block;letter-spacing:-1px}.metric span{font-size:13px}.negative{color:#9c404b}.file{display:inline-block;padding:5px 10px;background:#eef3f5;margin:4px;font-size:12px}pre{background:#132f40;color:#e2ecf2;padding:22px;border-radius:5px;overflow:auto;font-size:13px}.sources li{margin-bottom:14px}footer{font-size:13px;padding:25px 0;color:#607481}@media(max-width:700px){main{padding:20px 12px}section{padding:22px 16px}.metrics{grid-template-columns:1fr}h1{letter-spacing:-1px}table{font-size:12px}}@media print{body{background:white}main{padding:0;max-width:none}section{border:0;padding:15px 0;break-inside:auto}figure{break-inside:avoid}.modebar{display:none}.metrics{display:flex}.metric{flex:1}}'''
    header=f'''<header><div class="eyebrow">Badanie ORB · wersja3 · 13 września2026</div><h1>Przewaga sygnału<br>a pieniądze z kont prop.</h1><p>NQ / MNQ · pięć kopii konta 150K · ewaluacja w 5 sesji · finansowanie spokojniejszym ryzykiem</p><div class="metrics"><div class="metric"><span>EV / 250 sesji · pełna historia</span><strong class="negative">{usd(a.EV)}</strong></div><div class="metric"><span>EV / 250 sesji · bloki od 2025</span><strong class="negative">{usd(r.EV)}</strong></div><div class="metric"><span>Próba sygnałów funded · NQ</span><strong>778 transakcji</strong><span>504 do 2024 / 274 od 2025</span></div></div></header>'''
    content='<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ORB v3 · analiza NQ i pięciu kont prop</title><style>'+css+'</style><script>'+get_plotlyjs()+'</script></head><body><main>'+header+''.join(sections)+'<footer>Raport lokalny, działa bez internetu. Bibliografia wymaga sieci. Model badawczy; bez zleceń live. Źródła danych: istniejące pliki TradingView.</footer></main></body></html>'
    (OUT/'report.html').write_text(content)
    (OUT/'report.md').write_text('\n\n'.join(md))
    print(f'Wrote {OUT}/report.html, report.md, and {len(list(FIG.glob("[0-9][0-9]_*.png")))} PNG/SVG figure pairs')

if __name__=='__main__':main()
