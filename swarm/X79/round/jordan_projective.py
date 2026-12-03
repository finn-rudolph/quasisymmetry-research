"""Test genericity in Hessian data by weighted projective compactification in h2,V0,S1."""
import argparse
from fractions import Fraction as Q
from tilted_jordan import universal
from qslib import singular as S
ap=argparse.ArgumentParser()
ap.add_argument('--ell',default='3');ap.add_argument('--t',default='1');ap.add_argument('--g',default='4')
ap.add_argument('--n',type=int,default=9)
opts=ap.parse_args()
names=['h','v','y']
weights=(1,1,2)
test=list(map(Q,[opts.ell,opts.t,opts.g]))
ctx,eqs=universal(opts.n,0,lambda *v:None)
allforms=[]
allaffine=[]
for m,j,ff in eqs:
    dic=ff.to_dict()
    # Use the universal degree, before specializing Hessian data.
    w=max(sum(u*v for u,v in zip(mon[1:4],weights)) for mon in dic)
    form={}
    affine={}
    for (ell,h,v,s,t,g),cf in dic.items():
        ev=Q(int(cf.p),int(cf.q))*test[0]**int(ell)*test[1]**int(t)*test[2]**int(g)
        mon=(h,v,2*s)
        affine[mon]=affine.get(mon,0)+ev
        if sum(mon)==w:form[mon]=form.get(mon,0)+ev
    allforms.append({key:cf for key,cf in form.items() if cf})
    allaffine.append({key:cf for key,cf in affine.items() if cf})
print('universal degrees',[max(map(sum,f)) for f in allforms],flush=True)
ok=True
base=S.ring(0,names)+S.ideal(allforms,names)
for nm in names:
    cmd=base+'ideal J=I,'+nm+'-1; ideal G=std(J);'+S.emit('one','G[1]')
    ans=S.run(cmd,timeout=15,max_rss_gb=2)
    print('at infinity chart',nm,ans.value('one') if ans.ok else ans.reason,flush=True)
    ok=ok and ans.ok and ans.value('one')=='1'
cmd=S.ring(0,names)+S.ideal(allaffine,names)+'ideal G=std(I);'+S.emit('one','G[1]')
ans=S.run(cmd,timeout=15,max_rss_gb=2)
print('affine without pressure guard',ans.value('one') if ans.ok else ans.reason,flush=True)
ok=ok and ans.ok and ans.value('one')=='1'
if not ok:
    print('These minors do not certify a projectively empty fibre.',flush=True);raise SystemExit(3)
print('PASS: homogeneous specialized fibre empty, parameter projection misses a Zariski-open Hessian set.',flush=True)
