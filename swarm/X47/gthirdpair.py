# Last updated 2026-11-27 02:18 by X47
"""A second blow-up of the rank-two finite g-edge sheet, in the chart where V_g is a unit."""
import argparse
import pickle
from functools import reduce
from itertools import combinations
from math import comb
from pathlib import Path

from flint import fmpq_mpoly_ctx, fmpq
from qslib import msolve, singular
from gcone import expand

P=65521

def build(core):
    R,rows=expand(core)
    z=R.constant(0)
    normals=((1,0,0),(0,1,0),(0,0,1))
    lin=[[f.get(e,z) for e in normals] for f in rows]
    def cross(A,B):
        return [A[(i+1)%3]*B[(i+2)%3]-A[(i+2)%3]*B[(i+1)%3] for i in range(3)]
    V=cross(lin[5],lin[6]);d=reduce(lambda a,b:a.gcd(b),V)
    V=[v/d for v in V]
    assert all(not sum((m*v for m,v in zip(M,V)),z) for M in lin)
    S=fmpq_mpoly_ctx.get(('x','h','s','e','f'),ordering='degrevlex')
    def inc(p):return S.from_dict({tuple(t)+(0,0):q for t,q in p.terms()})
    _,h,s,e,f=S.gens()
    T=[inc(v) for v in V]
    assert all(int(c.q)%P for q in T for c in q.coeffs())
    A=[]
    for row in rows:
        d=min(map(sum,row))
        fs=[S.constant(0),S.constant(0),S.constant(0)]
        for (i,j,k),b in row.items():
            diff=d+2-i-j-k
            for a in range(min(i,diff)+1):
                for c in range(min(j,diff-a)+1):
                    order=i+j+k+a+c-d
                    fs[order]+=inc(b)*(comb(i,a)*comb(j,c))*T[0]**(i-a)*T[1]**(j-c)*T[2]**k*e**a*f**c
        assert not fs[0]
        # Strip common powers of h,s, which are units in this chart.
        present=[q for q in fs[1:] if q]
        m=[min(q.term_content().monoms()[0][i] for q in present) for i in (1,2)]
        A.append(tuple(q/(h**m[0]*s**m[1]) for q in fs[1:]))
    return S,A,T,inc(cross(lin[5],lin[6])[2])

def run(a):
    R,rows,V,de=build(a.core)
    base=['x','h','s','iv','e','f','jv']
    lc=lambda q:int(q.leading_coefficient().p)%P and int(q.leading_coefficient().q)%P
    norm=lambda q:q/q.leading_coefficient() if q and lc(q) else q
    fs=[norm(F) for F,_ in rows]
    initial=msolve.read_answer(a.necessary,mode='g2')
    assert initial.ok and list(initial.variables)==base[:4] and initial.char==P
    guard=singular.poly(de,char=P)
    sc=[singular.ring(P,base,name='r0'),
        'ideal N='+',\n'.join(initial.basis)+';attrib(N,"isSB",1);',
        singular.ideal(fs,char=P),
        f'ideal J=N,reduce(I,N),jv*reduce({guard},N)-1;option(redSB);ideal G=std(J);',
        singular.emit('dim','dim(G)'),singular.emit('length','vdim(G)'),singular.emit('size','size(G)'),
        singular.emit('short','string(G[1])')]
    if a.tangent:
        # Treat each base coordinate as varying and set the t-component of the tangent to 1.
        # The tangent condition is measured over the already computed finite scheme.
        ns=['dx','dh','ds','de','df']+base
        sc += [singular.ring(P,ns,name='r1'),'ideal GG=imap(r0,G);attrib(GG,"isSB",1);']
        for i,(F,H) in enumerate(rows):
            # Include each actual unnormalized row derivative and t-coefficient as a single expression.
            chars=[]
            for j,n in enumerate(ns[:5]):
                if (p:=F.derivative(j)):chars.append(n+'*('+singular.poly(p,char=P)+')')
            if H:chars.append('('+singular.poly(H,char=P)+')')
            sc += ['poly T%d=reduce(%s,GG);'%(i,'+'.join(chars) or '0')]
        sc += ['ideal J=GG,'+','.join('T'+str(i) for i in range(len(rows)))+';ideal C=std(J);',
               singular.emit('tangent_dim','dim(C)')]
    ans=singular.run('\n'.join(sc),timeout=90,max_rss_gb=2.5,cores='4-7')
    print('row lengths',[(len(f),len(g)) for f,g in rows],flush=True)
    print(ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:raise SystemExit(3)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('necessary');ap.add_argument('--tangent',action='store_true')
    run(ap.parse_args())
