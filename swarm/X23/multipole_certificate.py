"""Exact modular minors for full vacuum stage-L systems at zonal multipoles.

Writes only X23. The factorial equation assembly and dense derivative
assembly are independent accepted repository implementations. Nonzero
modular minors plus X15's symmetric-tail upper bound prove exact Q rank.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
import sympy as sp
from flint import nmod_mat

sys.path.insert(0, 'swarm/X12')
from rational import assemble
sys.path.insert(0, 'swarm/M16')
from vj import Stage
from seeds import phi_series, x, y, z

OUT = Path('swarm/X23/runs')

def qmod(q, p):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, p) % p

def pivots(M):
    A, rank = M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(rank)]

def solid(l):
    # rho^l P_l(z/rho), expanded as a polynomial in Cartesian coordinates.
    t = sp.Symbol('t')
    poly = sp.Poly(sp.legendre(l,t), t)
    return sp.expand(sum(c*z**k*(x*x+y*y+z*z)**((l-k)//2)
                         for (k,), c in poly.terms()))

def seed(L,p,l,exterior):
    S = Stage(L,p)
    R = S.R
    R0,z0 = sp.Rational(3,5),sp.Rational(4,5)
    f = R.from_poly(solid(l),(R0,0,z0))
    if exterior:
        # rho0=1, so every coefficient is rational.
        delta = R.from_poly(x*x+y*y+z*z,(R0,0,z0))
        delta[0] = 0
        power = R.zero(); power[0] = 1
        radial = power.copy()
        for j in range(1,L+1):
            power = R.mul(power,delta)
            radial = R.red(radial + qmod(sp.binomial(-sp.Rational(2*l+1,2),j),p)*power)
        f = R.mul(f,radial)
    chi = R.red(phi_series(R,R0)+f)
    u = [R.from_poly(-y),R.from_poly(x,(R0,0,0)),R.zero()]
    X = S.pack(chi,u)
    # Independently check harmonic reconstruction rather than trusting pack.
    unpacked = S.fields(X)[0]
    assert np.array_equal(unpacked[1:],chi[1:])
    return S,X

def guards(l,exterior):
    R,Z = sp.symbols('R Z',positive=True)
    H = solid(l).subs({x:R,y:0,z:Z})
    if exterior:
        H = H/(R*R+Z*Z)**sp.Rational(2*l+1,2)
    A,C=sp.diff(H,R),sp.diff(H,Z)
    F=A*A+C*C+1/R**2
    G=A*sp.diff(F,R)+C*sp.diff(F,Z)
    W=-(sp.diff(F,R)*sp.diff(G,Z)-sp.diff(F,Z)*sp.diff(G,R))/R
    at={R:sp.Rational(3,5),Z:sp.Rational(4,5)}
    vals={name:sp.simplify(val.subs(at)) for name,val in [('G',G),('W',W)]}
    assert all(val!=0 and val.is_Rational for val in vals.values()), vals
    return {key:str(val) for key,val in vals.items()}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--level',type=int,default=9)
    ap.add_argument('--interior',default='2,3,4,5')
    ap.add_argument('--exterior',default='0,1,2,3')
    ap.add_argument('--primes',default='40009,40031')
    args=ap.parse_args(); OUT.mkdir(exist_ok=True)
    L=args.level; S,terms,linear=assemble(L)
    records=[]
    specs=[(int(v),False) for v in args.interior.split(',') if v]
    specs += [(int(v),True) for v in args.exterior.split(',') if v]
    for l,ext in specs:
        exact_guards=guards(l,ext)
        for p in map(int,args.primes.split(',')):
            start=time.time(); Sp,X=seed(L,p,l,ext)
            A=np.zeros((S.neq,S.nunk),dtype=np.int64)
            residual=np.zeros(S.neq,dtype=np.int64); residual[0]=-1
            for (row,c,u),val in terms.items():
                q=qmod(val,p)
                A[row,c]=(int(A[row,c])+q*int(X[u]))%p
                A[row,u]=(int(A[row,u])+q*int(X[c]))%p
                residual[row]=(int(residual[row])+q*int(X[c])*int(X[u]))%p
            for row,c,val in linear:
                q=qmod(val,p)
                A[row,c]=(int(A[row,c])+q)%p
                residual[row]=(int(residual[row])+q*int(X[c]))%p
            assert not np.any(residual%p)
            assert np.array_equal(A,Sp.jacobian(X))
            M=nmod_mat(A.tolist(),p); cols=pivots(M)
            MC=nmod_mat(A[:,cols].tolist(),p); rows=pivots(MC.transpose())
            det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det())
            expected=S.nunk-(3*L+14)
            assert len(cols)==len(rows)==expected and det,(l,ext,p,len(cols),expected)
            rec=dict(level=L,degree=l,exterior=ext,prime=p,rank=len(cols),
                     nullity=S.nunk-len(cols),determinant_residue=det,
                     guards=exact_guards,rows=rows,columns=cols,
                     matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                     independent_assembly_agrees=True,seed_residual_zero=True,
                     seconds=round(time.time()-start,3))
            records.append(rec)
            (OUT/'multipole_certificates.json').write_text(json.dumps(records,indent=2)+'\n')
            print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns')}),flush=True)

if __name__=='__main__':main()
