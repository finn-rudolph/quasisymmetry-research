"""Referee of M94: kappa_6 against g'(x0) (M94 theorem.md Sec. 4, result.md U-d).

kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) (ref_kappa6.py, exact, reduced model, g = 0).
g'(x0) = d_x W(0) / 2 at g = 0, with W = (grad F x grad G) . B, F = |B|^2, G = B . grad F, from the Taylor jet of
M40's map X0 (swarm/M65/work/x0_Q.pkl via M94's Jet9) at random rational kernel coordinates (the low jet only needs
the level equations, which X0 solves for any coordinates).  arb at 200 bits; prints kappa_6 / g'(x0).
usage: ref_kappa6_g1.py [NPOINTS]
"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
import flint
from flint import arb, fmpq
flint.ctx.prec = 200
from jetF import QModel, Jet9

QM = QModel(); J9 = Jet9(); names = QM.names
rnd = random.Random(30)


def trunc(A, n):
    return {m: v for m, v in A.items() if sum(m) <= n}


def pmul(A, B, n):
    out = {}
    for ma, va in A.items():
        for mb, vb in B.items():
            k = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
            if sum(k) <= n:
                out[k] = out[k] + va * vb if k in out else va * vb
    return out


def padd(A, B, sgn=1):
    out = dict(A)
    for m, v in B.items():
        out[m] = out[m] + sgn * v if m in out else sgn * v
    return out


def gprime(val):
    X, _ = J9.taylor(val)
    chi, u = J9.polys(X)
    chi6 = {}
    for d in range(1, 7):
        chi6.update(chi[d])
    Bv = [trunc(J9.d(chi6, i), 5) for i in range(3)]
    Fp = {}
    for i in range(3):
        Fp = padd(Fp, pmul(Bv[i], Bv[i], 5))
    dF = [trunc(J9.d(Fp, i), 4) for i in range(3)]
    Gp = {}
    for i in range(3):
        Gp = padd(Gp, pmul(Bv[i], dF[i], 4))
    dG = [trunc(J9.d(Gp, i), 3) for i in range(3)]
    Np = [padd(pmul(dF[(i + 1) % 3], dG[(i + 2) % 3], 3), pmul(dF[(i + 2) % 3], dG[(i + 1) % 3], 3), -1) for i in range(3)]
    Wp = {}
    for i in range(3):
        Wp = padd(Wp, pmul(Np[i], Bv[i], 3))
    return Wp.get((0, 0, 0), arb(0)), Wp.get((1, 0, 0), arb(0)) / 2


n = int(sys.argv[1]) if (__name__ == "__main__" and len(sys.argv) > 1) else (5 if __name__ == "__main__" else 0)
for t in range(n):
    val = [arb(fmpq(rnd.randint(-9, 9), rnd.randint(1, 7))) for _ in names]
    for nm in ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6'):
        val[names.index(nm)] = arb(0)
    val[QM.ig] = arb(0)
    v = {nm: val[i] for i, nm in enumerate(names)}
    h, s = v['ph'], v['ps']
    kap = -120 * (3 * v['e3_0'] - v['e3_2'] + 2 * (h - s) * v['e3_3'] + h * h * (h - s))
    W0, g1 = gprime(val)
    print('point %d: W(0) = %.1e, g\'(x0) = %.12f, kappa_6 = %.12f, kappa_6 / g\'(x0) = %s' %
          (t, abs(float(W0.mid())), float(g1.mid()), float(kap.mid()), (kap / g1).str(30)))
