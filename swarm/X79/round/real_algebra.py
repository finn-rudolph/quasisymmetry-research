"""Fixed-point and guarded universal diagnostics for the real-exponent pure-shear chart."""
import argparse
from pathlib import Path
from flint import fmpq
from real_round import universal,primitive,PNAMES
from qslib import singular as S
ap=argparse.ArgumentParser()
ap.add_argument('--n',type=int,default=9);ap.add_argument('--p',type=int,default=0)
ap.add_argument('--fixed',default='')
ap.add_argument('--timeout',type=int,default=10);ap.add_argument('--inspect',action='store_true')
ap.add_argument('--solver',choices=['std','slimgb'],default='std')
a=ap.parse_args()
ctx,rr=universal(a.n,a.p)
h,v,k,s,E=ctx.gens()
if a.inspect:
    f=rr[0][-1]
    print('F6 factors',[(q.total_degree(),int(m)) for q,m in f.factor()[1]],flush=True)
    print('F6 coeff k',f.derivative(2).factor(),flush=True)
    f=f.subs({2:0})
    for k0 in range(4):
        for l in range(3):
            ff=f
            for j in range(k0):ff=ff.derivative(0)
            for j in range(l):ff=ff.derivative(1)
            z=ff.subs({0:0,1:0})
            if z and k0+l>=3:print('h,v derivative',k0,l,z.factor(),flush=True)
    for m,j,f in rr:
        print('F',m,j,'factor',[(q.total_degree(),r) for q,r in f.factor()[1]],flush=True)
    raise SystemExit(0)
fixed={}
for pair in a.fixed.split(','):
    if pair:
        name,value=pair.split('=');fixed[PNAMES.index(name)]=int(value)
polys=[f.subs(fixed) for m,j,f in primitive(ctx,rr)]
guard=(v*s*(s-1)*E).subs(fixed)
remain=[i for i in range(len(PNAMES)) if i not in fixed]
names=[PNAMES[i] for i in remain]+['zg']
def trim(f):
    return {tuple(int(m[i]) for i in remain)+(0,):c for m,c in f.terms()}
fguard=trim(guard);gg={m[:-1]+(1,):c for m,c in fguard.items()};gg[(0,)*len(names)]=-1
body=S.ring(a.p,names)+S.ideal([trim(f) for f in polys]+[gg],names)
body+='ideal G='+a.solver+'(I);'+S.emit('basis','G')
ans=S.run(body,timeout=a.timeout,max_rss_gb=1.65)
print('fixed',fixed,'characteristic',a.p,ans.summary(),flush=True)
if not ans.ok:raise SystemExit(3)
print('basis',ans.value('basis'),flush=True)
if ans.value('basis')!='1':raise SystemExit(3)
print('PASS: complete stated guarded chart excluded.',flush=True)
