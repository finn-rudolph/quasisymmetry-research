# Last updated 2026-11-27 09:58 by X48
"""Probe the rank-25 K0 quadratic pencil after killing the exact linear row."""
import argparse
from flint import nmod_mat, nmod_poly

from i105_exact import P, FREE, Laurent, data, g_coefficient
from i105_order2 import load_normal, source_to_mod, evaluate_series, row_operations
from i105_k0_chart import chart


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--point",nargs=5,type=int,action="append")
    args=parser.parse_args()
    ring,r,n,normal,cols,num,den,fs,gcd=chart(P)
    names,graph,_,mat,pivots,active,*_=load_normal(ring)
    ctx,_,rows,*_=data()
    assert tuple(names)==tuple(ctx.names())
    rg=ring.ctx
    c=ring.names.index("e6_4")
    b=ring.names.index("e5_1")
    nrows=[[*(mat[i][j] for j in cols),-mat[i][-1]] for i in active]
    jg=names.index("pg")
    normal_cols=[names.index(j) for j in normal]
    all_j=[[source_to_mod(g_coefficient(f,0,ctx).derivative(j),ctx,ring)
            for j in normal_cols] for f in rows]

    points=args.point or [(3,7,0,0,0),(3,7,1,0,0),(11,2,3,0,0),
                          (8,9,5,0,0),(20612,7,9,0,0)]
    for h,s,a,b0,c0 in points:
        ins=[h,s,pow(h,-1,P),pow(s,-1,P),a,b0,c0]
        def ev(f):
            ans=f.compose(*(rg.constant(x) for x in ins))
            return int(ans.coefficient(0)) if ans else 0
        if not args.point:
            d=ev(den)
            if not d or not ev(gcd.derivative(b)):
                print("pivot zero",h,s,a,flush=True)
                continue
            ins[c]=ev(num)*pow(d,-1,P)%P
            ins[b]=-ev(gcd)*pow(ev(gcd.derivative(b)),-1,P)%P
        assert not any(ev(f) for f in [r,*(n[j] for j in cols)])
        M=[[ev(f) for f in row] for row in nrows]
        J=nmod_mat([row[:3] for row in M],P)
        C=nmod_mat(M,P)
        if J.rank()!=2 or C.rank()!=2:
            print("ranks",ins,J.rank(),C.rank(),flush=True)
            continue
        kernel,nullity=J.nullspace()
        assert nullity==1
        v0=[int(kernel[i,0]) for i in range(3)]+[0]
        piv=next(j for j in range(3) if v0[j])
        N,rank=nmod_mat([[*(a for k,a in enumerate(row[:3]) if k!=piv),-row[3]]
                         for row in M],P).rref()
        assert rank==2
        v1=[0,0,0,1]
        for i,j in enumerate(k for k in range(3) if k!=piv):
            v1[j]=int(N[i,2])
        for vv in [v0,v1]:
            assert all(sum(a*b for a,b in zip(row,vv))%P==0 for row in M)

        x0=[rg.constant(ev(f)) for f in graph]
        FF=[[f.compose(*x0) for f in row] for row in all_j]
        def quadratic(vv):
            val={j:a for j,a in zip(cols,vv[:3])}
            for i,j in reversed(pivots):
                val[j]=(ev(mat[i][-1])*vv[-1]-sum(ev(mat[i][k])*a for k,a in val.items()))%P
            x1=[ring.zero]*len(names)
            for j,a in val.items():
                x1[normal_cols[j]]=rg.constant(a)
            x1[jg]=rg.constant(vv[-1])
            abc=[(ring.zero,ring.zero,ring.zero) if i==32 else evaluate_series(f,ring,x0,x1,2)
                 for i,f in enumerate(rows)]
            assert not any(a or b for a,b,c in abc)
            q=row_operations([c for a,b,c in abc],FF,pivots,ring)
            return [int(q[i].coefficient(0)) if q[i] else 0 for i in active]
        deriv=next((j for j in [c,ring.names.index("e3_1"),b] if ev(r.derivative(j))),None)
        if deriv is None:
            print("use a divided minor in place of the derivative",h,s,ins[4:],flush=True)
            continue
        lam=[sum(ev(f.derivative(deriv))*a for f,a in zip(row,v0[:3]))%P for row in nrows]
        q0,q1,q01=map(quadratic,[v0,v1,[(a+b)%P for a,b in zip(v0,v1)]])
        full=[row+[l,f,(t-f-g)%P,g] for row,l,f,g,t in zip(M,lam,q0,q1,q01)]
        Z,nr=nmod_mat(full,P).rref()
        forms=[[int(Z[i,k]) for k in (5,6,7)] for i in range(3,nr)]
        gg=nmod_poly([],P)
        for form in forms:
            gg=gg.gcd(nmod_poly(form,P))
        print("h,s,free",h,s,ins[4:],"ranks C,C+lambda,with pencil",
              C.rank(),nmod_mat([row[:5] for row in full],P).rank(),nr,
              "gcd degree",gg.degree(),"infinity root",all(not f[-1] for f in forms),flush=True)


if __name__=="__main__":
    main()
