# Last updated 2026-11-27 00:23 by X47
"""Exact common normal fan for three moving parameters with bounded jet coordinates."""
import argparse
import hashlib
import itertools
import math
import pickle
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull, QhullError
from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular

SIMPLEX=((1,0,0),(0,1,0),(0,0,1))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def prim(q):
    g=math.gcd(*q)
    return tuple(x//g for x in q)
def mix(a,b,u,v):return prim(tuple(u*x+v*y for x,y in zip(a,b)))
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])
def inward(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def clean(poly):
    poly=list(dict.fromkeys(poly))
    while len(poly)>=3:
        j=next((i for i in range(len(poly)) if det(poly[i-2],poly[i-1],poly[i])==0),None)
        if j is None:break
        del poly[j-1]
    return tuple(poly) if len(poly)>=3 else ()
def clip(poly,plane):
    if not poly:return ()
    v=[dot(p,plane) for p in poly]
    if min(v)>=0:return poly
    if max(v)<=0:return ()
    pts=[]
    for i,(a,b) in enumerate(zip(poly,poly[1:]+poly[:1])):
        u,t=v[i],v[(i+1)%len(v)]
        if u>=0:pts.append(a)
        if u*t<0:pts.append(mix(a,b,abs(t),abs(u)))
    return clean(pts)
def area(poly):
    a=poly[0]
    return sum((Fraction(det(a,b,c),sum(a)*sum(b)*sum(c)) for b,c in zip(poly[1:-1],poly[2:])),Fraction())
def subdivision(exps):
    # Floating hull is only a candidate list. Every region and exact covering area are certified below.
    if len(exps)>5:
        try: candidates=[exps[i] for i in ConvexHull(np.array(exps),qhull_options='QJ').vertices]
        except QhullError:candidates=exps
    else:candidates=exps
    result=[]
    for e in candidates:
        P=SIMPLEX
        for f in candidates:
            P=clip(P,sub(f,e))
            if not P:break
        if P:
            assert all(dot(sub(f,e),v)>=0 for v in P for f in exps)
            result.append(P)
    assert sum(map(area,result))==1
    return result
def fan(data,sign):
    regions=[SIMPLEX]
    for row in data:
        exps=sorted({tuple(s*v for s,v in zip(sign,m)) for m in row})
        cells=subdivision(exps)
        if len(cells)==1:continue
        out=[]
        for C in cells:
            for A in regions:
                P=A
                for u,v in zip(C,C[1:]+C[:1]):
                    P=clip(P,inward(u,v))
                    if not P:break
                if P:out.append(P)
        assert sum(map(area,out))==1
        regions=out
    samples={}
    for A in regions:
        for v in A:
            if min(v)>0:samples[v]=(1,(v,))
        for v,w in zip(A,A[1:]+A[:1]):
            mid=mix(v,w,1,1)
            if min(mid)>0:samples[mid]=(2,(v,w))
        samples[prim(tuple(map(sum,zip(*A))))]=(3,A)
    return samples,regions

def direction(rows,weight,cache):
    # Normalize h_init=1 by a root in a finite extension. s_init and g_init remain units.
    R=fmpq_mpoly_ctx.get(('x','z','w','s','g'),ordering='degrevlex')
    ps=[]
    p=65521
    for ds in rows:
        orders={m:dot(m,weight) for m in ds}
        order=min(orders.values())
        terms=[pair for m,v in orders.items() if v==order for pair in ds[m]]
        F=R.from_dict({m:fmpq(*c) for m,c in terms})
        assert len(terms)==len(F)
        mon=tuple(F.term_content().monoms()[0])
        F=F/R.from_dict({(0,0,0)+mon[3:]:1})
        lc=F.leading_coefficient()
        assert int(lc.p)%p and int(lc.q)%p
        F=F/lc
        if F.is_constant():return '-1','constant'
        ps.append(F)
    sig=tuple(map(str,ps))
    if sig not in cache:
        cmd=[singular.ring(p,['x','z','w','s','g','iv']),singular.ideal(ps,char=p),'ideal T=I,iv*s*g-1;ideal B=std(T);',
             singular.emit('dim','dim(B)')]
        ans=singular.run('\n'.join(cmd),cores='4-7',timeout=30,max_rss_gb=2.5)
        cache[sig]=(ans.values['dim'] if ans.ok else 'unfinished',ans.script_sha256[:12] if hasattr(ans,'script_sha256') else ans.summary().split('sha256 ')[1].split(';')[0])
    return cache[sig]

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('--signs',default='all')
    a=ap.parse_args();src=Path(a.core).read_bytes();D=pickle.loads(src);rows=[];cache={}
    for poly in D['polys']:
        groups={}
        for e,c in poly.items():
            m=tuple(map(int,e))
            groups.setdefault(m[3:],[]).append((m[:3]+m[4:],c))
        rows.append(groups)
    print('exact input',hashlib.sha256(src).hexdigest(),flush=True)
    for sign in itertools.product((1,-1),repeat=3):
        label=''.join('+' if s==1 else '-' for s in sign)
        if a.signs!='all' and label not in a.signs.split(','):continue
        dirs,regions=fan(rows,sign)
        print('sign h,s,g',label,'2D domains',len(regions),'all interior strata',len(dirs),flush=True)
        tally={}
        for d,(k,vertices) in sorted(dirs.items(),key=lambda v:(v[1][0],v[0])):
            weight=tuple(s*j for s,j in zip(sign,d))
            dim,how=direction(rows,weight,cache);tally[dim]=tally.get(dim,0)+1
            print(label,'coneDimension',k,'representative',weight,'dimension',dim,how,'generators',vertices,flush=True)
        print('counts',label,tally,flush=True)
