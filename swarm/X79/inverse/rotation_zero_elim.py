"""Eliminate l,s from the h=0, j!=0 rotational chart by explicit minors."""
import argparse
from collections import defaultdict
from math import gcd,lcm
from itertools import combinations
from random import Random
from rotation_zero import build
from fibre import multiples
from flint import fmpq,fmpq_mpoly_ctx,nmod_mpoly_ctx

def determinant(matrix):
    a=[row.copy() for row in matrix];n=len(a);last=1;sign=1
    for i in range(n-1):
        r=next((j for j in range(i,n) if a[j][i]),None)
        if r is None:return 0*a[0][0]
        if r!=i:a[i],a[r]=a[r],a[i];sign=-sign
        pivot=a[i][i]
        for u in range(i+1,n):
            v=a[u][i]
            for j in range(i+1,n):
                z=pivot*a[u][j]-v*a[i][j]
                if i==0 or not z:a[u][j]=z
                else:
                    a[u][j],rem=divmod(z,last)
                    assert not rem
        last=pivot
    return sign*a[-1][-1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--p',type=int,default=0);ap.add_argument('--count',type=int,default=12);ap.add_argument('--rows-only',action='store_true');ap.add_argument('--stop-degree',type=int,default=0);ap.add_argument('--n',type=int,default=9);args=ap.parse_args();p=args.p
    _,fs,_=build(args.n,p,'nonzero');ctx=nmod_mpoly_ctx.get(('g','t'),p) if p else fmpq_mpoly_ctx.get(('g','t'));g,t=ctx.gens()
    if args.rows_only:
        for f in fs[:3]:print(f.factor())
        return 0
    mat=[];cols=sorted(multiples((1,1),3));zero=ctx.constant(0)
    for f in fs:
        q=defaultdict(dict)
        for (i,j,a,b),c in f.terms():q[a,b][i,j]=c
        deg=max(sum(e) for e in q);v={e:ctx.from_dict(coeff) for e,coeff in q.items()}
        for x,y in multiples((1,1),3-deg):mat.append([v.get((a-x,b-y),zero) for a,b in cols])
    indices=list(combinations(range(len(mat)),len(cols)));Random(716).shuffle(indices)
    def strip(f):
        if not f:return f
        for z in (g,t,t+2):
            while True:
                q,r=divmod(f,z)
                if r:break
                f=q
        if not p:
            n=0;d=1
            for _,c in f.terms():n=gcd(n,int(c.p));d=lcm(d,int(c.q))
            return f*fmpq(d,n)
        return f
    assert (0,0) in cols
    dets=[];resgcd=None
    for rs in indices[:args.count]:
        f=strip(determinant([mat[i] for i in rs]));
        if not f:continue
        print('minor',rs,'degrees',f.degrees(),'terms',len(f),flush=True)
        for rr,h in dets:
            R=strip(f.resultant(h,1))
            if not R:continue
            new=R if resgcd is None else R.gcd(resgcd)
            if resgcd is None or new!=resgcd:
                resgcd=new;print('new resultant gcd degree',resgcd.degrees(),flush=True)
            if resgcd.is_constant():
                print('PASS: no solution on this guarded chart, characteristic',p);return 0
        dets.append((rs,f))
    print('UNFINISHED gcd',resgcd,flush=True);return 3
if __name__=='__main__':raise SystemExit(main())
