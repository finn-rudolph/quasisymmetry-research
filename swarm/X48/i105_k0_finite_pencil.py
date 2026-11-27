# Last updated 2026-11-27 12:34 by X48
"""Quadratic pencils on the exceptional free lines over D=0."""
from functools import lru_cache
from itertools import combinations
import pickle

from flint import nmod_poly
from i105_exact import FREE,P,Laurent,SCRATCH
from i105_geometry import read_polys
from i105_k1_pencil import SeriesRing
from i105_order2 import load_normal,normalized_direction,rank_minors
from i105_rank_divisor import curve_charts


def base_derivative(f,j,ring):
    d=f.derivative(j)
    if j in (0,1):
        d-=ring.ctx.gens()[j+2]**2*f.derivative(j+2)
    return ring.norm(d)


def gcd_polynomials(polynomials,ring):
    g=ring.zero
    for polynomial in polynomials:
        g=g.gcd(polynomial)
        if g.degree()==0:
            break
    return g


def rank_six_gcd(rows,ring):
    @lru_cache(maxsize=None)
    def det(indices):
        if not indices:
            return ring.one
        col=6-len(indices)
        return sum(((-1)**j*rows[i][col]*det(indices[:j]+indices[j+1:])
                    for j,i in enumerate(indices) if rows[i][col]),ring.zero)

    g=gcd_polynomials((det(ids) for ids in combinations(range(len(rows)),6)),ring)
    det.cache_clear()
    return g


def main():
    root=Laurent(FREE,P)
    R,n=normalized_direction()
    R=root.reduce(R)
    n=list(map(root.reduce,n))
    _,_,_,M,_,active,cols,*_=load_normal(root)
    q=read_polys("i105_order2_wide.pkl",root)
    absolute=[*(n[l] for l in cols),R]
    d={}
    for ids,f in rank_minors(M,active,cols,root).items():
        d[ids],remainder=root.divide(f,R)
        assert not remainder
    with (SCRATCH/"i105_k0_curve_finite.pkl").open("rb") as f:
        finite=pickle.load(f)
    factors=[f for f,_,_ in curve_charts(root,R)]
    base=[0,1,4,5,6]
    first={j:[base_derivative(f,j,root) for f in absolute] for j in base}
    derivative_q={}
    for j,k in combinations(base,2):
        for i in active:
            for x,y in [(j,j),(j,k),(k,k)]:
                key=x,y,i
                if key not in derivative_q:
                    derivative_q[key]=base_derivative(base_derivative(q[i],x,root),y,root)
    proved={24:set(),25:set()}
    for (branch,label),orbits in finite.items():
        for coefficients,coords in orbits:
            f=nmod_poly(list(coefficients),P)
            ring=SeriesRing(list(map(int,coefficients)))
            H=nmod_poly(list(coords["ph"]),P)
            C=nmod_poly(list(coords["e6_4"]),P)

            def inv(v):
                assert v%f
                return v.pow_mod(P*P-2,f)

            hs=H*H%f
            S=-32*H*hs*(hs+1)*inv(3*(16*hs+1))%f
            A0,A1=nmod_poly([],P),nmod_poly([],P)
            for monomial,value in factors[branch].to_dict().items():
                assert not monomial[4] or monomial[4]==1
                t=int(value)*H.pow_mod(monomial[0],f)
                if monomial[4]:
                    A1+=t
                else:
                    A0+=t
            A=-A0*inv(A1)%f
            points=[H,S,inv(H),inv(S),A,None,C]
            key=tuple(coefficients),tuple(tuple(map(int,v.coeffs())) for v in [H,S,A,C])
            elements=[ring.element(int(p[0]),int(p[1])) if p is not None else ring.variable for p in points]

            @lru_cache(maxsize=None)
            def power(j,e):
                return elements[j]**e

            evaluated={}

            def at(poly):
                key=id(poly)
                if key in evaluated:
                    return evaluated[key][1]
                out=ring.zero
                for exponents,coefficient in poly.to_dict().items():
                    val=ring.constant(int(coefficient))
                    for j,e in enumerate(exponents):
                        if e:
                            val*=power(j,e)
                    out+=val
                evaluated[key]=poly,out
                return out

            assert not any(map(at,absolute))
            J=[[*(at(M[i][l]) for l in cols),-at(M[i][-1])] for i in active]

            def minor2(rows,columns):
                i,j=rows
                k,l=columns
                return J[i][k]*J[j][l]-J[i][l]*J[j][k]

            pivots=[(ix,cols,piv) for ix in combinations(range(len(active)),2)
                    for cols in combinations(range(3),2) if (piv:=minor2(ix,cols))]
            if not pivots:
                assert not (336*hs*hs+73*hs+7)%f
                print(branch,label,list(coefficients),"K1 line",flush=True)
                proved[24].add(key)
                continue
            pivots.sort(key=lambda z:z[2].degree())
            directions={j:list(map(at,row)) for j,row in first.items()}
            assert all(not sum(a*b for a,b in zip(row,v)) for row in J for v in directions.values())
            kernels=[]
            for j,k in combinations(base,2):
                v,w=directions[j],directions[k]
                g=gcd_polynomials((v[m]*w[l]-v[l]*w[m] for m,l in combinations(range(4),2)),ring)
                if g:
                    kernels.append((j,k,g))
            kernels.sort(key=lambda z:z[2].degree())
            print(branch,label,list(coefficients),"H",H,"C",C,"kernel guards",
                  [(root.names[j],root.names[k],g.degree()) for j,k,g in kernels],flush=True)
            uncovered=None
            for (i,l),(r0,r1),pivot in pivots:
                lam=[]
                for m in range(len(active)):
                    ids=(active[i],active[l],active[m])
                    sign=(-1)**sum(u>v for u,v in combinations(ids,2))
                    val=d.get(tuple(sorted(ids)))
                    lam.append(sign*at(val) if val else ring.zero)
                for j,k,kg in kernels:
                    guard=pivot*kg
                    if uncovered is not None and uncovered.gcd(guard).degree()==uncovered.degree():
                        continue
                    qq=[[at(derivative_q[x,y,i]) for x,y in [(j,j),(j,k),(k,k)]] for i in active]
                    rows=[[row[r0],row[r1],linear,*quadratics]
                          for row,linear,quadratics in zip(J,lam,qq)]
                    g=rank_six_gcd(rows,ring)
                    if not g:
                        continue
                    while (shared:=g.gcd(guard)).degree()>0:
                        g/=shared
                    failure=g*guard
                    uncovered=failure if uncovered is None else uncovered.gcd(failure)
                    print("pivot rows",active[i],active[l],"guard degree",guard.degree(),
                          "uncovered degree",uncovered.degree(),flush=True)
                    if uncovered.degree()==0:
                        break
                if uncovered is not None and uncovered.degree()==0:
                    break
            print("line result",uncovered.degree() if uncovered is not None else "no rank-six pivot",flush=True)
            assert uncovered is not None and uncovered.degree()==0
            proved[25].add(key)
            power.cache_clear()
    print("distinct quadratic orbits by relative rank",{k:len(v) for k,v in proved.items()},flush=True)
    assert len(proved[24])==len(proved[25])==2


if __name__=="__main__":
    main()
