"""Numerical pilot for a third lower-coordinate elimination after the high matrix.

The minors are calculated exactly over the stated finite field by a sparse
subset expansion. Purely modular output from this file is a diagnostic.
"""

import argparse
import itertools
import time
from functools import lru_cache

from flint import nmod_mpoly_ctx

from head_macaulay import build, exponents


SUBSETS=[(0,1,2,3,4,5,6,7,8,9),(0,1,2,3,4,5,6,7,8,10),
         (0,1,2,3,6,7,8,10,11,13),(0,1,2,4,5,7,8,11,12,13),
         (2,3,4,5,6,7,9,10,12,13),(0,2,3,5,6,9,10,11,12,13)]


def prepare(eqs,names,p):
    ctx=nmod_mpoly_ctx.get(tuple(names),p)
    hi={e:i for i,e in enumerate(exponents([1,1],3))}
    M=[]
    for sup,q in eqs:
        d=max(e[-2]+e[-1] for e in sup)
        for i,j in exponents([1,1],3-d):
            row=[{} for _ in hi]
            for e,c in q.items():
                row[hi[e[-2]+i,e[-1]+j]][e[:-2]]=c
            M.append([ctx.from_dict(v) for v in row])
    return M


def det(M):
    n=len(M)
    @lru_cache(None)
    def sub(mask):
        i=mask.bit_count()
        if i==n:
            return 1
        s=0
        for j,f in enumerate(M[i]):
            k=1<<j
            if not f or mask&k:
                continue
            t=sub(mask|k)
            if t:
                s+=(-1)**(j-(mask&(k-1)).bit_count())*f*t
        return s
    return sub(0)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--names',default='s1,f4,f3')
    ap.add_argument('--count',type=int,default=4)
    ap.add_argument('--stage',choices=['minors','first','second'],default='first')
    args=ap.parse_args()
    start=time.monotonic()
    names=args.names.split(',')
    eqs=build(args.n,names+['v1','s2'],args.prime,False,'swarm/X79/axis/generic_support.json')
    M=prepare(eqs,names,args.prime)
    pol=[]
    def info(q):
        return 'zero' if not q else (list(map(int,q.degrees())),len(q))
    for ix,keep in enumerate(SUBSETS[:args.count]):
        f=det([M[i] for i in keep]);pol.append(f)
        print('minor',ix,info(f),'seconds',round(time.monotonic()-start,2),flush=True)
    if args.stage=='minors':return
    first=[]
    for i in range(1,len(pol)):
        f=pol[0].resultant(pol[i],0);first.append(f)
        print('resultant',0,i,info(f),'seconds',round(time.monotonic()-start,2),flush=True)
    if args.stage=='first':return
    G=None
    for i,j in itertools.combinations(range(len(first)),2):
        f=first[i].resultant(first[j],1)
        if G is None:G=f
        else:G=G.gcd(f)
        print('second resultant',i,j,info(f),'gcd',info(G),'seconds',round(time.monotonic()-start,2),flush=True)


if __name__=='__main__':main()
