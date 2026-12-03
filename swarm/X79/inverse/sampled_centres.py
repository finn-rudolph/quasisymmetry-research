"""Rational Hermite construction, exact guarded witness and two sample ranks."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys
import numpy as np
from flint import nmod_mat
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axis'))
from design import Poly,mon
from meridional import Bivariate,evolution

def mul(f,h):
    a=[Q(0)]*(len(f)+len(h)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(h):a[i+j]+=x*y
    return a

def shift(f,z,n):
    a=[Q(0)]*n
    for i,x in enumerate(f):
        for j in range(min(i+1,n)):a[j]+=x*comb(i,j)*z**(i-j)
    return a

def inv(f,n):
    a=[1/f[0]]
    for i in range(1,n):a.append(-sum(f[j]*a[i-j] for j in range(1,min(i+1,len(f))))/f[0])
    return a

def hermite(nodes):
    f=[Q(0)];w=[Q(1)]
    for z,target in nodes:
        n=len(target);val=shift(f,z,n)
        correction=mul([a-b for a,b in zip(target,val)],inv(shift(w,z,n),n))[:n]
        plus=mul(w,shift(correction,-z,n));f+=[Q(0)]*(len(plus)-len(f))
        for i,c in enumerate(plus):f[i]+=c
        for _ in range(n):w=mul(w,[-z,1])
    for z,target in nodes:assert shift(f,z,len(target))==target
    return f

def template(u,n):
    z=Q(3,2)-(u+8/u)/4;T=(u-8/u)/2;Z=z-Q(3,2);assert T*T==4*Z*Z-8
    t=[T];S=[T*T,8*Z,Q(4)]+[Q(0)]*n
    for i in range(1,n):t.append((S[i]-sum(t[j]*t[i-j] for j in range(1,i)))/(2*T))
    w=inv(t,n);q=[(a-b)/2 for a,b in zip(t,w)];normal=[2*a for a in w[:-1]]
    R=Q(2);FR=-4/R**3+12*R/T**4;Fz=-24*Z/T**4;G=8*Z/(R**4*T)
    GR=8*Z*(-4/(R**5*T)+2/(R**3*T**3));Gz=8/(R**4*T)-32*Z**2/(R**4*T**3)
    assert G and FR*Gz-Fz*GR
    return z,T,q,normal

def witnessed_flux(n):
    Poly.degree=n;Poly.scalar=staticmethod(Q)
    x,y=mon(1,1),mon(1,0,1);R=mon(2)+x;Ri=Poly({(i,0):Q((-1)**i,2**(i+1)) for i in range(n+1)})
    psi=x+y
    for i in range(n-1):
        poww=mon(1);slope=Poly()
        for k in range(n):
            slope+=poww*(6*comb(k+2,2));poww=2*psi*poww
        rhs=Ri*psi.dx()-psi.dy().dy()+R*R*slope
        psi+=Poly({(i+2,j):q/((i+1)*(i+2)) for (a,j),q in rhs.items() if a==i and i+j+2<=n})
    F=(1+psi.dx()*psi.dx()+psi.dy()*psi.dy())*Ri*Ri
    G=(psi.dy()*F.dx()-psi.dx()*F.dy())*Ri
    wedge=F.dx()*G.dy()-F.dy()*G.dx()
    assert G[0,0] and wedge[0,0]
    print('fixed regular witness G, dF wedge dG(R,z)',G[0,0],wedge[0,0],flush=True)
    return psi.dy(),-psi.dx()

def rank(L,p,vals=None,where=None):
    T=Bivariate(L-1,p)
    def cv(x):return x.numerator*pow(x.denominator,-1,p)%p
    R=(2*T.one+T.x)%p
    if vals:
        s,t=[T.coefficients({m:cv(q) for m,q in v.items() if sum(m)<L}) for v in vals]
    else:
        z,t0=where;Z=(cv(z-Q(3,2))*T.one+T.y)%p
        delta=((4*T.mul(Z,Z)-2*T.mul(R,R))*cv(1/t0**2)-T.one)%p
        power=T.one.copy();rec=power.copy();c=Q(1)
        for i in range(1,L):
            power=T.mul(power,delta);c*=Q(1-2*i,2*i);rec=(rec+cv(c)*power)%p
        rec=rec*cv(1/t0)%p;s=-2*T.mul(Z,rec)%p;t=-T.mul(R,rec)%p
    C,H=evolution(T,s,t,R);rows=[]
    for j in range(L-1):
        C=C[:comb(L-j,2)];rows.extend(C.tolist());C=(C@H)%p
    return len(rows[0])-nmod_mat(rows,p).rank()+4*L-1

def main():
    n=20; a,b,d=12,0,12;zw=Q(1,200);wlen=15
    # At witness psi(2,z)=z-zw, psi_R=1 in its needed orders.
    v=[Q(1),Q(-2)]+[Q(0)]*(wlen-2);qw=[(x-y)/2 for x,y in zip(v,inv(v,wlen))]
    qs=[(Q(0),[Q(0),Q(0),Q(-d)]),(zw,qw)];ns=[(Q(0),[Q(0),Q(b)]),(zw,[Q(1)]+[Q(0)]*(wlen-2))];targets=[]
    for u in [Q(15,4),Q(19,5)]:
        z,t,qq,nn=template(u,n);qs.append((z,qq));ns.append((z,nn));targets.append((z,t))
    qpoly,npoly=hermite(qs),hermite(ns)
    print('rational Hermite degrees',len(qpoly)-1,len(npoly)-1,'axis Hessian',a,b,d,'witness',zw,flush=True)
    vals=witnessed_flux(11)
    for p in (40009,40031):
        k=rank(9,p,vals=vals);print('witness',p,9,k,flush=True);assert k==58
        for z,t in targets:
            for L in (9,12,15):
                k=rank(L,p,where=(z,t));print('guarded model-matched sample',str(z),p,L,k,flush=True);assert k>5*L+13
    print('PASS',flush=True)
if __name__=='__main__':main()
