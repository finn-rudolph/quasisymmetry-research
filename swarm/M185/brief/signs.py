"""M185 first test: exact sign change of the coplanarity triple product on each P5 curve.

For one coplanar point per family found by scan.py / scan2.py, take rational A = A* -/+ delta,
isolate the nearby real root r of Res_x(F, D_j)(A, r) over Q to width 1e-40, take x from F = 0
(the root with D_j enclosing 0), and enclose
    z = Y(pi/2) . (U(0) x (-V(pi/2)))
with the rigorous X158 Taylor steps (swarm/X158/closure.py, remainder bound proved in
swarm/X158/sharpness.md; requires |c|+|d|, |c|+|r|, |d|+|r| < 16).  Opposite signs at the two exact
curve points, with the line angle enclosed away from 0 and pi, show a genuine meeting of the two
extremal normal lines on the arc between them (continuity of z along the arc; the arc being one
smooth branch between the two points is checked only numerically by scan2.py).
"""
import sys
import traceback
from pathlib import Path

import sympy as sp
from flint import arb, fmpq, ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]/'X158'))
from branches import A, r, x, F, D0, D1, PP  # noqa: E402
from closure import step  # noqa: E402


def ball(q):
    q = sp.Rational(q)
    return arb(fmpq(int(q.p), int(q.q)))


def ev(expr, vals):
    p = sp.Poly(expr, A, r, x)
    out = arb(0)
    for (i, j, k), cf in p.terms():
        out += ball(cf)*vals[0]**i*vals[1]**j*vals[2]**k
    return out


def point(D, Aq, rstar):
    R = sp.Poly(sp.resultant(F, D, x).subs(A, Aq), r)
    best = None
    for (lo, hi), m in R.intervals(eps=sp.Rational(1, 10**40)):
        mid = (lo+hi)/2
        if best is None or abs(mid-rstar) < abs(best[0]-rstar):
            best = (mid, lo, hi, m)
    mid, lo, hi, m = best
    assert m == 1
    Ab = ball(Aq)
    rb = ball(lo)+arb(0, ball(hi-lo))
    Fx = sp.Poly(F, x)
    al, be, ga = (ev(Fx.coeff_monomial(t), (Ab, rb, arb(0))) for t in (x**2, x, 1))
    disc = (be*be-4*al*ga).sqrt()
    cands = [(-be+disc)/(2*al), (-be-disc)/(2*al)]
    good = [xb for xb in cands if xb > 0 and ev(D, (Ab, rb, xb)).contains(0)]
    assert len(good) == 1, [ev(D, (Ab, rb, xb)) for xb in cands]
    return Ab, rb, good[0]


def triple(Ab, rb, xb, pieces=64, N=60):
    n = xb.sqrt()
    a, b = ((Ab+1)/2).sqrt(), ((Ab-1)/2).sqrt()
    c, d = (a+b)/n, (a-b)/n
    assert max(abs(c)+abs(d), abs(c)+abs(rb), abs(d)+abs(rb)) < 16
    h = arb.pi()/(2*pieces)
    assert 16*h < ball(sp.Rational(2, 5))
    error = arb(0, ball(sp.Rational(2, 5)**(N+1)))
    Fm = [[arb(int(i == j)) for j in range(4)] for i in range(3)]
    for j in range(pieces):
        Fm = [step(row, h*j, h, c, d, rb, N, error) for row in Fm]
    V = [row[2] for row in Fm]
    Y = [row[3] for row in Fm]
    z = Y[2]*V[0]-Y[0]*V[2]
    cos = -V[1]          # u1 . u2 with u1 = e_2, u2 = -V
    return z, cos


def main():
    ctx.prec = 200
    cases = [('Gamma_0 (particular), M23 point', D0, sp.Rational(15695, 10000), 0.5011938899, sp.Rational(1, 2000)),
             ('Gamma_1 (quadratic)', D1, sp.Rational(10553454, 10**7), -0.880263907564, sp.Rational(1, 2000))]
    for name, D, Ac, rstar, dl in cases:
        print('==', name)
        signs = []
        for Aq in (Ac-dl, Ac+dl):
            Ab, rb, xb = point(D, Aq, rstar)
            z, cos = triple(Ab, rb, xb)
            pp = ev(PP, (Ab, rb, xb))
            print(f'  A={Aq} r={rb.str(12)} x={xb.str(12)} pp={pp.str(8)}  z={z.str(10)}  cos(angle)={cos.str(10)}')
            assert not z.contains(0) and not pp.contains(0)
            assert abs(cos) < ball(sp.Rational(99, 100))
            signs.append(z > 0)
        print('  sign change of z between the two exact curve points:', signs[0] != signs[1])
        assert signs[0] != signs[1]
    print('PASS: each family has an exact sign change of the coplanarity product at nonzero slope')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
