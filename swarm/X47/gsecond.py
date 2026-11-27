# Last updated 2026-11-27 00:19 by X47
"""The first transverse correction to the exact tangent line at the g-face."""
import argparse,pickle
from itertools import combinations
from functools import reduce
from pathlib import Path
from gcone import expand
from qslib import singular,msolve

def make(path,out,tests):
    R,rows=expand(path)
    x,h,s=R.gens();zero=R.constant(0)
    ix=[(1,0,0),(0,1,0),(0,0,1)]
    M=[[f.get(e,zero) for e in ix] for f in rows]
    def cross(A,B):return [A[(i+1)%3]*B[(i+2)%3]-A[(i+2)%3]*B[(i+1)%3] for i in range(3)]
    V=cross(M[5],M[6])
    d=reduce(lambda a,b:a.gcd(b),V); V=[v/d for v in V]
    def integral(q):
        return all(int(c.q)%65521 for c in q.coeffs())
    assert all(integral(q) for q in V)
    # Every row of normal degree r vanishes identically on V to that order, including over Q at moving base coordinates.
    P=[];Q=[]
    for f in rows:
        r=min(map(sum,f))
        def at(m):return V[0]**m[0]*V[1]**m[1]*V[2]**m[2]
        assert not sum((q*at(m) for m,q in f.items() if sum(m)==r),zero)
        P.append([sum((c*m[i]*at(tuple(v-int(k==i) for k,v in enumerate(m))) for m,c in f.items() if sum(m)==r and m[i]),zero) for i in range(3)])
        Q.append(sum((q*at(m) for m,q in f.items() if sum(m)==r+1),zero))
    def strip(f):
        m=f.term_content().monoms()[0]
        g=f/R.from_dict({(0,m[1],m[2]):1})
        assert int(g.leading_coefficient().p)%65521 and integral(g)
        return g/g.leading_coefficient()
    # Choose a fixed generically independent pair; primitive polynomial syzygies are legitimate across its minor wall.
    i,j=5,6
    pairs=[(i,j)]+[(i,l) for l in (7,0,15)]
    E={}
    for i,j in pairs:
        for l in range(len(P)):
            if l in (i,j):continue
            C=[cross(P[j],P[l])[2],cross(P[l],P[i])[2],cross(P[i],P[j])[2]]
            if not any(C):continue
            div=reduce(lambda a,b:a.gcd(b),C)
            C=[v/div for v in C]
            assert all(integral(c) for c in C)
            assert all(not sum((c*P[k][col] for c,k in zip(C,(i,j,l))),zero) for col in range(3))
            q=sum((c*Q[k] for c,k in zip(C,(i,j,l))),zero)
            if q:
                q=strip(q); E[str(q)]=q
    E=list(E.values())
    print('all rows have zero leading form on V. Second-order necessary equations',len(E),flush=True)
    print('sizes of smallest eight',sorted((len(q),tuple(map(int,q.degrees()))) for q in E)[:8],flush=True)
    dd=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in q.terms()} for q in E]
    Path(out).write_bytes(pickle.dumps((['x','h','s'],dd)))
    # Over the rank-two stratum, V is nonzero. Above rank<=1 we treat the original tangent cone separately.
    p=65521
    relevant=[q for q in E]
    I=singular.ideal(relevant,char=p)
    D=[cross(M[i],M[j]) for i,j in combinations(range(len(M)),2)]
    ratios=[]
    for W in D:
        if W[2]:
            ratio=W[2]/V[2]
            assert all(w==v*ratio for w,v in zip(W,V))
            ratios.append(strip(ratio))
    for label,polys in [('direction vanishes',V),('all cross-product multipliers vanish',ratios)]:
        sc=[singular.ring(p,['x','h','s','iv']),singular.ideal(polys,char=p),'ideal T=I,iv*h*s-1; ideal BB=std(T);',
            singular.emit('dim','dim(BB)'),singular.emit('gens','string(BB)')]
        ans=singular.run('\n'.join(sc),timeout=50,cores='4-7',max_rss_gb=2.6)
        print(label,ans.summary(),(ans.values['dim'],ans.values['gens'][:1000]) if ans.ok else ans.reason,flush=True)
        if not ans.ok: raise SystemExit(3)
    for var in tests:
        guard=h*s*(V[{'z':0,'w':1,'g':2}[var]] if var!='none' else 1)
        # Only invert the selected coordinate of V; the removed pure guard factors are already units.
        vs=['x','h','s','iv']
        ds=[{tuple(map(int,m))+(0,):int(c.p)*pow(int(c.q),-1,p)%p for m,c in q.terms()} for q in relevant]
        gd={tuple(map(int,m))+(1,):int(c.p)*pow(int(c.q),-1,p)%p for m,c in guard.terms()};gd[(0,)*4]=-1
        path=Path(out).with_suffix('.'+var+'.ms')
        info=msolve.write_input(path,ds+[gd],p,vs,keep_unused=True)
        ans=msolve.run_msolve(path,mode='g2',threads=4,timeout=90,max_rss_gb=2.7,max_pairs=300)
        print(var,info.sha256,ans.summary(),flush=True)
        if not ans.answer.ok:raise SystemExit(3)
        if not ans.answer.is_unit:
            sc=[singular.ring(p,vs),'ideal B='+','.join(ans.answer.basis)+';', 'attrib(B,"isSB",1);',
                singular.emit('dim','dim(B)'),singular.emit('length','vdim(B)')]
            sc.extend([singular.ideal(ratios,char=p),
                       'int j;int k;int nn=0;poly u;for(j=1;j<=size(I);j++){u=reduce(I[j],B);for(k=0;k<5;k++){u=reduce(u*u,B);}if(u!=0){nn++;}}',
                       singular.emit('multipliers_surviving_on_support','nn')])
            size=singular.run('\n'.join(sc),timeout=30,max_rss_gb=2,cores='4-7')
            assert size.ok
            print('residual dimension and quotient length',size.values,flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('out');ap.add_argument('--tests',default='g,z,w')
    a=ap.parse_args();make(a.core,a.out,a.tests.split(','))
