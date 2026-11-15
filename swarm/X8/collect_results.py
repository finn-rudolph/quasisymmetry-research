"""Collect deliberately selected runs; failed branches are excluded explicitly."""
import csv
import glob
import json
import os
import pickle
import numpy as np

selected=[]
for N in (3,4,5):
    for nf in (5,7,9,13,17,21,25):
        if N==3 and nf<9:continue
        fn=f'swarm/X8/runs/term_lit_N{N}_nf{nf}.pkl'
        if os.path.exists(fn):selected.append(('resolution',fn))
for fn in sorted(glob.glob('swarm/X8/runs/scan[45]_*_a*.pkl')):
    selected.append(('amplitude',fn))
if os.path.exists('swarm/X8/runs/term_N4_a014.pkl'):
    selected.append(('amplitude','swarm/X8/runs/term_N4_a014.pkl'))
if os.path.exists('swarm/X8/runs/term_N4_a025_nf17.pkl'):
    selected.append(('amplitude','swarm/X8/runs/term_N4_a025_nf17.pkl'))
if os.path.exists('swarm/X8/runs/scan4_upper_last.pkl'):
    selected.append(('amplitude','swarm/X8/runs/scan4_upper_last.pkl'))
if os.path.exists('swarm/X8/runs/scan5_upper_last.pkl'):
    selected.append(('amplitude','swarm/X8/runs/scan5_upper_last.pkl'))
for fn in sorted(glob.glob('swarm/X8/runs/term_N4_profile_nf*.pkl')):
    selected.append(('free-amplitude',fn))
rows=[];seen=set()
for series,fn in selected:
    m=pickle.load(open(fn,'rb'))['meta']
    a=m['args'];nf=a['nf']
    key=(series,a['N'],nf,round(m['axis_cos'],12))
    if key in seen:continue
    seen.add(key)
    low=sum(v*v for k,v in m['toroidal'].items() if int(k)<=nf)**.5
    tail=sum(v*v for k,v in m['toroidal'].items() if int(k)>nf)**.5
    rows.append(dict(series=series,order=a['N']-1,N=a['N'],nf=nf,amp=m['axis_cos'],
                     F=m['F'],low=low,tail=tail,iota=m['iota'],eta=m['eta'],
                     maxcoef=m['maxcoef'],kappa_min=m['kappa_min'],
                     section_jac_min=m.get('section_jac_min'),
                     gradient=m.get('optimality'),status=m.get('status'),file=fn))
with open('swarm/X8/runs/summary.json','w') as f:json.dump(rows,f,indent=2)
with open('swarm/X8/runs/summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for d in rows:
    print('%s order%d nf%d a%.5f F%.8e tail%.2e io%.6f eta%.5f grad%s'%
          (d['series'],d['order'],d['nf'],d['amp'],d['F'],d['tail'],d['iota'],d['eta'],d['gradient']))

if os.environ.get('X8_PLOT'):
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(10,4.2))
    colors={2:'#196f93',3:'#bd4c3f',4:'#6e4b8f'}
    for order in (2,3,4):
        ds=sorted([d for d in rows if d['series']=='resolution' and d['order']==order],key=lambda d:d['nf'])
        if ds:axes[0].semilogy([d['nf'] for d in ds],[d['F'] for d in ds],'o-',color=colors[order],
                              label=f'QS order {order}'+(' (upper bounds)' if order==2 else ''))
    for order in (3,4):
        ds=[d for d in rows if d['series']=='amplitude' and d['order']==order]
        base_nf=13 if order==3 else 9
        ds += [d for d in rows if d['series']=='resolution' and d['order']==order and d['nf']==base_nf]
        unique={}
        for d in ds:
            key=round(d['amp'],7)
            if key not in unique or d['nf']>unique[key]['nf']:unique[key]=d
        ds=sorted(unique.values(),key=lambda d:d['amp'])
        label=f'QS order {order}, nf='+('13–17' if order==3 else '9 (unresolved)')
        if ds:axes[1].semilogy([d['amp'] for d in ds],[d['F'] for d in ds],'o-',color=colors[order],label=label)
    ds=[d for d in rows if d['series']=='free-amplitude']
    if ds:
        best=max(ds,key=lambda d:d['nf'])
        axes[1].semilogy([best['amp']],[best['F']],'*',ms=11,color=colors[3],label='free-amplitude local minimum')
    axes[0].set_xlabel('Fourier harmonics per function')
    axes[1].set_xlabel('Fixed radial axis coefficient')
    for ax in axes:
        ax.set_ylabel('Terminal equation residual norm')
        ax.grid(alpha=.25);ax.legend(fontsize=8)
    fig.suptitle('Vacuum near-axis continuation: one stellarator-symmetric QA basin',fontsize=11)
    fig.tight_layout()
    fig.savefig('swarm/X8/runs/floors.png',dpi=180)
    fig.savefig('swarm/X8/runs/floors.pdf')
    fn='swarm/X8/runs/regularity_final.jsonl'
    if os.path.exists(fn):
        rs=[json.loads(line) for line in open(fn)]
        rs=[d for d in rs if d['nf']>=9]
        base=rs[0];b=base['geometry'][-1]['derivative_norms']
        fig,ax=plt.subplots(figsize=(6.5,4.2))
        for k,label in [(0,r'$\|x_4\|_2$'),(1,r'$\|\partial_\phi x_4\|_2$'),
                        (3,r'$\|\partial_\phi^3 x_4\|_2$')]:
            ax.semilogy([d['nf'] for d in rs],
                        [d['geometry'][-1]['derivative_norms'][k]/b[k] for d in rs],
                        'o-',label=label)
        ax.semilogy([d['nf'] for d in rs],[d['tau_max']/base['tau_max'] for d in rs],
                    's--',label='maximum axis torsion')
        ax.set_xlabel('Fourier harmonics per function')
        ax.set_ylabel('Ratio to nf=9')
        ax.set_title('Fourth-order coordinate geometry grows rougher')
        ax.grid(alpha=.25);ax.legend();fig.tight_layout()
        fig.savefig('swarm/X8/runs/regularity.png',dpi=180)
        fig.savefig('swarm/X8/runs/regularity.pdf')
