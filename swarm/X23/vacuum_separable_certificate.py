"""Exact parameter-polynomial minors for invariant separable vacuum strains."""
import json,time
from pathlib import Path
import sympy as s
from flint import fmpq_mat, fmpz_mat, fmpq_poly
from vacuum_separable_matrix import build


def pivots(M):
    rr,r=M.rref()
    return [next(j for j in range(M.ncols()) if rr[i,j]) for i in range(r)]


def minor_polynomial(n,R0,z0):
    A,mons,d=build(n,R0,z0)
    A0=A.subs(d,0); A1=A.diff(d)
    M=fmpq_mat([[str(a) for a in row] for row in A0.tolist()])
    cols=pivots(M)
    rows=pivots(fmpq_mat([[M[i,j] for i in range(M.nrows())] for j in cols]))
    assert len(rows)==len(cols)
    base=[[int(A0[i,j]) for j in cols] for i in rows]
    delta=[[int(A1[i,j]) for j in cols] for i in rows]
    # Every minor entry is affine in d, so the degree bound is its size.
    N=len(rows)
    vals=[int(fmpz_mat([[base[i][j]+k*delta[i][j] for j in range(N)] for i in range(N)]).det()) for k in range(N+1)]
    differences=list(vals); coeffs=[]
    while differences:
        coeffs.append(differences[0]);differences=[b-a for a,b in zip(differences,differences[1:])]
    poly=fmpq_poly([0]); binom=fmpq_poly([1])
    for k,c in enumerate(coeffs):
        poly+=c*binom
        binom*=fmpq_poly([-k,1]);binom/=k+1
    expr=s.Poly(sum(s.Rational(str(c))*d**i for i,c in enumerate(poly)),d)
    assert all(expr.eval(k)==v for k,v in enumerate(vals))
    # One extra exact point independently checks interpolation assembly.
    k=N+1
    extra=int(fmpz_mat([[base[i][j]+k*delta[i][j] for j in range(N)] for i in range(N)]).det())
    assert expr.eval(k)==extra
    primitive=expr.primitive()[1]
    return primitive,dict(n=n,R0=R0,z0=z0,rank=N,rows=rows,cols=cols,
        primitive_coefficients=[str(c) for c in primitive.all_coeffs()],
        factored=str(s.factor(primitive.as_expr())))


if __name__=='__main__':
    start=time.time();records=[];polys=[]
    for R0,z0 in [(1,1),(1,2),(2,1)]:
        poly,record=minor_polynomial(6,R0,z0);records.append(record);polys.append(poly)
        print(R0,z0,'degree',poly.degree(),'factor',record['factored'],flush=True)
        gcd=s.polys.polytools.terms_gcd(polys[0].as_expr())
        for p in polys[1:]:gcd=s.gcd(gcd,p.as_expr())
        print('gcd',s.factor(gcd),flush=True)
        if s.Poly(gcd,poly.gens[0]).degree()==0:break
    data=dict(arithmetic='exact Q',records=records,gcd=str(s.factor(gcd)),seconds=time.time()-start)
    Path('swarm/X23/runs').mkdir(exist_ok=True)
    Path('swarm/X23/runs/vacuum_separable_certificate.json').write_text(json.dumps(data,indent=2)+'\n')
    print('DONE',round(time.time()-start,3),flush=True)
