# Last updated 2026-11-21 20:33 by X40
"""Small exact finite-field tail check for M25's levels1,3 only.
Run via swarm/sw run X40, with output redirected inside X40/runs.
The five persistent low coordinates are fixed numerically to prevent growth.
This is one parameter/data point and one exporter; it is a CLAIM, not a formal theorem.
"""
import argparse, sys, time
sys.path.insert(0,'swarm/M25')
from slice import setup
from pjet import jet_stage
ap=argparse.ArgumentParser()
ap.add_argument('--L',type=int,default=12)
ap.add_argument('--p',type=int,default=65521)
args=ap.parse_args()
low={'k1':11,'h1':13,'k2':17,'g1':19,'g2':23}
E=setup(args.p,args.L,3,0,5,7,extra_num=low,verbose=False)
E.max_level=3
# A gamma_m with m>=9 has normal degree >=9 in chi. The residuals
# differentiate chi at most four times, so it cannot enter normal levels<=3.
# Set these irrelevant coordinates to zero instead of counting them as free tails.
for name in E.names:
    if name[0] in 'GK' and int(name[1:].split('_')[0])>=9:
        E.val[name]=E.zero
print('CLAIM one engine, one point, p=',args.p,'L=',args.L,flush=True)
print('parameters k0,h0,a0,g0,s0 = 1,3,0,5,7; fixed low data',low,flush=True)
print('Only normal levels1,3; gamma_m>=9 fixed zero because they do not enter.',flush=True)
t0=time.time()
for w in range(5,args.L+1):
    E.solve_stage(w)
    eliminated=E.solve_core_linear()
    nonzero=[(st,f) for st,f in E.conditions if not f.is_zero()]
    used=sorted({E.names[i] for st,f in nonzero for i,d in enumerate(f.degrees()) if d})
    pending=[n for n in E.pending if n[0] not in 'GK']
    harmonics=[n for n in E.pending if n[0] in 'GK']
    print('stage',w,'eliminated',eliminated,'core',E.core,'pending',pending,
          'pending_harmonics',harmonics,'conditions',len(nonzero),'condition_variables',used,
          'seconds',round(time.time()-t0,3),flush=True)
    assert not nonzero, 'Unexpected lower-level compatibility condition at this data point'
    if w>=8:
        assert not E.core, 'Five low data did not determine the persistent core'
        assert len(pending)==6, 'Unexpected transient-tail count'
        assert not harmonics, 'An uneliminated relevant harmonic coordinate remains'
        # Every other coordinate should have a value, and free coordinates
        # may occur only in the displayed six-dimensional transient tail.
        active=set(E.core+pending)
        val_support={E.names[i] for n,f in E.val.items() if jet_stage(n)<=w
                     for i,d in enumerate(f.degrees()) if d>0}
        assert val_support<=active, (w,val_support-active)
print('PASS: no compatibility row through stage',args.L,
      'and six transient top coordinates at stages8..L.',flush=True)
print('Stable low determinations',{n:str(E.val[n]) for n in ('k3','h2','h3','a2','a3')},flush=True)
