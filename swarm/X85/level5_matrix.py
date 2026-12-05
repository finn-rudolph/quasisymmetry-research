"""Linear response of level 5 to its new constants, computed from E1-E5.

V1 and the variation of V4 are the only coordinates which enter.  This
also works with variable curvature in the unreduced jet algebra of M23.
"""

import argparse
import sys

import sympy as s
from flint import fmpq

from cc_jets import CCJets, NEW, HERE
from puiseux import symbols, tosym


def response(E):
    g, u, v, q = E.g, E.u, E.v, E.q
    iu, iv = E.idx['u'], E.idx['v']
    pp2 = g['pp2']
    quartic = sum((g[name]*u**(4-j)*v**j for j, name in enumerate(NEW[:5])), E.zero)
    F = quartic + pp2*q**2/4
    X = E.red(E.a*F)
    Y = E.red(E.d*(-E.d*X.derivative(iu) + E.b*X.derivative(iv)).integral(iv))
    V1 = [E.a*u, E.b*u+E.d*v, E.zero]
    V4 = [X, Y, E.zero]
    def field(V):
        return [E.red(a+E.nu*b) for a,b in zip(E.Fv(V), E.T(V))]
    D1, D4 = field(V1), field(V4)
    # E2_5 after using E1_5 to eliminate Z5; beta3 varies by -2 pp2 q v/nu.
    E1 = E.dot(D4, V1)+4*E.dot(D1, V4)+2*pp2*q**2*v*E.nui
    E2 = E.dot(D1, E.T(V4))+E.dot(D4,E.T(V1))
    residual = E.divq(E.red(E2-E.T(E1)/5))
    c = [E.coeff_uv(residual,3-j,j) for j in range(4)]
    return [c[2],c[3],E.red(3*E.nu*c[0]+E.dphi(c[1])-2*g.get('P0',g.get('x'))*c[1])]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--general', action='store_true')
    args = parser.parse_args()
    if args.general:
        sys.path.insert(0,str(HERE.parent/'M23'))
        from engine_p import EngineP
        E = EngineP()
    else:
        E = CCJets()
    rows = response(E)
    if not args.general:
        raw = dict(E.rows())
        base = {name:fmpq(0) for name in NEW}
        for key, p in zip(['C42','C43','Q4'],rows):
            assert (raw[key]-raw[key].subs(base)-p).is_zero()
    vals = symbols(E)
    x = s.Symbol('x')
    vals.update(x=x, k1=s.Symbol('k1'), P0=x, h0=s.Symbol('T'), T0=s.Symbol('T'), h1=s.Symbol('U'))
    for nm, row in zip(['C42','C43','Q4'],rows):
        print(nm)
        for name in NEW:
            p = row.derivative(E.idx[name])
            assert all(p.degrees()[E.idx[c]] <= 0 for c in NEW)
            print(' ',name,'=',s.factor(tosym(E,p,vals)), flush=True)


if __name__ == '__main__':
    main()
