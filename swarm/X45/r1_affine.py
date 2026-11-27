# Last updated 2026-11-27 00:49 by X45
"""Eliminate the affine third-jet entry in the first equations of the double wall."""
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights
from audit import LANE
from itertools import combinations

def summary(f):
    u, fac=f.factor()
    return [(str(a) if len(a)<22 else (len(a),a.total_degree(),a.degrees()),j) for a,j in fac]

for branch in ('KP2nd','KU2nd'):
    parsed,sha=weights.read_input(LANE/'scratch/r1'/f'{branch}A1.ms')
    names=tuple(parsed.variables)
    ctx=nmod_mpoly_ctx.get(names,parsed.char,Ordering.degrevlex)
    v=dict(zip(names,ctx.gens()))
    fs=[ctx.from_dict({m:int(c)%parsed.char for m,c in f.items()}) for f in parsed.polys[:-1]]
    d,b,r,h,s=(v[n] for n in ('e3_3','e3_1','e4_4','ph','ps'))
    bz=names.index('e3_1')
    es=[f for f in fs if f.degrees()[bz]==1 and not f.derivative(names.index('e4_2'))]
    images=[ctx.constant(0) if n=='e3_3' else h**3*s if n=='e4_4' else a for n,a in v.items()]
    print(branch,'helical-plane vanishing',sum(not f.compose(*images) for f in fs),'of',len(fs),flush=True)
    # Set e3_1=0 for the constant terms; then form the minors that are necessary even at a vanishing pivot.
    ess=sorted(es,key=len)
    ls=[(f.derivative(bz),f-b*f.derivative(bz)) for f in ess]
    print('linear system sizes',[len(f) for f in ess],flush=True)
    for i,j in combinations(range(len(ess)),2):
        A,B=ls[i]; C,D=ls[j]
        x=A*D-B*C
        if x:
            print(i,j,summary(x),flush=True)
    print('coeff 0',summary(ls[0][0]),flush=True)
