# Last updated 2026-11-27 00:58 by X45
"""Use the already-required h-corner rank factors as unit pivots."""
import sys
from qslib import weights,msolve
from flint import nmod_mpoly_ctx, Ordering
from audit import LANE,P
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import reduce_ff,_coeffs_in,_strip_units

a,_=weights.read_input(LANE/'scratch/corner_wall.ms')
ns=a.variables
ctx=nmod_mpoly_ctx.get(ns,P,Ordering.degrevlex)
v=dict(zip(ns,ctx.gens()))
d,s=v['e3_3'],v['ps']
factors=[24*d-1,32*d-1,d,8*d-1]
fs=[ctx.from_dict(f) for f in a.polys[:-2]]
used3=('e3_1','e3_2','e3_3')
# Only accept additional pivots whose factors are in the two prescribed rank guards.
R=reduce_ff(fs,ctx,units=('ps',),params=used3,max_param_deg=12)
def monic(f):
    return f*pow(int(f.leading_coefficient()),-1,P)
print("introduced rank factors",[(str(g) if len(g)<15 else len(g)) for g in R["guards"]],flush=True)
assert all(monic(g) in list(map(monic,factors)) for g in R["guards"])
print('parameters of structural reduction',R['used'], 'guards',R['guards'],flush=True)
kap=ctx.from_dict(a.polys[-1]).derivative(ns.index('zg1'))
assert not divmod(kap,d*(8*d-1))[1]
for n,num,pv in R['elim']:
    j=ns.index(n); deg=kap.degrees()[j]
    if deg>0:
        kap=sum(c*num**k*pv**(deg-k) for k,c in _coeffs_in(kap,j,ctx).items())
        kap=_strip_units(kap,[ns.index('ps')],ctx)
guard=kap*s
for f in factors:
    guard*=f
vs=[n for i,n in enumerate(ns) if any(f.degrees()[i]>0 for f in R['polys']+[guard])]
path=LANE/'scratch/hsmall.ms'
w=msolve.write_input(path,R['polys'],P,vs,guards=[guard])
ans=msolve.run_msolve(path,mode='g2',linalg=2,threads=4,timeout=36,max_rss_gb=2.6)
print(ans.summary(),w.sha256,flush=True)
