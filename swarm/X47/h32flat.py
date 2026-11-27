# Last updated 2026-11-27 07:55 by X47
"""Compute the exact two associated graded ideals of the adapted z=1/32 order-two chart."""
import argparse
from functools import reduce
from hashlib import sha256
from pathlib import Path
import pickle

from flint import fmpq
from hcwall_thin import first_rows
from hregci import remove,integral,p_unit

def projection_w(R,rows,C,L):
    d=max(f.degrees()[2] for f in rows if f)
    out=[]
    for f in rows:
        by={}
        for m,c in f.terms():
            assert not m[3]
            by.setdefault(int(m[2]),{})[m[:2]+(0,)+m[3:]]=c
        out.append(sum((R.from_dict(v)*(-C)**j*L**(d-j) for j,v in by.items()),R.constant(0)))
    return out

def describe(f):
    if not f:return 'zero'
    return [(str(q) if len(q)<12 else (len(q),q.degrees()),e) for q,e in f.factor()[1]]

def build(path):
    R,P,U,V=first_rows(path,1)
    x,z,w,h,s,a=R.gens()
    L=P.derivative('w');C=P-L*w
    B=[U[0]*V[i]-U[i]*V[0] for i in range(1,len(U))]
    c0=[f.subs({'h':0}) for f in B]
    c1=[f.derivative(3).subs({'h':0}) for f in B]
    v0=V[0].subs({'h':0})
    A=projection_w(R,c0,C,L)
    E=reduce(lambda a,b:a.gcd(b),A)
    cof=[f/E for f in A]
    units=[s,z,8*z-1,24*z-1]
    print('P-w projected constant gcd shape',describe(E),flush=True)
    print('constant gcd quotient shapes',[describe(remove(f,units)) for f in cof],flush=True)
    pivots=[j for j,q in enumerate(cof) if q and remove(q,units).is_constant()]
    if not pivots:
        print('no guard-unit constant pivot',flush=True)
        return None
    j=pivots[0]
    p=cof[j]
    assert p_unit(remove(p,units).leading_coefficient())
    assert p_unit(remove(U[0],units).leading_coefficient()) and remove(U[0],units).is_constant()
    assert all(integral(f) for f in U+V+B+A+cof)
    order1=[]
    for i,q in enumerate(cof):
        Q=(p*c0[i]-q*c0[j])/P
        assert integral(Q)
        z1=U[0]*(p*c1[i]-q*c1[j])-Q*v0
        if z1:
            z1=remove(z1,units)
            assert integral(z1)
            if p_unit(z1.leading_coefficient()):z1=z1/z1.leading_coefficient()
            if z1 not in order1:order1.append(z1)
    print('constant ideal exactly P and C row',j+1,'constant degree and length',c0[j].degrees(),len(c0[j]),flush=True)
    print('linear h-module additional rows',len(order1),'sorted sizes',sorted(map(len,order1)),flush=True)
    assert c0[j]%P
    return R,[P,c0[j]],order1

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('normal');p.add_argument('--out');a=p.parse_args()
    d=build(a.normal)
    if d and a.out:
        R,K,extra=d
        row=lambda f:{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()}
        data=pickle.dumps(([str(v) for v in R.gens()],[row(f) for f in K],[row(f) for f in extra]))
        Path(a.out).write_bytes(data)
        print('exact graded ideals SHA256',sha256(data).hexdigest(),flush=True)
