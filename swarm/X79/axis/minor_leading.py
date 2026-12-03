"""Certify leading cancellations in a maximal minor over its full coefficient ring.

The determinant permutation expansion uses an assignment bound on every
remaining row/column submatrix. Only terms within `depth` of that bound are
needed. Each returned coefficient is an exact FLINT multivariate polynomial.
"""

import argparse
import json
from functools import lru_cache
from pathlib import Path

from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx

from head_macaulay import exponents
from qslib import msolve


BAD=-1000000


def prepare(path, var, p, n, weights=None):
    f=msolve.parse_input(Path(path).read_text())
    assert f.char==0 and f.report.ok
    names=list(f.variables)
    u,v=[names.index(s) for s in ('v1','s2')]
    t=names.index(var)
    keep_vars=[i for i in range(len(names)) if i not in (u,v,t)]
    coeff_names=tuple(names[i] for i in keep_vars)
    ctx=(nmod_mpoly_ctx.get(coeff_names,p) if p else fmpz_mpoly_ctx.get(coeff_names))
    high=list(exponents([1,1],3)); idx={a:i for i,a in enumerate(high)}
    output=[]
    for eq in f.polys[:n]:
        hd=max(e[u]+e[v] for e in eq)
        for i,j in exponents([1,1],3-hd):
            row=[{} for _ in high]
            for e,c in eq.items():
                assert c.denominator==1
                val=int(c.numerator)%p if p else int(c.numerator)
                cell=row[idx[e[u]+i,e[v]+j]]
                cell.setdefault(e[t],{})[tuple(e[k] for k in keep_vars)]=val
            output.append([{k:ctx.from_dict(poly) for k,poly in q.items()} for q in row])
    return ctx,output


def leading(M,depth):
    n=len(M)
    d=[[max(cell,default=BAD) for cell in row] for row in M]
    @lru_cache(None)
    def cap(mask):
        i=mask.bit_count()
        if i==n:
            return 0
        return max((d[i][j]+cap(mask | 1<<j) for j in range(n)
                    if not mask>>j & 1 and d[i][j]!=BAD),default=BAD)
    @lru_cache(None)
    def top(mask,k):
        i=mask.bit_count()
        if i==n:
            return int(k==0)
        current=cap(mask)
        result=0
        for j,cell in enumerate(M[i]):
            b=1<<j
            if mask&b or not cell:
                continue
            rest=mask | b
            nextcap=cap(rest)
            sign=(-1)**(j-(mask&(b-1)).bit_count())
            for m,coef in cell.items():
                loss=current-nextcap-m
                if loss>k:
                    continue
                tail=top(rest,k-loss)
                if tail:
                    result+=sign*coef*tail
        return result
    upper=cap(0)
    found=[]
    for k in range(depth+1):
        q=top(0,k)
        found.append(0 if not q else len(q))
        if q:
            break
    return upper,found


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',default='swarm/X79/scratch/shear_universal_q.in')
    ap.add_argument('--var',default='f3')
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--n-eqs',type=int,default=6)
    ap.add_argument('--depth',type=int,default=5)
    ap.add_argument('--rows',default='0,1,2,3,4,5,6,7,8,9;0,1,2,3,4,5,6,7,8,10')
    args=ap.parse_args()
    _,M=prepare(args.input,args.var,args.prime,args.n_eqs)
    print('var',args.var,'prime',args.prime,'matrix',len(M),len(M[0]),flush=True)
    for subset in args.rows.split(';'):
        keep=list(map(int,subset.split(',')))
        upper,sizes=leading([M[i] for i in keep],args.depth)
        print(json.dumps(dict(rows=keep,upper=upper,sizes=sizes)),flush=True)


if __name__=='__main__':
    main()
