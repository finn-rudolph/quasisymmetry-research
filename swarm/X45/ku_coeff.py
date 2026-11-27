# Last updated 2026-11-27 00:55 by X45
"""Project the U=0 branch further on the complementary P5-unit patch."""
from flint import nmod_mpoly_ctx, Ordering
from audit import LANE,P
from wall import build
from wzero import coefficients
from audit import load,parts
import sys
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import reduce_ff,_coeffs_in,_strip_units

dst, eq9, eq10, kap, fp5, U=build()
ns=list(dst.names())
v=dict(zip(ns,dst.gens()))
base=eq9+eq10[:4]+[kap,U]
res=reduce_ff(base,dst,units=('ph','ps'),param_pivots=False,verbose=False)
assert not res['guards']
ids=[ns.index(n) for n in ('ph','ps')]
def transport(f):
    for n,num,pivot in res['elim']:
        j=ns.index(n)
        d=f.degrees()[j]
        if d>0:
            f=_strip_units(sum(c*num**i*pivot**(d-i) for i,c in _coeffs_in(f,j,dst).items()),ids,dst)
    return f
p5=transport(fp5)
print('P5',p5.factor(),flush=True)
for f in sorted(res['polys'],key=len):
    if len(f)>1600:
        break
    print('row',len(f),'jet coefficients',flush=True)
    for n in ('e3_1','e4_2','e5_1'):
        i=ns.index(n)
        if f.degrees()[i]==1:
            c=f.derivative(i)
            print(n, [(str(q) if len(q)<17 else len(q),e) for q,e in c.factor()[1]],
                  'P5 unit factor',not divmod(c,p5)[1],flush=True)
