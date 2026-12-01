"""
First test (X59 brief writer): local solutions of the statement's system away from the circles.  Numerical (float64),
evidence only.

Phat = 0 is affine in p'''' with coefficient 8 u^2 conj(p): where p != 0 it is an ODE p'''' = F(p, .., p''', u, m, consts).
The state at s = 0 is (p, p', p'', p''') in C^4, u > 0, m, and the 7 constants: 17 real numbers.  The Taylor series of
the solution is computed order by order; the remaining equation "I is constant" gives the constraints
I'(0) = I''(0) = ... = I^(K+1)(0) = 0.  Arclength scaling is removed by |p(0)| = 1.  Levenberg-Marquardt from random starts;
at each zero the numerical rank of the Jacobian gives the local dimension of the solution set.
Known non-circular solutions: helices, p = +-i (constant), u, m, eta, aFF free, the other constants 0 (a 4-dim family).
Run: swarm/sw run X59 swarm/X59/brief/local_flow.py K NSTART SEED
"""
import os
import sys
import time
import numpy as np
import sympy as sp
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]) if len(sys.argv) > 1 else 20
NST = int(sys.argv[2]) if len(sys.argv) > 2 else 20
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
CN = ['aF', 'aG', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF']
S = {n: sp.Symbol(n) for n in ['u', 'm'] + CN}
for j in range(6):
    S[f'p{j}'] = sp.Symbol(f'p{j}')
    S[f'q{j}'] = sp.Symbol(f'q{j}')
S['I'] = sp.I
Phat = sp.expand(eval(open(os.path.join(HERE, 'statement_P.txt')).read().split('=', 1)[1], {}, S))
gens = [S['u'], S['m']] + [S[f'p{j}'] for j in range(5)] + [S[f'q{j}'] for j in range(5)] + [S[c] for c in CN]
gn = [str(x) for x in gens]
poly = sp.Poly(Phat, *gens)
TERMS = []
for mon, cf in poly.terms():
    TERMS.append((complex(cf), [(gn[i], e) for i, e in enumerate(mon) if e]))
p4coef = [t for t in TERMS if any(v == 'p4' for v, _ in t[1])]
assert len(p4coef) == 1 and dict(p4coef[0][1]) == {'u': 2, 'p4': 1, 'q0': 1} and p4coef[0][0] == 8
TERMS = [t for t in TERMS if not any(v == 'p4' for v, _ in t[1])]
NS = K + 8                       # series length


def smul(a, b):
    return np.convolve(a, b)[:NS]


def sint(a):
    out = np.zeros(NS, dtype=complex)
    out[1:] = a[:-1] / np.arange(1, NS)
    return out


def sexp(a):
    out = np.zeros(NS, dtype=complex)
    out[0] = 1
    term = out.copy()
    for k in range(1, NS):
        term = smul(term, a) / k
        out = out + term
    return out


def sder(a):
    out = np.zeros(NS, dtype=complex)
    out[:-1] = a[1:] * np.arange(1, NS)
    return out


def series(x):
    c = np.zeros(NS, dtype=complex)
    c[:4] = x[0:4] + 1j * x[4:8]
    u0, m0 = x[8], x[9]
    cs = dict(zip(CN, x[10:17]))
    for n in range(0, NS - 4):
        env = make_env(c, u0, m0, cs)
        val = peval(env)[n]
        u2q = smul(smul(env['u'], env['u']), env['q0'])
        # coefficient of c[n+4] in Phat_n: 8 u0^2 conj(c0) (n+1)(n+2)(n+3)(n+4)
        fac = 8 * u2q[0] * (n + 1) * (n + 2) * (n + 3) * (n + 4)
        # contributions of p4 with the current c (c[n+4] = 0) at order n
        p4 = sder(sder(sder(sder(c))))
        val = val + 8 * smul(u2q, p4)[n]
        c[n + 4] = -val / fac
    return c, make_env(c, u0, m0, cs)


def make_env(c, u0, m0, cs):
    env = {}
    pj = c.copy()
    qj = np.conj(c)
    for j in range(5):
        env[f'p{j}'] = pj
        env[f'q{j}'] = qj
        pj, qj = sder(pj), sder(qj)
    u = u0 * sexp(-sint(env['p0'] + env['q0']))
    env['u'] = u
    mm = sint(-1j * smul(u, env['p0'] - env['q0']))
    mm[0] += m0
    env['m'] = mm
    for k, v in cs.items():
        a = np.zeros(NS, dtype=complex)
        a[0] = v
        env[k] = a
    return env


def peval(env):
    tot = np.zeros(NS, dtype=complex)
    cache = {}
    for cf, fac in TERMS:
        t = np.zeros(NS, dtype=complex)
        t[0] = cf
        for v, e in fac:
            if (v, e) not in cache:
                b = env[v]
                r = b
                for _ in range(e - 1):
                    r = smul(r, b)
                cache[(v, e)] = r
            t = smul(t, cache[(v, e)])
        tot += t
    return tot


def I_series(env, cs):
    u, m, p0, q0, p1, q1 = env['u'], env['m'], env['p0'], env['q0'], env['p1'], env['q1']
    return smul(u, smul(p1, q0) + smul(p0, q1)) + (p0 + q0) / 4 - cs['aF'] * m - cs['aG'] * (smul(m, m) + smul(u, u)) / 2


def resid(x):
    c, env = series(x)
    cs = dict(zip(CN, x[10:17]))
    Is = I_series(env, cs)
    r = [Is[k].real for k in range(1, K + 2)]      # I^(k)(0)/k! = 0, k = 1..K+1
    r.append(abs(c[0]) ** 2 - 1)
    return np.array(r)


def classify(x):
    c, env = series(x)
    helix = abs(c[0].real) < 1e-6 and np.max(np.abs(c[1:6])) < 1e-6
    return helix, c


def one(st):
    rng = np.random.default_rng(SEED * 1000 + st)
    x0 = rng.normal(size=17)
    x0[8] = abs(x0[8]) + 0.3
    x0[10:17] *= 0.5
    t1 = time.time()
    try:
        sol = least_squares(resid, x0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=17 * 18 * 80)
    except (ValueError, FloatingPointError, ZeroDivisionError) as ex:
        return st, 'error %s' % ex
    r = np.linalg.norm(sol.fun)
    if not (r < 1e-9 and sol.x[8] > 0 and np.all(np.isfinite(sol.x))):
        return st, "no zero (|res| %.1e, %.0fs)" % (r, time.time() - t1)
    helix, c = classify(sol.x)
    sv = np.linalg.svd(sol.jac, compute_uv=False)
    rk = int(np.sum(sv > 1e-7 * sv[0]))
    return st, "ZERO |res| %.1e %s p(0) %s p'(0) %s p''(0) %s u0 %.3f m0 %.3f consts %s  sv %s  dim %d  (%.0fs)" % (
        r, 'helix' if helix else 'NON-HELIX', np.round(c[0], 4), np.round(c[1], 4), np.round(c[2], 4), sol.x[8], sol.x[9],
        np.round(sol.x[10:17], 3), np.array2string(sv, precision=1), 17 - rk, time.time() - t1)


if __name__ == '__main__':
    from multiprocessing import Pool
    t0 = time.time()
    x = np.random.default_rng(0).normal(size=17)
    x[8] = 1.0
    print("K = %d: %d equations, 17 unknowns" % (K, len(resid(x))), flush=True)
    res = []
    with Pool(8) as pool:
        for st, msg in pool.imap_unordered(one, range(NST)):
            res.append(msg)
            print("start %3d: %s   [%.0fs]" % (st, msg, time.time() - t0), flush=True)
    print("starts %d, zeros %d (helices %d, others %d)   [%.0fs]" % (
        NST, sum('ZERO' in r for r in res), sum('helix' in r and 'NON' not in r for r in res), sum('NON-HELIX' in r for r in res), time.time() - t0))
    print("DONE")
