"""M141: the level-5 filter (X28 order 4, M23's EngineP level(4)) at single census points, exact mod p.

For a census point (k0, P1, T0; nu, b20, b02, I2, pp, c30, c12, j2, I4) mod p, EngineP is run with the level-<=4
constants numeric (integer representatives; exact over Q, reduced mod p at the end; the only denominators are n <= 5,
2 and nu) and the level-5 constants e40, e31, e22, e13, e04, j4, pp2 symbolic. The level-5 conditions are
C42 = c[2], C43 = c[3], Q4 = ode of level(4) (c[1] fixes f4; c[0] enters the ode). Along the census orbit (Hurwitz
jets from field.py) each condition is a series affine in the level-5 constants; the point passes level 5 to order M
iff the linear system (all series coefficients up to M) is consistent mod p.

Level-4 check of the same engine: C3 = c[2] and Q3 of level(3) must vanish along the orbit (control).
Usage: level5.py p M file.json [nmax]   (survivors JSON)
"""
import io
import contextlib
import json
import sys
import time
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / 'M23'))
from flint import fmpq  # noqa: E402
from engine_p import EngineP  # noqa: E402
import field  # noqa: E402

NEW = ['e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2']


class EngineNum(EngineP):
    def __init__(self, vals, pmax=9):
        EngineP.__init__(self, pmax=pmax)
        g = self.g
        for k, v in vals.items():
            g[k] = self.one * fmpq(v)
        self.tau = self.red(g['T0'] + g['I2'] - g['nu'] * g['L'] * g['L'])
        self.iota = {0: g['nu'], 2: g['j2'], 4: g['j4']}

    # level-5 sources (beta3, bS[3], IS[5]) exactly as in M23's engine_g0.py (EngineG0.setB, used for M23 Thm 7 and
    # X31's fourth/fifth-order checks), on the general state of EngineP
    def Tinv3(self, t):
        c = lambda i, j: self.coeff_uv(t, i, j)
        t30, t21, t12, t03 = c(3, 0), c(2, 1), c(1, 2), c(0, 3)
        u, v = self.u, self.v
        x21 = t30
        x12 = -t03
        x30 = (2 * x12 - t21) / 3
        x03 = (t12 + 2 * x21) / 3
        return x30 * u ** 3 + x21 * u * u * v + x12 * u * v * v + x03 * v ** 3

    def setB(self, B=None):
        EngineP.setB(self, B)
        g = self.g
        S, q = self.S, self.q
        beta1 = self.beta[1]
        rhs3 = g['pp'] * S[3] + g['pp2'] * q * S[1] - g['j2'] * q * self.T(beta1)
        beta3 = self.red(self.nui * self.Tinv3(self.red(rhs3)))
        assert self.red(self.nu * self.T(beta3) - rhs3) == 0
        self.beta[3] = beta3
        self.bS[3] = self.red(beta3 + self.beta[2] * S[1] + beta1 * S[2])
        self.IS[5] = self.red(g['I2'] * q * S[3] + g['I4'] * q * q * S[1])


def series_eval(E, poly, jets, p, N):
    """Hurwitz series (orders 0..N) of an EngineP polynomial along the orbit; returns {new-const exponent: series}.
    jets: dict generator name -> Hurwitz series (np array, length >= N+1) mod p."""
    names = E.names
    out = {}
    cache = {}

    def mul(a, b):
        return np.array([sum(comb(m, k) * int(a[k]) * int(b[m - k]) for k in range(m + 1)) % p for m in range(N + 1)],
                        dtype=object)

    def pw(name, e):
        key = (name, e)
        if key not in cache:
            if e == 1:
                cache[key] = np.array([int(x) % p for x in jets[name][:N + 1]], dtype=object)
            else:
                cache[key] = mul(pw(name, e - 1), pw(name, 1))
        return cache[key]
    for m, c in poly.to_dict().items():
        cv = int(c.p) % p * pow(int(c.q), -1, p) % p
        if not cv:
            continue
        key = tuple(m[names.index(n)] for n in NEW)
        ser = np.zeros(N + 1, dtype=object)
        ser[0] = cv
        for i, e in enumerate(m):
            if e and names[i] not in NEW:
                ser = mul(ser, pw(names[i], e))
        out[key] = (out.get(key, np.zeros(N + 1, dtype=object)) + ser) % p
    return out


def consistent(rows, p):
    """rows: list of (coeff vector over NEW, constant) mod p; is sum c_i x_i + c0 = 0 solvable?"""
    A = np.array([list(r[0]) + [r[1]] for r in rows], dtype=object) % p
    nr, nc = A.shape
    r = 0
    for c in range(nc - 1):
        piv = next((i for i in range(r, nr) if A[i, c] % p), None)
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        for i in range(nr):
            if i != r and A[i, c] % p:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    ok = all(A[i, -1] % p == 0 for i in range(r, nr))
    return ok, r


def check(pt, p, M, F):
    t0 = time.time()
    vals = {k: pt[k] for k in ('b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4')}
    vals.update({'b11': 0, 'c21': 0, 'c03': 0})
    E = EngineNum(vals)
    E.setB()
    E.first_order()
    c2, Q2 = E.level(2)
    c3, Q3 = E.level(3)
    c4, Q4 = E.level(4)
    t1 = time.time()
    # orbit jets: k0, P, T from field.py; L = 1/k0; nu, nui constants
    N = M + 10
    C = {k: np.array([pt[k]], dtype=np.int64) for k in field.CONST}
    xi, K, PP, TT = F.run(np.array([pt['k0']]), np.array([pt['P1']]), np.array([pt['T0']]), C, N)
    Kj, Pj, Tj = K[:, 0], PP[:, 0], TT[:, 0]
    Lj = np.zeros(N + 1, dtype=np.int64)
    Lj[0] = pow(int(Kj[0]), -1, p)
    for n in range(1, N + 1):
        s = sum(comb(n, k) * int(Lj[k]) * int(Kj[n - k]) for k in range(n)) % p
        Lj[n] = (-s * int(Lj[0])) % p
    nu = pt['nu'] % p
    jets = {'L': Lj, 'k0': Kj, 'k1': Kj[1:], 'nu': np.array([nu] + [0] * N), 'nui': np.array([pow(nu, -1, p)] + [0] * N)}
    for i in range(E.kmax + 1):
        jets['P%d' % i] = Pj[i:]
        jets['T%d' % i] = Tj[i:]
    res = {}
    # level-4 control: C3, Q3 vanish along the orbit
    for nm, poly in (('C3', c3[2]), ('Q3', Q3)):
        ser = series_eval(E, E.subs(poly, {}) if False else poly, jets, p, M)
        res[nm] = all((v == 0).all() for v in ser.values())
    rows = []
    for nm, poly in (('C42', c4[2]), ('C43', c4[3]), ('Q4', Q4)):
        ser = series_eval(E, poly, jets, p, M)
        for n in range(M + 1):
            vec = []
            for j in range(len(NEW)):
                key = tuple(int(i == j) for i in range(len(NEW)))
                vec.append(int(ser.get(key, np.zeros(M + 1))[n]) % p)
            c0 = int(ser.get(tuple([0] * len(NEW)), np.zeros(M + 1))[n]) % p
            bad = [k for k in ser if sum(k) > 1 and ser[k][n] % p]
            assert not bad, 'level-5 condition not affine in the new constants: %s' % bad
            rows.append((vec, c0))
    ok, rank = consistent(rows, p)
    return {'level4_control': res, 'level5_pass': ok, 'rank': rank, 'time_engine': round(t1 - t0, 1),
            'time': round(time.time() - t0, 1)}


def _work(args):
    pt, p, M = args
    return pt, check(pt, p, M, field.Field(p))


if __name__ == '__main__':
    # usage: level5.py p M file.json [nmax] [--procs n]   (n worker processes; default 1)
    argv = [a for a in sys.argv[1:]]
    procs = 1
    if '--procs' in argv:
        i = argv.index('--procs')
        procs = int(argv[i + 1])
        del argv[i:i + 2]
    p, M = int(argv[0]), int(argv[1])
    surv = json.load(open(argv[2]))['survivors']
    nmax = int(argv[3]) if len(argv) > 3 else len(surv)
    pts = [pt.get('pt', pt) for pt in surv[:nmax]]
    if procs == 1:
        F = field.Field(p)
        for pt in pts:
            print(pt, check(pt, p, M, F), flush=True)
    else:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(procs) as pool:
            for pt, r in pool.imap(_work, [(pt, p, M) for pt in pts]):
                print(pt, r, flush=True)
