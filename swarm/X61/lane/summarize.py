"""Aggregate the completed search records. A record is not a distinct orbit."""
from collections import Counter
import json
from pathlib import Path

def rows(pattern):
    return [json.loads(line) for f in sorted(Path('runs').glob(pattern)) for line in f.read_text().splitlines()]
def accepted(r):
    return r.get('scaled_gap',1e99)<1e-6 and r.get('cost',1e99)<1e-7
def metric(r,field):
    return min((z[field] for z in r if field in z),default=None)
def show(label,**items):
    print(label,' '.join(f'{k}={v:.9g}' if isinstance(v,float) else f'{k}={v}' for k,v in items.items()))
def main():
    for label,patt,kind in [('A continuation','ac_*.jsonl',None),('A random','ar_*.jsonl',None),
                           ('B oval','br_*.jsonl','B-oval'),('B period continuation','br_*.jsonl','B-continue'),
                           ('B targeted','target_*.jsonl','B-target')]:
        r=rows(patt);r=[z for z in r if kind is None or z.get('kind')==kind]
        g=[z for z in r if accepted(z)]
        show(label,records=len(r),returns=len(g),min_range=metric(g,'spread'))
    for case in ['A','B']:
        r=[z for z in rows('f'+case.lower()+'_*.jsonl') if z.get('tag',[None])[0]==1]
        show(case+' simultaneous',records=len(r),min_range=metric(r,'spread'))
        r=rows('filter_'+case+'_*.jsonl')
        g=[z for z in r if z.get('scaled_gap',1e99)<1e-6 and z.get('cost',1e99)<1e-6]
        show(case+' point filters',records=len(r),fits=len(g),min_range=metric(g,'spread'))
    r=rows('closure_*.jsonl')
    for t in sorted({z['turn'] for z in r}):
        g=[z for z in r if z['turn']==t];show('A screw',turn=t,records=len(g),min_range=metric(g,'spread'))
    r=rows('bclosure_*.jsonl');g=[z for z in r if 'Kspread' in z]
    show('symmetric B screw',attempts=len(r),hits=len(g),min_range=metric(g,'Kspread'))
    r=rows('bif_*.jsonl')
    show('half maps',records=len(r),brackets=dict(Counter(i for z in r for i in z['brackets'])))
    r=rows('double_*.jsonl')
    g=[z for z in r if accepted(z) and abs(z['contrast']-z['delta'])<1e-6]
    show('doubled B',seeds=len({z['i'] for z in r}),hits=len(g),branches=len({z['i'] for z in g}),min_Kmax=metric(g,'Kmax'))
    r=rows('asym_*.jsonl');g=[z for z in r if accepted(z)]
    show('asymmetric B',brackets=len({z['i'] for z in r}),hits=len(g),branches=len({z['i'] for z in g}),min_range=metric(g,'spread'))
    r=rows('asymsearch_*.jsonl');g=[z for z in r if z.get('mode')=='g-cont' and accepted(z) and z['tag'][1]==0]
    show('asymmetric B follow-ups',records=dict(Counter(z.get('mode','error') for z in r)),pure_d=len(g))
    r=rows('angle_*.jsonl')
    show('centered force angle',records=len(r),accepted=sum(z.get('accepted',False) for z in r),
         pure_d=sum(z.get('accepted',False) and z.get('fraction')==1 for z in r))
    r=rows('generalclose_*.jsonl');g=[z for z in r if 'checkturn' in z]
    show('general B screw',attempts=sum(z.get('fraction')==.12 for z in r),hits=len(g),
         asymmetric=sum(z['relative_d']>.01 for z in g))
    r=[z for z in rows('geoA_*.jsonl') if z.get('N')==16]
    show('A Fourier',starts=len(r),best_differential=min(max(z['Id'],z['Pi'],z['Pr']) for z in r))
    for chart in ['one','two','interior']:
        r=[z for z in rows('stopA_*.jsonl') if z.get('N')==15 and z['kind']==chart]
        show('A '+chart+' stop',starts=len(r),best_differential=min(max(z['Id'],z['Pi'],z['Pr']) for z in r))
    for chart in ['regular','stops']:
        r=[z for z in rows('geom_'+chart+'_*.jsonl') if z.get('N')==14]
        show('B '+chart,starts=len(r),best_norm=metric(r,'norm'),best_differential=min(max(z['drS'],z['drT']) for z in r))
    r=[z for z in rows('lift_*.jsonl') if z.get('N')==14];show('B lift',starts=len(r),best_norm=metric(r,'norm'))
    for case in ['A','B']:
        r=[z for z in rows('torus_'+case+'_*.jsonl') if z.get('N')==10]
        show(case+' closed shapes',starts=len(r),best_max_raw=min(max(z['raw']) for z in r))
        r=[z for z in rows('identity_'+case+'_*.jsonl') if z.get('N')==10]
        if r:
            show(case+' one-circuit closure',starts=len(r),best_norm=metric(r,'norm'),
                 best_max_raw=min(max(z['raw']) for z in r))
    for case in ['A','Bs','Bg0','B']:
        r=rows('local_'+case+'_*.jsonl');show(case+' local jets',starts=len(r),best_unit=metric(r,'first_unit'))
    r=rows('geoshot_*.jsonl');g=[z for z in r if accepted(z)]
    show('pure-d shape-seeded shooting',records=len(r),attempts=sum(z.get('kind')=='pure-d-shot' for z in r),
         returns=len(g),min_range=metric(g,'spread'))
    r=rows('longB_*.jsonl')
    show('long pure-d shooting',records=len(r),returns=sum(accepted(z) for z in r))
    r=rows('cuspB_*.jsonl')
    if r:
        g=[z for z in r if z.get('cost',1e8)<1e-7 and z.get('gap',1e8)<1e-6]
        show('B ordinary cusp',screen=r[0]['screen'],eligible=r[0]['eligible'],starts=len(r),returns=len(g),
             best_refined_gap=metric(r,'gap'),min_range=metric(g,'spread'))
    r=rows('cusppair_*.jsonl')
    for force in [False,True]:
        s=[z for z in r if z.get('force')==force and 'gap' in z]
        g=[z for z in s if z['cost']<1e-7 and z['gap']<1e-6]
        show('B symmetric cusp pair',jet_constraint=force,attempts=len(s),returns=len(g),
             best_refined_gap=metric(s,'gap'))
    for s in rows('point_checks.jsonl'):
        show(s['case']+' original equations',samples=s['points'],max_Iprime=float(s['Iprime_max']),
             max_imag=float(s['imag_max']),min_real=float(s['real_min']),max_real=float(s['real_max']))
    for s in rows('cusp_refine.jsonl'):
        show('B cusp pair refinement',seed=s['seed'],gap=s['final_gap'],cusp_K=s['K_cusp'])
    r=rows('cusplocal_*.jsonl')
    for pure,extra in [(True,False),(False,False),(False,True)]:
        s=[z for z in r if z['pure']==pure and z['extra']==extra]
        show('B cusp jets',pure_d=pure,extra_equation=extra,starts=len(s),
             fits=sum(z['fitted']<1e-8 for z in s),min_through_order8=metric(s,'rest'))
    r=rows('cuspcontinue.jsonl')
    if r:show('B cusp jets continued',points=len(r),max_relative_fit=max(z['fit'] for z in r),
              sign_agreements=sum(z['K4']*z['v'][0]*z['v'][1]<0 for z in r),
              min_abs_K4=min(abs(z['K4']) for z in r),min_event_gap=metric(r,'gap1'))
    r=rows('cusp_precision.jsonl')
    if r:show('B cusp jets in multiprecision',points=len(r),max_fitted=max(float(z['fitted']) for z in r),
              negative_K4=sum(float(z['K4'])<0 for z in r))
    for fn in ['precision.json','precision_b.json']:
        p=json.loads(Path('runs',fn).read_text())
        show(fn,max_fitted_residual=max(abs(float(z)) for z in p['residual']))
if __name__=='__main__':main()
