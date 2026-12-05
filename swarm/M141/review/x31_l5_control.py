"""M141 referee: a NON-Killing positive control for the lane's level-5 filter (lane/level5.py).

X31 Theorem C (swarm/X31/fourth_complete_theorem.md): on X31's H = 0 family, fourth physical order (= level 5) holds
exactly on nu = 2 omega and f1 = f2 = f3 = 0 (swarm/X31/runs/pressure_double_reduced.json; variables A, r = J/omega,
x = omega^2), a 0-dimensional set of degree 58 over Q. Its F_p-points (where they exist and are rational in the census
chart: omega = sqrt(x), kappa^2 = A +- sqrt(A^2 - 1), kappa) are census points that pass level 5. level5.py must say
PASS there (and FAIL at the same point with nu moved off 2 omega along the family, where X31 Sec. 4 forces failure).
Usage: x31_l5_control.py pmin pmax M
"""
import json
import sys
from pathlib import Path

import numpy as np
import sympy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / 'lane'))
import field  # noqa: E402
import x31  # noqa: E402
import level5  # noqa: E402

pmin, pmax, M = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
A_, r_, x_ = sympy.symbols('A r x')
F = [sympy.Poly(sympy.sympify(d['poly']), A_, r_, x_) for d in
     json.load(open(ROOT / 'swarm/X31/runs/pressure_double_reduced.json'))]


def roots_mod(p):
    ar = np.arange(p, dtype=np.int64)
    pw = {e: np.array([pow(int(t), e, p) for t in ar], dtype=np.int64) for e in range(12)}
    out = []
    for xv in range(1, p):
        ok = np.ones((p, p), dtype=bool)
        for f in F:
            val = np.zeros((p, p), dtype=np.int64)
            for (a, b, c), co in f.terms():
                cc = int(co) % p * pow(xv, c, p) % p
                val = (val + cc * np.outer(pw[a], pw[b])) % p
            ok &= (val == 0)
        for A, r in zip(*np.nonzero(ok)):
            if (A * (A * A - 1)) % p:
                out.append((int(A), int(r), xv))
    return out


def sqrts(a, p):
    return [s for s in range(1, p) if s * s % p == a % p]


fieldc = {}
found = 0
for p in sympy.primerange(pmin, pmax + 1):
    rts = roots_mod(p)
    pts = []
    for A, r, xv in rts:
        for om in sqrts(xv, p):
            nu, J = 2 * om % p, r * om % p
            for s in sqrts(A * A - 1, p):
                for k2 in ((A + s) % p, (A - s) % p):
                    for k0 in sqrts(k2, p):
                        pt = x31.point_from(A, J, nu, om, k0, p)
                        if pt is not None and pt['T0'] % p:
                            pts.append(((A, r, xv, om, k0), pt))
    print('p = %d: %d F_p-roots of f1 = f2 = f3 = 0 (A (A^2 - 1) x != 0); %d census points' % (p, len(rts), len(pts)),
          flush=True)
    if not pts:
        continue
    Fp = field.Field(p)
    for par, pt in pts[:2]:
        C = {k: np.array([pt[k]], dtype=np.int64) for k in field.CONST}
        xi, _, _, _ = Fp.run(np.array([pt['k0']]), np.array([pt['P1']]), np.array([pt['T0']]), C, 30)
        lev4 = bool((xi[:, 0] % p == 0).all())
        res = level5.check(pt, p, M, Fp)
        # control: the same (A, J, omega, kappa) with nu = 2 omega + 1, re-solved on H = 0 is not available in closed form;
        # instead a family point off nu = 2 omega: same A, omega, k0, scan nu, J with H = 0
        A, r, xv, om, k0 = par
        ctrl = None
        for nu2 in range(1, p):
            if nu2 in (om, 2 * om % p):
                continue
            for J2 in range(p):
                if x31.H(A, J2, nu2, om, p) == 0:
                    q2 = x31.point_from(A, J2, nu2, om, k0, p)
                    if q2 is not None and q2['T0'] % p:
                        ctrl = q2
                        break
            if ctrl:
                break
        rc = level5.check(ctrl, p, M, Fp) if ctrl else None
        print('  point %s (A, r, x, omega, k0) = %s: level <= 4 to order 30: %s; level 5: %s; control off nu = 2 omega: %s'
              % (pt, par, lev4, res, rc), flush=True)
        found += 1
    if found >= 2:
        break
