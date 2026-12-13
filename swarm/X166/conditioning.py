"""Verify the mixed-parity arithmetic in stability and estimate conditioning.
No source paths. The response is its cosine limit on an interior pitch band.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import sys
import traceback

import trace as tr
import numpy as np
from scipy.special import roots_legendre
import sympy as sp


def powers(m):
    return list(range(abs(m),5,2))


def check():
    x,y,z=sp.symbols("x y z")
    # Distinct positive radii, including the full power set of each singleton.
    for m in range(5):
        deg=powers(m)
        X=(x,y,z)[:len(deg)]
        det=sp.factor(sp.Matrix([[q**p for p in deg] for q in X]).det())
        print("singleton",m,deg,"det",det)
        assert sp.simplify(det-sp.prod(q**m for q in X)*sp.prod(
            b**2-a**2 for a,b in combinations(X,2)))==0
    for m,n in combinations(range(-4,5),2):
        # At a collision w/P=-2 (k/P)/(m+n). Drop the universally excluded pairs.
        h=m+n
        if not h or any((2*l)%abs(h)==0 for l in range(1,4)):
            continue
        deg=sorted(powers(m)+powers(n))
        assert len(set(deg))==len(deg)<=3
        X=(x,y,z)[:len(deg)]
        det=sp.factor(sp.Matrix([[q**p for p in deg] for q in X]).det())
        quotient=sp.cancel(det/sp.prod(b-a for a,b in combinations(X,2)))
        assert all(v>0 for v in sp.Poly(quotient,X).coeffs())
        print("potential collision",m,n,"powers",deg,"det",det)
    print("PASS exact mixed-parity check")


def response(nq,nb):
    # Analytically remove the square roots via t=2 asin(sqrt(q) sin(z)).
    q,g=roots_legendre(nq)
    q=.5+.35*q
    g*=.35
    z=np.pi*((np.arange(nb)+.5)/nb-.5)
    h=np.sqrt(q[:,None])*np.sin(z)
    t=2*np.arcsin(h)
    weights=(np.pi*np.sqrt(2)/nb)/np.sqrt(1-h*h)
    period=weights.sum(axis=1)
    weights*=np.sqrt(g/(period*(g@period)))[:,None]
    m=np.arange(-4,5)
    U=weights[:,:,None]*np.exp(1j*t[:,:,None]*m)
    def at(k,w):
        return np.sqrt(abs(k/w))*np.einsum("ij,ijm->im",np.exp(1j*t*k/w),U).real
    return at


def stacked(W):
    # 15 free Taylor coefficients up to degree 4, domain norm in the
    # three-radius values. QR removes the interpolation conditioning.
    x=np.sqrt(np.array([.25,.6,.9]))
    V=np.stack([np.kron(x**j,np.eye(9)[m+4]) for m in range(-4,5) for j in powers(m)],axis=1)
    assert V.shape==(27,15)
    Q=np.linalg.qr(V,mode="reduced")[0]
    return (W@Q.reshape(3,9,-1)).reshape(-1,15)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fine",action="store_true")
    args=p.parse_args()
    check()
    grid=(384,960) if args.fine else (256,640)
    print("quadrature",grid)
    at=response(*grid)
    tags=["all_m","even","odd","stacked"]
    sv=lambda M:np.linalg.svd(M,compute_uv=False)[[0,-1]]
    for w,P in [(.42,2),(-2.76,4),(.4,1),(.4,2),(2/3,1)]:
        vals=[]
        for i in range(1,33):
            W=at(P*i,w)
            vals.append([sv(A) for A in [W,W[:,::2],W[:,1::2],stacked(W)]])
        vals=np.array(vals)
        print("w",w,"P",P,"k=P to 32P")
        for i,tag in enumerate(tags):
            a,b=vals[:,i].T
            j=b.argmin()
            print(tag,"max",max(a),"min",min(b),"at k",P*(j+1),
                  "ratio",max(a)/min(b),"k=P min",b[0],"k=32P min",b[-1])
        if P==1 and w==.4:
            assert min(vals[:,0,1])<1.e-13 and min(vals[:,3,1])>1.e-12
        if P==1 and w==2/3:
            assert min(vals[:,3,1])<1.e-13
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
