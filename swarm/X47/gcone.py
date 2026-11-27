# Last updated 2026-11-27 00:08 by X47
"""Exact tangent-cone equations on g1=0, z=0, w=h³s, over every (x,h,s) with hs nonzero."""
import argparse,pickle
from itertools import combinations
from math import comb
from functools import reduce
from edgeforms import build
from pathlib import Path
from flint import fmpq_mpoly_ctx
from qslib import singular,msolve

def expand(path,limit=6):
    ns,ctx,fs=build(path)
    R=fmpq_mpoly_ctx.get(('x','h','s'),ordering='degrevlex')
    rows=[]
    for f in fs:
        sums={}
        for (x,z,w,h,s,g),c in f.terms():
            x,z,w,h,s,g=map(int,(x,z,w,h,s,g))
            for j in range(min(w,limit-z-g)+1):
                m=(x,h+3*(w-j),s+w-j)
                d=sums.setdefault((z,j,g),{})
                d[m]=d.get(m,0)+comb(w,j)*c
        rows.append({m:q for m,d in sums.items() if (q:=R.from_dict(d))})
    return R,rows

def calc(path):
    R,rows=expand(path)
    zero=R.constant(0); ix=[(1,0,0),(0,1,0),(0,0,1)]
    lin=[[f.get(e,zero) for e in ix] for f in rows]
    A=lin[5];B=lin[6]
    V=[A[(i+1)%3]*B[(i+2)%3]-A[(i+2)%3]*B[(i+1)%3] for i in range(3)]
    div=reduce(lambda x,y:x.gcd(y),V)
    V=[q/div for q in V]
    assert all(not sum((j*k for j,k in zip(V,r)),zero) for r in lin)
    def cf(f,n):
        return sum((c*V[0]**z*V[1]**w*V[2]**g for (z,w,g),c in f.items() if z+w+g==n),zero)
    eq=[]
    for i,f in enumerate(rows):
        d=min(sum(e) for e in f)
        q=cf(f,d)
        print('normal form',i,'degree',d,'on kernel',len(q),'terms',flush=True)
        if q:eq.append(q)
    # Determinant-augmented second-order obstructions, valid even when the originally selected minor vanishes:
    # any row syzygy with exact coefficients yields a row with no linear term, hence its quadratic part must vanish.
    Q=[cf(f,2) for f in rows]
    syzrows=[]
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3
        def minor(i,j): return lin[i][a]*lin[j][b]-lin[i][b]*lin[j][a]
        for i,j,l in combinations(range(len(rows)),3):
            coeff=[minor(j,l),minor(l,i),minor(i,j)]
            if not any(coeff): continue
            c=reduce(lambda a,b:a.gcd(b),coeff); coeff=[t/c for t in coeff]
            assert all(not sum((lin[m][v]*t for m,t in zip((i,j,l),coeff)),zero) for v in range(3))
            q=sum((Q[m]*t for m,t in zip((i,j,l),coeff)),zero)
            if q:syzrows.append(q)
    eq+=syzrows
    def strip(f):
        m=f.term_content().monoms()[0]
        g=f/R.from_dict({(0,m[1],m[2]):1})
        return g/g.leading_coefficient()
    eq=list({str(strip(f)):strip(f) for f in eq}.values())
    print('necessary eqs normalized',[(len(f),f.degrees()) for f in eq],flush=True)
    return R,rows,lin,V,eq

if __name__=='__main__':
    import sys
    R,rows,lin,V,eq=calc(sys.argv[1]);vs=['x','h','s','iv']
    p=65521
    out=[{tuple(map(int,m))+(0,):int(c.p)*pow(int(c.q),-1,p)%p for m,c in q.terms()} for q in eq]
    out.append({(0,1,1,1):1,(0,0,0,0):-1})
    info=msolve.write_input(sys.argv[2],out,p,vs,keep_unused=True)
    ans=msolve.run_msolve(sys.argv[2],mode='g2',threads=4,timeout=100,max_rss_gb=2.7)
    print('kernel contraction system, hs != 0',info.sha256,ans.summary(),flush=True)
    if not ans.answer.ok:raise SystemExit(3)
    if not ans.answer.is_unit:
        print('shortest',sorted(ans.answer.basis,key=len)[0][:300],flush=True)
    dd=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in eq]
    Path(sys.argv[3]).write_bytes(pickle.dumps((['x','h','s'],dd)))
