# Last updated 2026-11-26 22:31 by X45
"""Check the integral affine identities and prepare the two shear columns of the augmented matrix."""
from pathlib import Path
from fractions import Fraction
from math import lcm
import os
import pickle
import hashlib
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from sympy import factorint

LANE = Path(__file__).resolve().parent
P = 65521
FREE = ('e7_4','e8_0','e8_2','e8_5','e8_6')
PIVOTS = [((7,(2,1,0)),'e6_3'), ((8,(1,1,2)),'e6_5'), ((7,(0,3,0)),'e6_1'),
          ((9,(0,0,5)),'e7_2'), ((8,(3,1,0)),'e7_3'), ((9,(0,5,0)),'e8_1'),
          ((9,(2,3,0)),'e8_4'), ((9,(4,1,0)),'e8_3'), ((8,(3,0,1)),'e6_0'),
          ((9,(2,0,3)),'e6_4'), ((9,(2,1,2)),'e7_5'), ((9,(2,2,1)),'e7_0')]
LAST = (9,(4,0,1))


def load():
    with (LANE/'scratch/rowsQ.pkl').open('rb') as f:
        names, rr, om = pickle.load(f)
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    return names, ctx, {k:ctx.from_dict(r) for k,r in rr.items()}, ctx.from_dict(om)


def compare9(names, ctx, rows):
    with (LANE.parent/'M56/runs/qmodel.pkl').open('rb') as f:
        Q = pickle.load(f)
    ix = [names.index(n) for n in Q['names']]
    for lab, d in Q['inv'].items():
        full = {}
        for m,c in d.items():
            exp = [0]*len(names)
            for j,e in zip(ix,m):
                exp[j] = e
            full[tuple(exp)] = fmpq(c.numerator,c.denominator)
        assert rows[lab] == ctx.from_dict(full), lab
    assert set(Q['inv']) == {k for k in rows if k[0] <= 9}


def parts(names,ctx,rows,om):
    v = dict(zip(names,ctx.gens()))
    h,g,s = (v[n] for n in ('ph','pg','ps'))
    a,b,c,d = (v['e3_'+str(i)] for i in range(4))
    l = 2*d+h*h
    kap = -120*(3*a-c+(h-s)*l)
    p3 = (b+5*c+s)*h*h-4*c*h*s+24*a*s*s+(24*a+2*b+10*c+2*h)*d+4*(h+s)*v['e4_4']-3*v['e4_1']+v['e4_3']
    p5 = (h-s)*l*l+2*(3*a-c)*l-h*l-v['e4_0']+v['e4_1']
    assert rows[5,(0,1,0)]+4*p3 == 4*g*(b*h+5*c*h-18*a*s-d-g*s)
    r = {m: rows[n,m] for n,m in rows if n==10}
    r3 = r[3,0,3]
    l5o = r[3,2,1]+2*r[1,4,1]-2*(h+2*s)*(r[3,1,2]-r[1,3,2])
    F = [r[1,0,5],r[1,1,4],3*r3+r[1,2,3],r[3,1,2]+r[1,3,2]-12*(h+2*s)*r3,2240*h*s*l5o-om*r3]
    k0p = {'e7_1':1,'e8_3':-3*l+3*h*g}
    c83 = (72*a*(h-s)+12*c*h+24*d*d+48*d*h*h-12*v['e4_4']+18*h**4-5*h*h)/2
    k1 = {'e6_2':1,'e7_2':-5*l/2,'e8_3':c83,'e8_4':5*l*l/2}
    k0dg = lambda f: sum(f.derivative(names.index(n))*cf for n,cf in k0p.items())
    k1d = lambda f: sum(f.derivative(names.index(n))*cf for n,cf in k1.items())
    delta = lambda f: kap*k0dg(f)-30*g*k1d(f)
    iz = names.index('pg')
    def coeff(f,k=0):
        return ctx.from_dict({e[:iz]+(0,)+e[iz+1:]:c for e,c in f.to_dict().items() if e[iz]==k})
    target = [0,0,1200*p3,-4800*(h+2*s)*p3,2240*3600*h*s*p5-400*coeff(om)*p3]
    for i,f in enumerate(F):
        assert coeff(delta(f))==0 and coeff(delta(f),1)==target[i], i
    for lab, f in rows.items():
        if lab[0] < 10:
            assert k0dg(f)==(30*g if lab==LAST else 0)
            assert coeff(k1d(f)) == (kap if lab==LAST else 0)
    return v, F, kap, p3, p5, k0dg, k1d, coeff


if __name__ == '__main__':
    names,ctx,rows,om=load()
    compare9(names,ctx,rows)
    print('All 28 full unreduced stage 5-9 polynomials equal the M56 Q-model coefficientwise.')
    v,F,kap,p3,p5,k0dg,k1d,coeff=parts(names,ctx,rows,om)
    levels = [j for j,n in enumerate(names) if n.startswith('e') and int(n[1])>=6]
    for group,fs in [('stage 5-9',[f for (n,m),f in rows.items() if n<10]),
                     ('stage 10',[f for (n,m),f in rows.items() if n==10]), ('Omega',[om]),('F1-F5',F)]:
        den = lcm(*(int(c.q) for f in fs for c in f.coeffs()))
        deg = max(sum(e[j] for j in levels) for f in fs for e in f.monoms())
        assert den%P and deg <= 1
        print(group,'rows',len(fs),'denominator lcm',den,'primes',list(factorint(den)),'total high degree',deg)
    print('kappa A k divisible by g^2; all five target g^0,g^1 identities over Q; E5 + 4P3 exact; no residues reconstructed.')
    print('Omega(g) - Omega(0) =', om-coeff(om))
    for i,f in enumerate(F):
        assert all(not f.derivative(j) for j,n in enumerate(names) if n.startswith('e9_'))
        delta = kap*k0dg(f)-30*v['pg']*k1d(f)
        print('F',i+1,'terms',len(f),'g^2 derivative coefficient:',coeff(delta,2))
    print('rowsQ.pkl sha256',hashlib.sha256((LANE/'scratch/rowsQ.pkl').read_bytes()).hexdigest())
