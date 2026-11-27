# Last updated 2026-11-27 10:30 by X48
"""Univariate rank-six certificate for the K0 quadratic pencil at fixed h,s."""
import argparse
from functools import lru_cache
from itertools import combinations

from flint import nmod_poly
from i105_exact import P, data, g_coefficient
from i105_order2 import evaluate_series, load_normal, row_operations, source_to_mod
from i105_k0_chart import chart


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("h",type=int)
    ap.add_argument("s",type=int)
    ap.add_argument("--backup",action="store_true")
    args=ap.parse_args()
    h,s=args.h,args.s
    ring,R,num,normal,cols,top,den,fs,G=chart(P)
    names,graph,_,mat,pivots,active,*_=load_normal(ring)
    ctx,_,rows,*_=data()
    gindex=names.index("pg")
    jc=[names.index(n) for n in normal]
    a,b,c=ring.names.index("e3_1"),ring.names.index("e5_1"),ring.names.index("e6_4")
    const=ring.ctx.constant
    base=[const(x) for x in [h,s,pow(h,-1,P),pow(s,-1,P),0,0,0]]
    base[a]=ring.v["e3_1"]
    pivot_c=den.compose(*base)
    pivot_b=G.derivative(b).compose(*base)
    assert pivot_c.is_constant() and pivot_c and pivot_b.is_constant() and pivot_b
    base[c]=top.compose(*base)*pow(int(pivot_c.coefficient(0)),-1,P)
    base[b]=-G.compose(*base)*pow(int(pivot_b.coefficient(0)),-1,P)

    def ev(f):
        return f.compose(*base)

    assert not any(ev(f) for f in [R,*fs,*(num[j] for j in cols)])
    C=[[*(mat[i][j] for j in cols),-mat[i][-1]] for i in active]
    L=[[ev(f) for f in row] for row in C]

    def det2(a,b,c,d):
        return a*d-b*c

    pivs=[(i,j,k,l,det2(L[i][k],L[i][l],L[j][k],L[j][l]))
          for i,j in combinations(range(len(L)),2) for k,l in combinations(range(3),2)]
    pivs=sorted((v for v in pivs if v[-1]),key=lambda v:v[-1].total_degree())
    preferred=pivs[0][-1]
    choice=min(pivs,key=lambda v:(v[-1].gcd(preferred).total_degree(),v[-1].total_degree())) if args.backup else pivs[0]
    i,j,k,l,D=choice
    m=next(v for v in range(3) if v not in (k,l))
    print("h,s",h,s,"2x2 rows",active[i],active[j],"columns",cols[k],cols[l],"den degree",D.total_degree(),
          flush=True)
    print("chosen pivot",D,"common degree with first",D.gcd(preferred).total_degree(),flush=True)

    def direction(tar):
        v=[ring.zero]*4
        v[tar]=D
        v[k]=det2(-L[i][tar],L[i][l],-L[j][tar],L[j][l])
        v[l]=det2(L[i][k],-L[i][tar],L[j][k],-L[j][tar])
        assert all(not sum(x*y for x,y in zip(row,v)) for row in L)
        return v

    v0,v1=direction(m),direction(3)
    x0=[ev(f) for f in graph]
    FF=[[source_to_mod(g_coefficient(f,0,ctx).derivative(idx),ctx,ring).compose(*x0)
         for idx in jc] for f in rows]

    def quad(v):
        t={j:w for j,w in zip(cols,v[:3])}
        for i,j in reversed(pivots):
            t[j]=ev(mat[i][-1])*v[-1]-sum(ev(mat[i][k])*w for k,w in t.items())
        x1=[ring.zero]*len(names)
        for j,w in t.items():
            x1[jc[j]]=w
        x1[gindex]=v[-1]
        vals=[]
        for i,f in enumerate(rows):
            if i==32:
                vals.append(ring.zero)
            else:
                g0,g1,g2=evaluate_series(f,ring,x0,x1,2)
                assert not g0 and not g1
                vals.append(g2)
        vals=row_operations(vals,FF,pivots,ring)
        return [vals[i] for i in active]

    p0,p1,p01=map(quad,[v0,v1,[a+b for a,b in zip(v0,v1)]])
    lam=[sum(ev(f.derivative(c))*w for f,w in zip(row,v0)) for row in C]
    qp=[[row[k],row[l],l0,u,t-u-v,v] for row,l0,u,v,t in zip(L,lam,p0,p1,p01)]
    def uni(f):
        assert not f or not any(d for j,d in enumerate(f.degrees()) if j!=a)
        return nmod_poly([int(f.to_dict().get(tuple(j if i==a else 0 for i in range(len(base))),0))
                          for j in range(f.degrees()[a]+1)],P) if f else nmod_poly([],P)
    qp=[list(map(uni,r)) for r in qp if any(r)]

    @lru_cache(maxsize=None)
    def minor(rows_,column=0):
        if not rows_:
            return nmod_poly([1],P)
        return sum(((-1)**j*qp[i][column]*minor(rows_[:j]+rows_[j+1:],column+1)
                    for j,i in enumerate(rows_) if qp[i][column]),nmod_poly([],P))

    g=nmod_poly([],P)
    count=0
    for inds in combinations(range(len(qp)),6):
        y=minor(inds)
        if y:
            count+=1
            g=g.gcd(y)
    assert count
    print("rank-six minors",count,"gcd degree",g.degree(),flush=True)
    d=uni(D)
    while (q:=g.gcd(d)).degree()>0:
        g/=q
    print("guarded rank-six failure degree",g.degree(),flush=True)


if __name__=="__main__":
    main()
