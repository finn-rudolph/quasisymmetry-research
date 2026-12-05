"""Referee cross-check: straight-isotropic members of class T (psi divisible by (R-R0)^2+z^2),
built by the referee's own Goursat recurrence in u=R-R0+iz, v=R-R0-iz for the PHYSICAL flux
  4 psi_uv - (psi_u+psi_v)/R = -R^2 P'(psi) - I(psi) I'(psi),
then fed to X79's exact two-row axis test (swarm/X79/axis/query.py), an engine independent of
X81's compatibility rows. Usage: goursat_query.py R0 I1 P1 P2 [I2 P3 ...] --stages 9 10 11
"""
import sys, json, argparse
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'X79' / 'axis'))
import sympy as sp
from query import query

def goursat(R0, I, P, n):
    u, v = sp.symbols('u v')
    R = R0 + (u + v) / 2
    c = {}
    psi = sp.Integer(0)
    def trunc(expr, deg):
        p = sp.Poly(sp.expand(expr), u, v)
        return sum(co * u**i * v**j for (i, j), co in p.terms() if i + j <= deg)
    Ip = lambda x: sum(k * I[k] * x**(k - 1) for k in range(1, len(I)))
    Iv = lambda x: sum(I[k] * x**k for k in range(len(I)))
    Pp = lambda x: sum(k * P[k] * x**(k - 1) for k in range(1, len(P)))
    Rinv = sum((-(u + v) / 2)**k / R0**(k + 1) for k in range(n + 1))
    for N in range(2, n + 1):           # total degree of the new terms
        rhs = (sp.diff(psi, u) + sp.diff(psi, v)) * Rinv - R**2 * Pp(psi) - Iv(psi) * Ip(psi)
        rhs = trunc(rhs, N - 2)
        p = sp.Poly(rhs, u, v) if rhs != 0 else None
        new = 0
        for i in range(0, N - 1):
            j = N - 2 - i
            co = p.coeff_monomial(u**i * v**j) if p is not None else 0
            new += sp.Rational(co) / (4 * (i + 1) * (j + 1)) * u**(i + 1) * v**(j + 1)
        psi = sp.expand(psi + new)
    # check: residual vanishes through degree n-2
    res = trunc((4 * sp.diff(psi, u, v) - (sp.diff(psi, u) + sp.diff(psi, v)) * Rinv
                 + R**2 * Pp(psi) + Iv(psi) * Ip(psi)), n - 2)
    assert sp.expand(res) == 0
    r = sp.symbols('r')
    f = sp.Poly(sp.expand(psi.subs({u: r, v: r})), r)
    fco = [f.coeff_monomial(r**k) for k in range(n + 1)]
    # evenness in z: psi(u,v) symmetric
    assert sp.expand(psi - psi.subs({u: v, v: u}, simultaneous=True)) == 0
    return [str(Q(int(sp.fraction(x)[0]), int(sp.fraction(x)[1]))) for x in fco]

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('R0'); ap.add_argument('I', help='comma list I0,I1,...'); ap.add_argument('P', help='comma list 0,P1,P2,...')
    ap.add_argument('--stages', nargs='+', type=int, default=[9, 10, 11])
    a = ap.parse_args()
    R0 = sp.Rational(a.R0)
    I = [sp.Rational(x) for x in a.I.split(',')]
    P = [sp.Rational(x) for x in a.P.split(',')]
    n = max(a.stages) + 2
    f = goursat(R0, I, P, n)
    inp = dict(R0=a.R0, f=f, g=[], I=[str(x) for x in I], P=[str(x) for x in P])
    print('input', json.dumps(inp))
    for L in a.stages:
        print(json.dumps(query(inp, L)), flush=True)
