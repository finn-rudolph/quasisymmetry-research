"""M185 first test: exact check of the X165 helix route at the A -> 1 ends (exact over Q).

At A = 1 the M23 geometry is a helix with k = 1, tau = n (r - 1); F(1, r, x) = 8 r - 3, so every
finite-x end of Gamma_j at A = 1 has r = 3/8 and x a positive root of D_j(1, 3/8, x).
The two extremal normal lines of a half cell (arclength pi/(2n)) are parallel exactly when the helix
frame returns: sqrt(1 + x (r-1)^2) = 2 j sqrt(x), i.e. x = 64/(256 j^2 - 25), j = 1, 2, ...
Report the end points, pp and V there, and whether any end is such a returning helix point.
Also report the helix coplanarity value z_helix (nonzero means the ends are not even coplanar).
"""
import sys
import traceback
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from branches import A, r, x, D0, D1, PP, VN  # noqa: E402


def main():
    for j, D in ((0, D0), (1, D1)):
        p = sp.Poly(sp.expand(D.subs({A: 1, r: sp.Rational(3, 8)})), x)
        print(f'Gamma_{j}: D_{j}(1, 3/8, x) =', sp.factor(p.as_expr()))
        for root in sp.Poly(p, x).real_roots():
            xv = root
            val = sp.N(xv, 30)
            if val <= 0:
                print('   nonpositive root', val)
                continue
            n = sp.sqrt(xv)
            w = sp.sqrt(1+xv*sp.Rational(25, 64))
            ratio = sp.N(w/(2*n), 30)            # returning frame iff this is a positive integer
            pp = sp.N(PP.subs({A: 1, r: sp.Rational(3, 8), x: xv}), 20)
            vn = sp.N(VN.subs({A: 1, r: sp.Rational(3, 8), x: xv}), 20)
            # helix: in t = n l units, Y.(u1 x u2) = (tau/w) * (pi/2) * sin(w pi/(2n)) * (sign conventions aside)
            zhel = sp.N((-sp.Rational(5, 8))*n/w*sp.pi/2*sp.sin(w*sp.pi/(2*n)), 20)
            print(f'   x = {val}  w/(2n) = {ratio}  pp = {pp}  V/n = {vn}  |z_helix| ~ {abs(zhel)}')
            # exact test of the returning condition for the integer nearest to w/(2n)
            jj = int(sp.floor(ratio+sp.Rational(1, 2)))
            if jj >= 1:
                target = sp.Rational(64, 256*jj**2-25)
                print(f'   nearest integer {jj}: root equals 64/(256*{jj}^2-25)? ', sp.simplify(p.as_expr().subs(x, target)) == 0)


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
