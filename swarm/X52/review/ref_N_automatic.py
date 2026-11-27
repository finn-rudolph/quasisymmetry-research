"""Referee of X52: mechanism.md Sec. 4 (the 13-column Schur chart at the wall g = 0) and its consequence that M94's
non-degeneracy (N) holds automatically where h s kappa_6 != 0.

At random rational points (y_lo, h, s) of M94's reduced model (M56's Q-model, free coordinates e7_4, e8_0, e8_2, e8_5,
e8_6 set to 0, read with M94's referee's reader ref_sbchain.column), with g kept as a variable:
  - kappa_6 A(g) k(g) has g-order >= 2 in every row (68342c39), rho0 := [g^2](A(g) k(g));
  - rank A(0) = 13; J := the 13 coordinate columns other than e7_1; rank A(0) J = 13;
  - r(0) != 0, i.e. rank [A(0) J | rho0] = 14 (exact over Q);
  - rho0 = -(30 / kappa_6) D(0) with D(0) = [g^1](A k1) (X45's divided column): checked entrywise;
  - sigma_min(A(g)) / g^2 at g = 1e-2 .. 1e-6 (mpmath, 60 digits): bounded away from 0 (it tends to a constant).
usage (repository root): swarm/sw run X52 swarm/X52/review/ref_N_automatic.py [NPOINTS] [SEED]
Written 2026-11-27 by the referee of X52 (Claude Opus 5.5).
"""
import os, sys, random, time
from fractions import Fraction
from flint import fmpq, fmpq_mat
import mpmath
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M94', 'review'))
from ref_sbchain import column, labels, names, HI14, LO  # noqa: E402

NPTS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 2026112752)
t0 = time.time()
ig = names.index('pg')
COLS = {n: column(n) for n in HI14}
fail = 0


def poly_g(d, vals):
    """evaluate a column entry {monomial: c} at vals (all variables but g) -> {g-power: Fraction}"""
    out = {}
    for m, c in d.items():
        v = Fraction(c)
        for i, e in enumerate(m):
            if e and i != ig:
                v *= vals[names[i]] ** e
        k = m[ig]
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def rank(rows):
    return fmpq_mat([[fmpq(x.numerator, x.denominator) for x in r] for r in rows]).rank()


for pt in range(NPTS):
    while True:
        vals = {n: Fraction(rnd.randint(-9, 9), rnd.randint(1, 5)) for n in LO}
        h = Fraction(rnd.choice([-1, 1]) * rnd.randint(1, 9), rnd.randint(1, 4))
        s = Fraction(rnd.choice([-1, 1]) * rnd.randint(1, 9), rnd.randint(1, 4))
        vals['ph'], vals['ps'] = h, s
        e30, e32, e33, e44 = vals['e3_0'], vals['e3_2'], vals['e3_3'], vals['e4_4']
        kap = -120 * (3 * e30 - e32 + 2 * (h - s) * e33 + h ** 2 * (h - s))
        if kap != 0:
            break
    L = 2 * e33 + h ** 2
    c83 = (72 * e30 * h - 72 * e30 * s + 12 * e32 * h + 24 * e33 ** 2 + 48 * e33 * h ** 2 - 12 * e44
           + 18 * h ** 4 - 5 * h ** 2) / 2
    k0 = {'e7_1': Fraction(1), 'e8_3': -(6 * e33 + 3 * h ** 2)}
    k1 = {'e6_2': Fraction(1), 'e7_2': -Fraction(5, 2) * L, 'e8_3': c83, 'e8_4': Fraction(5, 2) * L ** 2}
    # columns as polynomials in g: A[r][n] = {k: c}
    A = [[poly_g(COLS[n].get(r, {}), vals) for n in HI14] for r in range(len(labels))]
    col = {n: j for j, n in enumerate(HI14)}
    # kappa_6 k(g) = kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3, as {coordinate: {g-power: c}}
    kk = {}
    for n, c in k0.items():
        kk.setdefault(n, {})[0] = kk.get(n, {}).get(0, 0) + kap * c
    for n, c in k1.items():
        kk.setdefault(n, {})[1] = kk.get(n, {}).get(1, 0) - 30 * c
    kk['e8_3'][1] = kk['e8_3'].get(1, 0) + 3 * h * kap

    def mulsum(r, vec):
        out = {}
        for n, pv in vec.items():
            for a, ca in A[r][col[n]].items():
                for b, cb in pv.items():
                    out[a + b] = out.get(a + b, 0) + ca * cb
        return {k: v for k, v in out.items() if v}
    Akk = [mulsum(r, kk) for r in range(len(labels))]
    order_ok = all(min(d) >= 2 for d in Akk if d)
    rho0 = [d.get(2, Fraction(0)) / kap for d in Akk]
    k1v = {n: {0: c} for n, c in k1.items()}
    D0 = [mulsum(r, k1v).get(1, Fraction(0)) for r in range(len(labels))]
    rho_D = all(rho0[r] == -30 * D0[r] / kap for r in range(len(labels)))
    A0 = [[A[r][j].get(0, Fraction(0)) for j in range(len(HI14))] for r in range(len(labels))]
    J = [j for j, n in enumerate(HI14) if n != 'e7_1']
    A0J = [[row[j] for j in J] for row in A0]
    rA0, rA0J = rank(A0), rank(A0J)
    rAug = rank([A0J[r] + [rho0[r]] for r in range(len(labels))])
    ok = order_ok and rho_D and rA0 == 13 and rA0J == 13 and rAug == 14
    # sigma_min(A(g)) / g^2
    mpmath.mp.dps = 60
    ratios = []
    for e in range(2, 7):
        gv = mpmath.mpf(10) ** (-e)
        Ag = mpmath.matrix([[sum(mpmath.mpf(c.numerator) / c.denominator * gv ** k for k, c in A[r][j].items())
                             for j in range(len(HI14))] for r in range(len(labels))])
        sv = mpmath.svd_r(Ag, compute_uv=False)
        ratios.append(mpmath.nstr(min(sv) / gv ** 2, 8))
    fail += not ok
    print('point %d (h=%s, s=%s, kappa_6=%s): order(kappa_6 A k) >= 2: %s; rho0 = -30 D0/kappa_6: %s; rank A(0) %d, '
          'rank A(0)J %d, rank [A(0)J | rho0] %d (r(0) != 0: %s); sigma_min(A(g))/g^2 at g = 1e-2..1e-6: %s  [%s] (%.0fs)'
          % (pt, h, s, kap, order_ok, rho_D, rA0, rA0J, rAug, rAug == 14, ratios, 'ok' if ok else 'FAIL',
             time.time() - t0), flush=True)
print('FAILURES: %d  (%.0fs)' % (fail, time.time() - t0))
sys.exit(3 if fail else 0)
