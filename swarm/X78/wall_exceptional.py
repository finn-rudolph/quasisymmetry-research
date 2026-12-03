"""Full polarized row tests at constant X=1 and singular stationary wall amplitude."""
import argparse
import itertools
import sympy as sp
from flint import fmpq as Q
from wall_harmonics import Harmonics


ROWS=('C3','L4_W11','W30','W31','H30','H31','H32','H33','H40','H41','H42','H43','H44')


def sympy_at(f,m,vals):
    symbols={name:sp.Symbol(name) for name in m.ring.names()}
    symbols.update(vals)
    out=0
    for e,q in f.terms():
        term=sp.Rational(int(q.numerator),int(q.denominator))
        for n,deg in zip(m.ring.names(),e):
            if deg:term*=symbols[n]**deg
        out+=term
    return sp.factor(out)


def leading():
    m=Harmonics(4)
    coeff={}
    for key in ROWS:
        top,layers=m.row(key)
        shift=next(i for i,v in enumerate(layers) if v)
        coeff[key]=(shift,layers[shift],layers[shift+1] if shift<len(layers)-1 else None)
    r=sp.Symbol('r')
    for B,L in [(1,sp.Integer(2)),(4,sp.Integer(2)),(4,sp.Rational(4,3))]:
        z=sp.sqrt(B)
        vals={f'l{i}':0 for i in range(7)}
        vals.update({f'z{i}':0 for i in range(7)})
        vals.update(x=1,hF=1,l0=L,z0=z)
        print('stationary',B,L,'shift and raw leading equations',flush=True)
        for key,(gap,f,_) in coeff.items():
            value=sympy_at(f,m,vals)
            if value: print(key,gap,value,flush=True)
        # X is controlled by the slope equation. Test indicial rank in the
        # remaining two stationary directions for C,W,P,N, independent of lower profiles.
        A=[]
        for key in ('C3','L4_W11','W30','W31'):
            f=coeff[key][1]
            J=[]
            for stem in ('l','z'):
                J.append(sp.factor(sum(sympy_at(f.derivative(m.ring.names().index(stem+str(i))),m,vals)*r**i for i in range(7))))
            A.append(J)
        minors=[sp.factor(A[i][0]*A[j][1]-A[i][1]*A[j][0]) for i,j in itertools.combinations(range(4),2)]
        print('indicial 4x2',A,'minor gcd',sp.factor(sp.gcd_list(minors)),flush=True)


if __name__=='__main__':
    leading()
