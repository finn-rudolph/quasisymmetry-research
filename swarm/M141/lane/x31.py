"""M141: X31's H = 0 family over F_p (swarm/X31/pressure_new_family.md Sec. 1; constants from
swarm/X31/runs/pressure_frequency_solutions.json), as census points (k0, P1, T0; nu, b20, b02, I2, pp, c30, c12, j2, I4).

At a symmetry point kappa^2 = k2 = A +- sqrt(A^2 - 1): P = 0, T = (om - nu)(A - 1/k2), P' = (1 - nu/om)(om^2/k2^2 - om^2)
(kappa'' / kappa at the symmetry point), I2 = J + (nu - om) A.
  enumerate(p): all F_p-points of the family on the census domain (k0 T0 nu != 0, om != 0, nu != om).
  member(pt, p): is a census point a point of the family? (A = (k2 + 1/k2)/2, om from T0, J from I2, then every
  other coordinate and H = 0 are checked.)
"""
import json
from functools import lru_cache
from pathlib import Path

import sympy

ROOT = Path(__file__).resolve().parents[3]
A_, J_, nu_, om_ = sympy.symbols('A J nu om')
CON = ['b20', 'b02', 'pp', 'c30', 'c12', 'j2', 'I4']


@lru_cache(None)
def _exprs():
    fam = json.load(open(ROOT / 'swarm/X31/runs/pressure_frequency_solutions.json'))
    ex = {}
    for blk in ('Q2', 'Q3'):
        for k, v in fam[blk].items():
            e = sympy.sympify(v, locals={'A': A_, 'J': J_, 'nu': nu_, 'om': om_})
            num, den = sympy.fraction(sympy.together(e))
            ex[k] = (sympy.Poly(num, A_, J_, nu_, om_), sympy.Poly(den, A_, J_, nu_, om_))
    Fp = 4 * (2 * nu_ - om_) * (J_**2 + (nu_ - om_)**2) * (3 * J_**2 + 6 * nu_**2 - 8 * nu_ * om_ + 3 * om_**2)
    Gp = -8 * om_ * (2 * nu_ - om_) * J_ * (J_**2 + (nu_ - om_)**2) + 4 * (3 * nu_ - om_) * J_**2 \
        - 2 * (20 * nu_**3 - 43 * nu_**2 * om_ + 32 * nu_ * om_**2 - 8 * om_**3)
    Hp = sympy.Poly(sympy.expand((A_**2 - 1) * (A_ * Fp + Gp) - 3 * A_ * om_ + 8 * J_), A_, J_, nu_, om_)
    return ex, Hp


def _ev(poly, pt, p):
    return int(poly.eval(pt)) % p if poly.free_symbols else int(poly.as_expr()) % p


def family_consts(A, J, nu, om, p):
    ex, Hp = _exprs()
    out = {}
    for k, (n, d) in ex.items():
        dv = _ev(d, (A, J, nu, om), p)
        if dv == 0:
            return None
        out[k] = _ev(n, (A, J, nu, om), p) * pow(dv, -1, p) % p
    return out


def H(A, J, nu, om, p):
    return _ev(_exprs()[1], (A, J, nu, om), p)


def point_from(A, J, nu, om, k0, p):
    k2 = k0 * k0 % p
    ik2 = pow(k2, -1, p)
    c = family_consts(A, J, nu, om, p)
    if c is None:
        return None
    T0 = (om - nu) * (A - ik2) % p
    P1 = (1 - nu * pow(om, -1, p)) * (om * om * ik2 * ik2 - om * om) % p
    pt = {'k0': k0 % p, 'P1': P1, 'T0': T0, 'nu': nu % p, 'I2': (J + (nu - om) * A) % p}
    for k in CON:
        pt[k] = c[k]
    return pt


def enumerate_points(p):
    """all F_p-points of the family on the census domain, keyed by the census coordinates."""
    pts = {}
    sq = {}
    for x in range(1, p):
        sq.setdefault(x * x % p, []).append(x)
    for A in range(p):
        for nu in range(1, p):
            for om in range(1, p):
                if om == nu:
                    continue
                for J in range(p):
                    if H(A, J, nu, om, p):
                        continue
                    for k2 in range(1, p):
                        # k2 a root of k2^2 - 2 A k2 + 1 (k2 + 1/k2 = 2A)
                        if (k2 * k2 - 2 * A * k2 + 1) % p:
                            continue
                        for k0 in sq.get(k2, []):
                            pt = point_from(A, J, nu, om, k0, p)
                            if pt is None or pt['T0'] == 0:
                                continue
                            key = tuple(pt[k] for k in ('k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30',
                                                        'c12', 'j2', 'I4'))
                            pts.setdefault(key, []).append((A, J, nu, om))
    return pts


def member(pt, p):
    """pt: dict with the census coordinates. Returns (A, J, nu, om) or None."""
    k0, T0, nu = pt['k0'] % p, pt['T0'] % p, pt['nu'] % p
    k2 = k0 * k0 % p
    ik2 = pow(k2, -1, p)
    A = (k2 + ik2) * pow(2, -1, p) % p
    d = (A - ik2) % p
    if d == 0:
        return None
    om = (nu + T0 * pow(d, -1, p)) % p
    if om == 0 or om == nu:
        return None
    J = (pt['I2'] - (nu - om) * A) % p
    if H(A, J, nu, om, p):
        return None
    q = point_from(A, J, nu, om, k0, p)
    if q is None:
        return None
    for k in ('P1', 'T0', 'b20', 'b02', 'pp', 'c30', 'c12', 'j2', 'I4'):
        if q[k] != pt[k] % p:
            return None
    return (A, J, nu, om)


if __name__ == '__main__':
    import sys
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    pts = enumerate_points(p)
    print('p %d: X31 family points on the census domain: %d (from %d parameter points)' % (
        p, len(pts), sum(len(v) for v in pts.values())))
