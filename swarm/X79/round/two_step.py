"""Exact symbolic two-step transfer at a general elliptic magnetic axis, R0=I0=1.

Independent homogeneous solve in Cartesian coordinates, on jets with fixed profiles;
the two free profile columns at each of the last three levels vanish there.
"""
import argparse
from itertools import combinations
from math import comb
from flint import fmpq_mpoly_ctx

ctx = fmpq_mpoly_ctx.get("x y z a b d P c e Ppp Ipp".split())
x, y, z, a, b, d, P, c, e, Ppp, Ipp = ctx.gens()
zero = ctx.constant(0)
one = ctx.constant(1)
ezero = (zero, zero, zero)
ey = (zero,one,zero)
K1 = (-y,x,zero)
I1 = -a-d-P

def trunc(U, degree):
    return ctx.from_dict({m:v for m,v in U.to_dict().items() if sum(m[:3])==degree})

def restrict(U):
    return U.subs({1:0})

def add(*us):
    return tuple(map(sum,zip(*us)))

def scale(s,u):
    return tuple(s*w for w in u)

def dot(u,v):
    return sum(s*t for s,t in zip(u,v))

def cross(u,v):
    return tuple(u[(j+1)%3]*v[(j+2)%3]-u[(j+2)%3]*v[(j+1)%3] for j in range(3))

def d_(f,j):
    return f.derivative(j)

def grad(f):
    return tuple(d_(f,j) for j in range(3))

def div(u):
    return sum(d_(f,j) for j,f in enumerate(u))

def curl(u):
    return tuple(d_(u[(j+2)%3],(j+1)%3)-d_(u[(j+1)%3],(j+2)%3) for j in range(3))

def lap(f):
    return div(grad(f))

def ilap(f):
    """Planar Laplacian inverse with zero Cauchy data at z=0."""
    u=zero
    while f:
        w=f.integral(2).integral(2)
        u+=w
        f=-w.derivative(0).derivative(0)
    return u

def H(n, odd):
    return sum((-1)**((k-odd)//2)*comb(n,k)*x**(n-k)*z**k for k in range(odd,n+1,2))

psi2=(a*x*x+2*b*x*z+d*z*z)/2
psi3=((a*x+b*z)*y*y/2+c*x**3/6+e*x*x*z/2+(a-2*P-c)*x*z*z/2+(b-e)*z**3/6)
K=add(ey,K1)
# B = (K cross grad(psi) + I K)/|K|^2.
BN=add(cross(K,grad(psi2+psi3)),scale(1+I1*psi2,K))
Bt=scale(1-2*x+3*x*x-y*y,BN)
B1=tuple(trunc(v,1) for v in Bt)
B2=tuple(trunc(v,2) for v in Bt)
F1=2*B1[1]
F2=2*B2[1]+dot(B1,B1)

def variation(q, u):
    """v = delta of normalized witness, leading two orders, with b=u only."""
    v0=add(cross(grad(q),ey), u,scale(-2*u[1],ey))
    v1=add(cross(grad(q),B1),cross(grad(psi2),u),scale(I1*q-2*dot(B1,u),ey),
           scale(-2*u[1],K1),scale(-F1,v0))
    return v0,v1

def first(q,u):
    v0,_=variation(q,u)
    force=add(scale(P,v0),scale(I1,u))
    qs=dot(v0,grad(F1))+2*dot(K1,grad(u[1]))+2*d_(dot(B1,u),1)
    tang=dot(B1,grad(q))+dot(grad(psi2),u)
    return force,qs,tang

def second(q,u):
    v0,v1=variation(q,u)
    force=add(scale(P,v1),scale(Ppp*q,ey),scale(Ipp*q,ey))
    qs=(dot(v0,grad(F2))+dot(v1,grad(F1))+2*dot(K1,grad(dot(B1,u)))+2*d_(dot(B2,u),1))
    return force,qs

def obstruction(force,qs):
    return lap(qs)+2*d_(curl(force)[1],1)

def symbol_particular(force, qs, tang):
    """Solve curl U = -force, div U = 0, 2 d_y U_y=-qs, d_y Q=-tang."""
    assert not div(force) and not obstruction(force,qs)
    h=ilap(restrict(d_(qs,1)/2-d_(force[2],0)+d_(force[0],2)))
    uy=h-qs.integral(1)/2
    chi=ilap(restrict(qs)/2)
    eta=ilap(-restrict(force[1]))
    ux=d_(chi,0)+d_(eta,2)+(d_(uy,0)+force[2]).integral(1)
    uz=d_(chi,2)-d_(eta,0)+(d_(uy,2)-force[0]).integral(1)
    U=(ux,uy,uz)
    assert add(curl(U),force)==ezero and not div(U) and not 2*d_(uy,1)+qs
    return -tang.integral(1),U

def generators(n):
    for t,degree in [(one,n),(y,n-1)]:
        for odd in (0,1):
            u=grad(t*H(degree,odd))
            qs0=obstruction(*first(zero,u)[:2])
            assert not d_(qs0,1)
            # On scalar q independent of y, obstruction=2 partial_z Delta q.
            q=ilap(-qs0.integral(2)/2)
            yield q,u
    for q in (H(n,0),H(n,1),x**n):
        yield q,ezero

def matrix(n):
    columns=[]
    for q,u in generators(n):
        f,s,t=first(q,u)
        q1,u1=symbol_particular(f,s,t)
        f1,s1,_=first(q1,u1)
        f2,s2=second(q,u)
        fail=d_(obstruction(add(f1,f2),s1+s2),1)
        components={}
        for mon,v in fail.to_dict().items():
            tail=(0,0,0,*mon[3:])
            exponent=mon[:3]
            components.setdefault(exponent,{})[tail]=v
        columns.append({k:ctx.from_dict(v) for k,v in components.items()})
    rows=sorted(set().union(*[set(col) for col in columns]),reverse=True)
    return rows, [[col.get(r,zero) for col in columns] for r in rows]

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('-n',type=int,default=7)
    par=ap.parse_args()
    rows, mat=matrix(par.n)
    for r,vs in zip(rows,mat):
        print(r," ".join(str(v.factor()) if v else "0" for v in vs))
