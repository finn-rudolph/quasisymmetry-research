# Last updated 2026-11-27 15:06 by X51
"""Rank and quadratic probe on the pole chart's principal rank divisor."""
from flint import nmod_mat
from a_f2 import geometry, P

r,J,Q,R,labels,tangent=geometry(P)
h,s,ih,iss,b,e42=r.ctx.gens()
assert R.degrees()[-1]==1
delta=R.derivative(5)
const=R-delta*e42
for H,S,B in [(3,7,11),(1,2,3),(17,11,1),(3,7,19),(3,7,1)]:
    prefix=(H,S,pow(H,-1,P),pow(S,-1,P),B)
    a=int(delta(*prefix,0))
    if not a:
        continue
    at=(*prefix,(-int(const(*prefix,0))*pow(a,-1,P))%P)
    assert not R(*at)
    mat=[[int(f(*at)) for f in row] for row in J]
    quad=[int(f(*at)) for f in Q]
    print("F rank divisor",at,"tangent",[int(f(*at)) for f in tangent],
          "J, [J|Z], [J|Z|Q]",nmod_mat([x[:3] for x in mat],P).rank(),
          nmod_mat(mat,P).rank(),nmod_mat([x+[v] for x,v in zip(mat,quad)],P).rank())
