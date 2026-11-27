# Last updated 2026-11-27 02:25 by X47
"""A second blow-up of the rank-two finite g-edge sheet, in the chart where one component of the primitive V is a unit."""
import argparse
from functools import reduce
from itertools import combinations
from pathlib import Path
from math import comb

from flint import fmpq_mpoly_ctx
from qslib import msolve, singular
from gcone import expand

P=65521

def build(core,pivot):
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
    I,J=[i for i in range(3) if i!=pivot]
    for row in rows:
        d=min(map(sum,row))
        fs=[S.constant(0),S.constant(0)]
        for powers,b in row.items():
            k=sum(powers)-d
            if k>=2:continue
            value=inc(b)
            for q,u in enumerate(powers):
                value*=T[q]**u
            fs[k]+=value
            if k==0:
                for q,var in [(I,e),(J,f)]:
                    if not powers[q]:continue
                    part=inc(b)*powers[q]*var
                    for r,u in enumerate(powers):
                        part*=T[r]**(u-int(r==q))
                    fs[1]+=part
        assert not fs[0]
        q=fs[1]
        if q:
            m=q.term_content().monoms()[0]
            q=q/(h**m[1]*s**m[2])
        A.append(q)
    # At V_pivot !=0 every rank-two point has a nonzero complementary linear minor.
    minors=[]
    for U,W in combinations(lin,2):
        d=U[I]*W[J]-U[J]*W[I]
        if d:
            g=d.term_content().monoms()[0]
            minors.append(inc(d/(R.gen(1)**g[1]*R.gen(2)**g[2])))
    return A,minors

def run(a):
    pivot='zwg'.index(a.chart)
    rows,minors=build(a.core,pivot)
    base=['x','h','s','iv','e','f']
    lc=lambda q:int(q.leading_coefficient().p)%P and int(q.leading_coefficient().q)%P
    norm=lambda q:q/q.leading_coefficient() if q and lc(q) else q
    fs=[norm(F) for F in rows if F]
    initial=msolve.read_answer(a.necessary,mode='g2')
    assert initial.ok and list(initial.variables)==base[:4] and initial.char==P
    sc=[singular.ring(P,base,name='r0'),
        'ideal N='+',\n'.join(initial.basis)+';attrib(N,"isSB",1);',
        singular.ideal(fs,char=P),
        'ideal J=N,reduce(I,N);option(redSB);ideal G=std(J);',
        singular.emit('dim','dim(G)'),singular.emit('length','vdim(G)'),singular.emit('size','size(G)'),
        singular.ideal(minors,char=P),
        'int i;int j;int count=0;poly q;for(i=1;i<=size(I);i++){q=reduce(I[i],G);for(j=0;j<5;j++){q=reduce(q*q,G);}if(q!=0){count++;}}',
        singular.emit('non_nilpotent_complementary_minors','count')]
    if a.control:
        sc.append(singular.emit('control','string(J)'))
    ans=singular.run('\n'.join(sc),timeout=90,max_rss_gb=2.5,cores='4-7')
    print('chart',a.chart,'row lengths',list(map(len,rows)),'complementary minors',len(minors),flush=True)
    print(ans.summary(),{k:v for k,v in ans.values.items() if k!='control'} if ans.ok else ans.reason,flush=True)
    if not ans.ok:raise SystemExit(3)
    if a.control:
        check_rows=[msolve.parse_polynomial(f,base) for f in ans.values['control'].split(',') if f!='0']
        dest=Path(a.control)
        info=msolve.write_input(dest,check_rows,P,base,keep_unused=True)
        proof=msolve.run_msolve(dest,mode='g2',linalg=2,threads=4,timeout=45,max_rss_gb=2.4)
        print('modular F4 control',info.sha256,proof.summary(),flush=True)
        assert proof.answer.ok and proof.answer.is_unit
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('necessary');ap.add_argument('chart',choices=['z','w','g']);ap.add_argument('--control')
    run(ap.parse_args())
