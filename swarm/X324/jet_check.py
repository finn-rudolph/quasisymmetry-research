"""Rational-point check of the actual recursion by arclength Taylor series.

No reduction by k*ki=1, b^2=2AK-K^2-1, no Laurent differentiation or
linearization in the direct evaluation. Use rational data on a single conic
with rational k at two turns and at two regular points. At each point recover
the K,b slots by solving a rational system for the Taylor coefficients.
Compare with the lower-force adjoint and the three statement polynomials.
swarm/sw run X324 -u swarm/X324/jet_check.py
"""
from hashlib import sha256
from random import Random
import sys
import traceback
from flint import fmpq as Q, fmpq_series as S, fmpq_mat as Matrix, ctx

import adjoint as ad
from brief import lean_rows as r
from chain_check import lower
from direct_check import value
from emit_values import raw_lean

# 2*19 coefficients to solve, another 6 coefficients to verify the fit.
# At most 4 arclength derivatives per advance and 1 for the last curl.
SIZE, CHECK, CAP = 38, 44, 64
A = Q(17,8)
DISK = 6


def series(x):
    return x if isinstance(x,S) else S([x])


def zero(z):
    assert z.prec>=CHECK, ('insufficient precision',z.prec)
    return all(z[j]==0 for j in range(CHECK))


class P(dict):
    """Truncated disk polynomials over rational Taylor series."""
    def __init__(self,items=()):
        super().__init__()
        for (i,j),c in items:
            if i+j<=DISK:
                self[i,j] = self.get((i,j), S([]))+series(c)
        for t in list(self):
            if not self[t].length():
                del self[t]

    def c(self,i,j):
        return self.get((i,j), S([]))

    def __add__(self,B):
        return P((*self.items(),*B.items()))

    def __neg__(self):
        return P((t,-x) for t,x in self.items())

    def __sub__(self,B):
        return self+(-B)

    def __mul__(self,B):
        if not isinstance(B,P):
            return P((t,x*B) for t,x in self.items())
        return P(((i+k,j+l),x*y) for (i,j),x in self.items()
                 for (k,l),y in B.items() if i+j+k+l<=DISK)

    def __pow__(self,n):
        out = const(1)
        for _ in range(n):
            out = out*self
        return out

    def du(self):
        return P(((i-1,j),x*i) for (i,j),x in self.items() if i)

    def dv(self):
        return P(((i,j-1),x*j) for (i,j),x in self.items() if j)

    def integralV(self):
        return P(((i,j+1),x/(j+1)) for (i,j),x in self.items())

    def R(self):
        return u*self.dv()-v*self.du()

    def D(self):
        return P((t,f.derivative()) for t,f in self.items())

    def part(self,m):
        return P((t,f) for t,f in self.items() if sum(t)==m)

    def through(self,m):
        return P((t,f) for t,f in self.items() if sum(t)<=m)


def const(c):
    return P([((0,0),c)])


def harmonic(m):
    h,t = const(1),P()
    for _ in range(m):
        h,t = u*h-v*t,v*h+u*t
    return h,t


def sources(pt,a,K,b):
    n = pt['om']*a
    strength = one+u+P(((m-j,j),pt[f'{code}{m-j}{j}'])
                       for m,code in enumerate('bceg',2) for j in range(m+1))
    inv = sum(((strength-one)**i*((-1)**i*(i+1)) for i in range(6)),P()).through(5)
    angular = const(pt['I2'])+q*pt['I4']+q**2*pt['I6']
    speed = const(n)+q*pt['j2']+q**2*pt['j4']
    slope = const(pt['pp'])+q*pt['pp2']+q**2*pt['pp4']
    def mean2(g):
        return (g.c(2,0)+g.c(0,2))/2
    def mean4(g):
        return (g.c(4,0)*3+g.c(2,2)+g.c(0,4)*3)/8
    h2 = one-q*(pt['pp']/2)
    mu2 = mean2(inv*h2)
    h4 = h2+q**2*((-mu2*pt['pp']+2*pt['j2']*pt['I2']-pt['pp2'])/4)
    mu4 = mean4(inv*h4)
    h6 = h4+q**3*((-mu4*pt['pp']-mu2*pt['pp2']+2*pt['j2']*pt['I4']+
                    4*pt['j4']*pt['I2']-pt['pp4'])/6)
    long = h6-speed*q*angular
    den = (inv*h6).through(5)
    f = slope*(den-one-q*mean2(den)-q**2*mean4(den))
    z1,z2,z3,z4 = [f.part(j).R() for j in range(1,5)]
    ainv = -z1-z2*Q(1,4)-(z3*10+z3.R().R())*Q(1,9)-(z4*20+z4.R().R())*Q(1,64)
    radial = ((const(1/n)-q*(pt['j2']/n**2))*ainv).through(4)
    # Construct the oscillator directly from its value at the basepoint.
    for j,m,order,c,s in [(a+1,3-a,1,'U','V'),(4,2,a,'a2','b2'),(4,4,2*a,'a4','b4')]:
        re,im = pt[c],pt[s]
        for _ in range(order):
            re,im = re*(K[0]-A)+im*b[0],im*(K[0]-A)-re*b[0]
        angle = S([0,n*m])
        re,im = angle.cos()*re-angle.sin()*im,angle.sin()*re+angle.cos()*im
        h,t = harmonic(m)
        radial += q**((j-m)//2)*(h*re+t*im)
    return den,speed,long,angular,radial


def dot(L,R):
    return sum((x*y for x,y in zip(L,R)),P())


def det(L,M,R):
    return sum((L[t]*(M[(t+1)%3]*R[(t+2)%3]-M[(t+2)%3]*R[(t+1)%3])
                for t in range(3)),P())


def raw_recursion(pt,a,K,b,k0):
    """The direct side takes arclength derivatives of the series on the fly."""
    n = pt['om']*a
    k = (K/k0**2).sqrt()*k0
    sigma = k.derivative()/k/pt['om']
    tau = -K.inv()*pt['om']+pt['I2']+(1-a)*A*pt['om']
    assert zero(k*k-K) and zero(sigma*K-b)
    den,speed,long,angular,radial = sources(pt,a,K,b)
    def frame(X):
        N,L,T = X
        return (N.D()+T*k-L*tau,L.D()+N*tau,one+T.D()-N*k)
    def vel(X):
        return tuple(f+speed*g.R() for f,g in zip(frame(X),X))
    def Pu(X):
        return dot(vel(X),[f.du() for f in X])-den*(u*radial-v*angular)
    def Pv(X):
        return dot(vel(X),[f.dv() for f in X])-den*(v*radial+u*angular)
    def euler(X):
        return u*Pu(X)+v*Pv(X)
    def lon(X):
        return dot(vel(X),frame(X))-den*long
    def jac(X):
        return det([f.du() for f in X],[f.dv() for f in X],frame(X))-den
    def terminal(X,m):
        return (Pv(X).du()-Pu(X).dv()).part(m-1)*Q(1,m+1)
    def advance(X,m):
        N,L,T = X
        T -= euler(X).part(m)*Q(1,m)
        N += lon((N,L,T)).part(m)*(k.inv()/2)
        L -= jac((N,L,T)).part(m-1).integralV()*k
        free = terminal((N,L,T),m).c(m-2,1)*(m+1)/(k*(m*(m-1)*n))
        return N,L+u**m*free,T
    X = (u*k.inv(),(u*sigma+v)*k,P())
    inputs = {}
    for m in range(2,6):
        if m==5:
            for h,F in zip('EGJC',[euler(X),lon(X),jac(X),terminal(X,5)]):
                d = 5 if h in 'EG' else 4
                for i in range(d+1):
                    inputs[h,i] = F.c(d-i,i)
        X = advance(X,m)
        Z = terminal(X,m)
        assert zero(Z.c(m-2,1)), ('free pivot',m)
    inputs['Q',0] = Z.c(4,0)*(4*n)
    for i in (2,3,4):
        inputs['post',i] = Z.c(4-i,i)
    return inputs


def recover(inputs,K,b):
    """Recover powers K^-10 through K^8 for each of 1 and b."""
    basis = [(j,e,K**(j+10)*b**e) for j in range(-10,SIZE//2-10) for e in range(2)]
    keys = list(inputs)
    right = [K**10*inputs[key] for key in keys]
    precision = min(z.prec for z in right)
    assert precision>=CHECK, precision
    def mat(series0):
        return Matrix([[z[i] for z in series0] for i in range(CHECK)])
    left,rhs = mat([z for j,e,z in basis]),mat(right)
    def square_rows(M):
        return Matrix(M.tolist()[:SIZE])
    sol = square_rows(left).solve(square_rows(rhs))
    assert left*sol==rhs
    table = {(*h,j,e):sol[s,t] for s,(j,e,_) in enumerate(basis) for t,h in enumerate(keys)}
    return {key:v for key,v in table.items() if v},precision


def conic(pt,k0,b0):
    k0,b0 = Q(k0),Q(b0)
    assert (k0**2-A)**2+b0**2==A**2-1
    t = S([0,2*pt['om']])
    co,si = t.cos(),t.sin()
    return A+co*(k0**2-A)+si*b0, co*b0-si*(k0**2-A)


def point(a,index,pivot):
    rng = Random(324000+10*a+index)
    pt = {key:Q(rng.choice([1,-1])*rng.randint(1,4),rng.randint(1,3)) for key in r.names}
    w = [Q(2,3),Q(-1,2),Q(1)][index]
    pt.update(om=w,omi=1/w,A=A,Ai=1/A,c03=Q(0))
    if index==0:
        pt['V']=Q(0)
        pt.update({key:value(z,pt) for key,z in pivot.items()})
        pt.update({k:Q(0) for k in ('a2','b2','a4','b4')})
    elif index==1:
        pt.update(U=Q(0),j2=Q(0),j4=Q(0))
        if a==1:
            pt['V']=w*(1-2*A*pt['I2']**2)/4
            pt.update({key:value(z,pt) for key,z in pivot.items()})
    else:
        pt.update(I2=Q(0),j2=Q(0),j4=Q(0))
    assert not pt['U'] and not pt['V'] or not pt['j2'] and not pt['j4']
    return pt


def projected(pt,a,slots):
    def s(h,i,j,e=0):
        return slots.get((h,i,j,e),Q(0))
    if a==2:
        return {'B':s('post',2,2)-(5*A*A+1)*s('post',2,4)}
    w = pt['om']
    return {'H':s('Q',0,-2),
            'L':s('Q',0,0)-2*w*s('post',2,0)+4*A*w/3*s('post',2,1)-
            4*A*w*s('post',3,0,1)+8*(3*A*A+1)*w/3*s('post',2,2)}


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    global u,v,q,one
    ctx.cap = CAP
    u,v,one = P([((1,0),1)]),P([((0,1),1)]),const(1)
    q = u*u+v*v
    statement = raw_lean()
    digest = sha256()
    print('K range [-10,8], 38 Taylor coefficients to solve, 6 more to cross-check')
    for a in (1,2):
        pivot = lower(a)[3]
        for i in range(3):
            pt = point(a,i,pivot)
            sheets = [(2,0),(1,Q(-3,2)),(Q(1,2),0),(1,Q(3,2))]
            ref = None
            for k0,b0 in sheets:
                K,b = conic(pt,k0,b0)
                data = raw_recursion(pt,a,K,b,Q(k0))
                slots,prec = recover(data,K,b)
                if ref is None: ref = slots
                assert ref==slots, 'reconstruction depends on basepoint'
                output = projected(pt,a,slots)
                for name,z in output.items():
                    test = sum((value(c,pt)*slots.get(key,Q(0)) for key,c in ad.weights(name).items()),Q(0))
                    assert z==test==value(statement[name],pt), (name,z,test)
                digest.update(repr((a,i,k0,b0,sorted(slots.items()))).encode())
            print('type',a,'case',i,'omega',pt['om'],'I',pt['I2'],'U',pt['U'],'V',pt['V'],
                  'j2',pt['j2'],'bases',len(sheets),'precision',prec,output)
    print('Taylor tables sha256',digest.hexdigest())
    print('PASS. 24 direct rational jets, two turns and both regular sheets, all lower slots and tests.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
