# Last updated 2026-11-27 02:22 by X47
"""Projective normal forms on the rank-drop locus of the finite g-edge sheet."""
import argparse
from functools import reduce
from itertools import combinations
from flint import fmpq_mpoly_ctx
from qslib import singular
from gcone import expand

P=65521

def run(a):
    R,fs=expand(a.core)
    xs,hs,ss=R.gens()
    zero=R.constant(0)
    M=[[row.get(e,zero) for e in ((1,0,0),(0,1,0),(0,0,1))] for row in fs]
    def cross(A,B):
        return [A[(i+1)%3]*B[(i+2)%3]-A[(i+2)%3]*B[(i+1)%3] for i in range(3)]
    V=cross(M[5],M[6]);d=reduce(lambda a,b:a.gcd(b),V)
    V=[v/d for v in V]
    ratios=[]
    for i,j in combinations(range(len(M)),2):
        W=cross(M[i],M[j])
        if not any(W):continue
        d=W[2]/V[2]
        assert all(w==d*v for w,v in zip(W,V))
        m=d.term_content().monoms()[0]
        d=d/hs**m[1]/ss**m[2]
        if d not in ratios:
            ratios.append(d)
    for label,rows in [('Vzero',V),('ratioszero',ratios)]:
        for j in range(3):
            names=['x','h','s','iv']+[f'u{i}' for i in range(3) if i!=j]
            C=fmpq_mpoly_ctx.get(tuple(names),ordering='degrevlex')
            F=[]
            for f in fs:
                d=min(map(sum,f))
                G=C.constant(0)
                for e,q in f.items():
                    if sum(e)!=d:continue
                    ex=(0,)+tuple(e[i] for i in range(3) if i!=j)
                    G+=C.from_dict({tuple(m)+ex:c for m,c in q.terms()})
                F.append(G)
            sc=[singular.ring(P,['x','h','s','iv'],name='r0'),singular.ideal(rows,char=P),
                'ideal J=I,iv*h*s-1;ideal G=std(J);',singular.emit('base_dim','dim(G)'),
                singular.ring(P,names,name='r1'),'ideal H=imap(r0,G);attrib(H,"isSB",1);',
                singular.ideal(F,char=P),'ideal J=H,reduce(I,H);ideal B=std(J);',
                singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),
                singular.emit('length','vdim(B)'),singular.emit('short','string(B[1])')]
            ans=singular.run('\n'.join(sc),timeout=60,max_rss_gb=2.5,cores='4-7')
            print(label,'normalized normal component','zwg'[j],ans.summary(),
                  ans.values if ans.ok else str(ans.raw_values)[:500],flush=True)
            if not ans.ok:raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('core');run(p.parse_args())
