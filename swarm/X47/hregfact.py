# Last updated 2026-11-27 07:52 by X47
"""Factor exact order-four coefficient rows and their x-eliminants to look for a smaller presentation."""
import argparse
from functools import reduce
from structure import polynomials

def signature(f):
    scalar, factors=f.factor()
    return [(str(q) if len(q)<=8 else (len(q),tuple(map(int,q.degrees()))),int(k)) for q,k in factors]

def normalized(f,units):
    for unit in units:
        while f and not f%unit: f=f/unit
    return f/f.leading_coefficient() if f else f

def run(a):
    _,R,rows=polynomials(a.input)
    x,z,s,b=R.gens()
    if a.z:rows=[f.subs({'z':a.z}) for f in rows]
    E=rows[0]
    d=E.derivative(0);c=E-x*d
    assert d and not d.degrees()[0] and not c.degrees()[0]
    units=[s] if a.z else [s,z,8*z-1,24*z-1,32*z-1]
    w=normalized(d,units)
    print('E factors',signature(E),'x pivot',signature(w),flush=True)
    C=[]
    for i,f in enumerate(rows[1:],1):
        degree=int(f.degrees()[0])
        by={j:{} for j in range(degree+1)}
        for m,c0 in f.terms():by[int(m[0])][(0,)+m[1:]]=c0
        g=sum((R.from_dict(row)*(-c)**j*d**(degree-j) for j,row in by.items()),R.constant(0))
        g=normalized(g,units+[w])
        if not g:continue
        print(i,'original',signature(f),'projected',signature(g),flush=True)
        C.append(g)
    print('projected row set size',len({str(f) for f in C}),flush=True)
    print('common projected factor',signature(reduce(lambda f,g:f.gcd(g), C)),flush=True)
    nonunit=[(i+1,j+1,signature(f.gcd(g))) for i,f in enumerate(C) for j,g in enumerate(C[:i]) if not f.gcd(g).is_constant()]
    print('nontrivial pair gcd',nonunit,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--z',type=int);run(p.parse_args())
