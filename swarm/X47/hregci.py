# Last updated 2026-11-27 07:52 by X47
"""Exact complete-intersection presentation of the regular order-four coefficient ideal on the x-pivot open."""
import argparse
from hashlib import sha256
from pathlib import Path
import pickle
from flint import nmod_mpoly_ctx
from structure import polynomials

P=65521

def p_unit(c):
    return int(c.p)%P and int(c.q)%P

def integral(f):
    return all(int(c.q)%P for c in f.coeffs())

def remove(f,units):
    for g in units:
        while f and not f%g:
            f=f/g
    return f

def normal(f,units):
    g=remove(f,units)
    if not g:return g
    c=g.leading_coefficient()
    assert p_unit(c)
    return g/c

def run(a):
    names,R,rows=polynomials(a.coefficients)
    x,z,s,v=R.gens()
    E=rows[0]
    d=E.derivative(0);c=E-x*d
    assert d and not d.degrees()[0] and not c.degrees()[0]
    units=[s,z,8*z-1,24*z-1,32*z-1]
    pivot=normal(d,units)
    units.append(pivot)
    projected=[]
    for f in rows[1:]:
        parts={}
        for m,c0 in f.terms():
            parts.setdefault(int(m[0]),{})[(0,)+m[1:]]=c0
        degree=max(parts)
        g=sum((R.from_dict(poly)*(-c)**j*d**(degree-j) for j,poly in parts.items()),R.constant(0))
        projected.append(normal(g,units))
    F,G=projected[0],projected[6]
    assert F and G
    multipliers=[f/G for f in projected[1:]]
    assert all(integral(p) for p in [d,c,pivot,F,G]+multipliers)
    assert multipliers[5]==1
    print('two exact projected generators',len(F),len(G),'normalized x-pivot terms',len(pivot),flush=True)
    print('all other projected rows are multiples of the second, quotient lengths',list(map(len,multipliers)),flush=True)
    k=nmod_mpoly_ctx.get(('z','s','a'),P,ordering='degrevlex')
    def mod(f):
        assert not f.degrees()[0]
        return k.from_dict({tuple(m[1:]):int(c.p)*pow(int(c.q),-1,P)%P for m,c in f.terms()})
    g=mod(F).gcd(mod(G))
    print('gcd mod p',str(g),flush=True)
    assert g.is_constant()
    print('EXACT T2 by p-regular complete intersection on the x-pivot open',flush=True)
    if a.out:
        data=pickle.dumps((names,[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()}
                                  for f in (E,pivot,F,G)]))
        Path(a.out).write_bytes(data)
        print('normalized data sha256',sha256(data).hexdigest(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('coefficients');p.add_argument('--out');run(p.parse_args())
