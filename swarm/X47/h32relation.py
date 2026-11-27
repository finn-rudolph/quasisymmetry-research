# Last updated 2026-11-27 07:57 by X47
"""Look for a small exact generating set of the wall-32 linear h coefficient ideal."""
import argparse
from collections import defaultdict
from functools import reduce
from pathlib import Path
from hashlib import sha256
import pickle

from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular
from h32flat import projection_w, describe
from hregci import remove, integral, p_unit

def load(path):
    names,P,B=pickle.loads(Path(path).read_bytes())
    R=fmpq_mpoly_ctx.get(tuple(names),ordering='degrevlex')
    def p(d):return R.from_dict({m:fmpq(*q) for m,q in d.items()})
    return R,list(map(p,P)),list(map(p,B))

def run(a):
    R,base,extra=load(a.input)
    P,C0=base;x,z,w,h,s,A=R.gens()
    delta=32*z-1
    units=[s,z,8*z-1,24*z-1]
    L=P.derivative('w')
    mapped=projection_w(R,[C0]+extra,P-L*w,L)
    E=remove(mapped[0],units+[delta])
    print('projected constant E',len(E),E.degrees(),'p-unit normalization',bool(p_unit(E.leading_coefficient())),flush=True)
    E=E/E.leading_coefficient()
    d=E.derivative('x');c=E-x*d
    assert not c.degrees()[0] and not d.degrees()[0]
    assert E.factor()[1]==[(E,1)] or len(E.factor()[1])==1
    def eliminate_x(f,deg):
        terms={}
        for m,q in f.terms():terms.setdefault(int(m[0]),{})[(0,)+m[1:]]=q
        return sum((R.from_dict(row)*(-c)**i*d**(deg-i) for i,row in terms.items()),R.constant(0))
    deg=max(f.degrees()[0] for f in mapped[1:] if f)
    projections=[eliminate_x(f,deg) for f in mapped[1:]]
    G=reduce(lambda a,b:a.gcd(b),projections[1:])
    cof=[g/G for g in projections[1:]]
    print('raw second-group gcd',describe(G),flush=True)
    print('unit-removed second group quotients', [describe(remove(q,units)) for q in cof],flush=True)
    pivots=[i+1 for i,q in enumerate(cof) if q and remove(q,units).is_constant() and p_unit(remove(q,units).leading_coefficient())]
    print('unit pivots without any w or x inversion',pivots,flush=True)
    assert all(integral(q) for q in cof)
    assert pivots
    assert integral(E) and integral(mapped[0]/E) and remove(mapped[0]/E,units+[delta]).is_constant()
    assert d.gcd(c).is_constant()
    i=pivots[0]
    selected=cof[i-1]
    assert all(integral(f) for f in base+extra+cof)
    for j,q in enumerate(cof,1):
        assert not (selected*mapped[j+1]-q*mapped[i+1])%E
    # Check P remains prime with its z=1/32 section and C0 is nonzero on that section.
    wall=fmpq(1,32)
    assert P.derivative('w') == -8*s*delta
    assert not P.subs({'z':wall}).degrees()[2]
    assert P.subs({'z':wall})==fmpq(3,128)*((128*A**2+1)*s-2*A)
    F=C0.subs({'z':wall})
    parts={}
    for m,c in F.terms():parts.setdefault(int(m[4]),{})[m[:4]+(0,m[5])]=c
    d_s=max(parts)
    value=sum((R.from_dict(t)*(2*A)**j*(128*A**2+1)**(d_s-j) for j,t in parts.items()),R.constant(0))
    assert value and integral(value) and any(int(q.p)%65521 for q in value.coeffs())
    print('C0 at the wall after P pivot: degree',value.degrees(),'terms',len(value),'nonzero both Q and p',flush=True)
    print('second-group exact double projection identities verified, with no p denominators',flush=True)
    if a.out:
        i=pivots[0]
        rows=base+[extra[0],extra[i]]
        vals=lambda f:{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()}
        data=pickle.dumps(([str(v) for v in R.gens()],[vals(f) for f in rows]))
        Path(a.out).write_bytes(data)
        print('four-generator candidate SHA256',sha256(data).hexdigest(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out');run(p.parse_args())
