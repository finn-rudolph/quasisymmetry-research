# Last updated 2026-11-27 00:52 by X45
"""Low-dimensional projections of the two double-wall systems using affine minors."""
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights
from audit import LANE
from itertools import combinations
from functools import reduce
from pathlib import Path
import pickle
for branch in ('KP2nd','KU2nd'):
    a,_=weights.read_input(LANE/'scratch'/'r1'/f'{branch}W1.ms')
    names=tuple(a.variables)
    ctx=nmod_mpoly_ctx.get(names,a.char,Ordering.degrevlex)
    v=dict(zip(names,ctx.gens()))
    b,d,r,h,s=(v[n] for n in ('e3_1','e3_3','e4_4','ph','ps'))
    j=names.index('e3_1')
    mask=set(names)-{'e3_1','e3_3','e4_4','ph','ps'}
    fs=[ctx.from_dict(f) for f in a.polys[:-2]]
    fs.sort(key=len)
    ls=[(f.derivative(j),f-b*f.derivative(j)) for f in fs
        if f.degrees()[j]==1 and all(not f.degrees()[names.index(n)] for n in mask)]
    minors=[A*D-B*C for (A,B),(C,D) in combinations(ls,2)]
    if branch=='KP2nd':
        final=[]
        for f in minors:
            final.append(f.resultant(fs[0],names.index('e4_4')))
    else:
        final=[f.resultant(q,names.index('e4_4')) for f,q in combinations(minors,2)]
    final=[f for f in final if f]
    print(branch,'projected terms and degrees',[ (len(f),f.degrees()[names.index('e3_3')]) for f in final],flush=True)
    gcd=reduce(lambda x,y: x.gcd(y),final)
    print('gcd',[(str(f) if len(f)<15 else (len(f),f.total_degree(),f.degrees()),e) for f,e in gcd.factor()[1]],flush=True)
    store=LANE/'scratch'/f'{branch}_projection.pkl'
    with store.open('wb') as cache:
        pickle.dump((names,[f.to_dict() for f in fs],[f.to_dict() for f in final],gcd.to_dict()),cache)
