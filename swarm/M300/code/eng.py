"""M300 engine A: Taylor series of M126's level-<=4 flow X (X64's export r4_exact.json) at a point of Fix, at
symmetric constants (omG = lFG = 0), and the series of Xi_4 along the orbit.

sigma-chart.  On an orbit through Fix (K = Kb = k, g = i gam, Q = i bet, Q' = rho, J = 0 at t = 0) put tau = i t:
    K = kp(tau), Kb = kp(-tau), g = i gp(tau), gb = -i gp(-tau), Q = i bp(tau), Qb = -i bp(-tau),
    Q' = rp(tau), Qb' = rp(-tau), J = i j(tau),
with REAL power series kp, gp, bp, rp, j (this is the reversor sigma; the code asserts that every polynomial becomes
real).  The flow in tau:
    kp' = gp - 2 km bp,  gp' = -hF kp + 2 gm bp,  bp' = -rp,  rp' = R2,  j' = -((rm R2 + rp R2m)/2 + E),
R2 = Q2/i, E = ImQQ3, xm(tau) = xp(-tau).  Xi_4 = sum_n xi_n tau^n; on Fix the odd xi_n vanish and the Taylor
coefficients in t are c_2m = (-1)^m xi_2m (= N_2m/(2m)!).  An orbit through Fix has Xi_4 constant iff xi_2m = 0, m >= 1.

Two back-ends on the same Horner tapes: numpy float64 batches (series_np) and mpmath (series_mp).
Unknown vector z = (k, gam, bet, rho, hF, hFF, omF, lFF, lGG).
"""
import json
import os
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = json.load(open(os.path.join(REPO, 'swarm/X64/lane/r4_exact.json')))
VARS = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J', 'u0', 'ub0', 'q0', 'qb0']
PARS = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
SYM = ['hF', 'hFF', 'omF', 'lFF', 'lGG']
# power of i carried by each variable in the sigma-chart
IPOW = {'g0': 1, 'gb0': 3, 'Q0': 1, 'Qb0': 3, 'J': 1, 'q0': 3, 'qb0': 1, 'I': 1}
ZN = ['k', 'gam', 'bet', 'rho'] + SYM


def sigma_poly(terms, unit_pow):
    """JSON terms -> {state exponents: {symmetric-parameter exponents: Fraction}}, divided by i^unit_pow."""
    out = {}
    for num, den, mons in terms:
        ip = -unit_pow
        ex = [0] * len(VARS)
        pe = [0] * len(SYM)
        dead = False
        for v, e in mons:
            ip += IPOW.get(v, 0) * e
            if v in ('omG', 'lFG'):
                dead = True
            elif v in SYM:
                pe[SYM.index(v)] += e
            elif v != 'I':
                ex[VARS.index(v)] += e
        if dead:
            continue
        assert ip % 2 == 0, 'not real in the sigma-chart'
        c = Fraction(num, den) * (1 if ip % 4 == 0 else -1)
        dd = out.setdefault(tuple(ex), {})
        dd[tuple(pe)] = dd.get(tuple(pe), 0) + c
    return {e: {p: c for p, c in dd.items() if c} for e, dd in out.items() if any(dd.values())}


def horner(poly):
    """('c', {par exps: coeff}) | ('m', var, node) | ('a', node, node)"""
    zero = (0,) * len(VARS)
    if all(e == zero for e in poly):
        return ('c', poly.get(zero, {}))
    cnt = [sum(1 for e in poly if e[i]) for i in range(len(VARS))]
    v = max(range(len(VARS)), key=lambda i: cnt[i])
    p1, p0 = {}, {}
    for e, c in poly.items():
        if e[v]:
            p1[e[:v] + (e[v] - 1,) + e[v+1:]] = c
        else:
            p0[e] = c
    node = ('m', v, horner(p1))
    return ('a', node, horner(p0)) if p0 else node


def flatten(node, tape):
    if node[0] == 'c':
        tape.append(('c', node[1]))
    elif node[0] == 'm':
        r = flatten(node[2], tape)
        tape.append(('m', node[1], r))
    else:
        r1 = flatten(node[1], tape)
        r2 = flatten(node[2], tape)
        tape.append(('a', r1, r2))
    return len(tape) - 1


H = {'R2': horner(sigma_poly(DATA['Q2'], 1)), 'E': horner(sigma_poly(DATA['ImQQ3'], 0)),
     'Xi': horner(sigma_poly(DATA['Xi'], 0))}
TAPE = {}
for _k in ('R2', 'E'):
    TAPE[_k] = []
    flatten(H[_k], TAPE[_k])
# conjugate check: Qb2 must be the sigma-image of Q2 (Qb2 = -i R2(-tau)); checked numerically in validate.py


def count(node):
    return 1 if node[0] == 'c' else (1 + count(node[2]) if node[0] == 'm' else count(node[1]) + count(node[2]))


# ------------------------------------------------------------------------------------------- numpy batch back-end
def _conv(a, b, n):
    """coefficient n of the product of two series stored as (N+1, B)"""
    return np.einsum('kb,kb->b', a[:n+1], b[n::-1])


def series_np(z, N, want_xi=True):
    """z: (B, 9).  Returns X (13, B, N+1) [kp, km, gp, gm, bp, bm, rp, rm, j, up, um, vp, vm], xi (B, N+1) and
    (R2, E) series (B, N+1)."""
    z = np.atleast_2d(np.asarray(z))
    dt = np.result_type(z.dtype, float)          # complex input: complex-step derivatives (the chart is real-analytic)
    z = z.astype(dt)
    B = z.shape[0]
    par = {s: z[:, 4+i] for i, s in enumerate(SYM)}
    pmc = {}

    def pmval(pd):
        tot = np.zeros(B, dt)
        for pe, c in pd.items():
            if pe not in pmc:
                v = np.ones(B, dt)
                for s, e in zip(SYM, pe):
                    if e:
                        v = v * par[s]**e
                pmc[pe] = v
            tot += float(c) * pmc[pe]
        return tot

    X = np.zeros((13, N+1, B), dt)                  # layout (variable, order, batch): rows contiguous
    sgn = (-1.0)**np.arange(N+1)
    X[0, 0] = X[1, 0] = z[:, 0]
    X[2, 0] = X[3, 0] = z[:, 1]
    X[4, 0] = X[5, 0] = z[:, 2]
    X[6, 0] = X[7, 0] = z[:, 3]
    X[9, 0] = X[10, 0] = 1 / z[:, 0]
    X[11, 0] = X[12, 0] = 1 / z[:, 2]
    regs = {k: np.zeros((len(TAPE[k]), N+1, B), dt) for k in TAPE}
    R2s = np.zeros((N+1, B), dt)
    R2m = np.zeros((N+1, B), dt)
    Es = np.zeros((N+1, B), dt)
    hF = par['hF']
    for n in range(N):
        for key in ('R2', 'E'):
            rg = regs[key]
            for r, op in enumerate(TAPE[key]):
                if op[0] == 'm':
                    rg[r, n] = np.einsum('kb,kb->b', X[op[1], :n+1], rg[op[2], n::-1])
                elif op[0] == 'a':
                    np.add(rg[op[1], n], rg[op[2], n], out=rg[r, n])
                elif n == 0:
                    rg[r, 0] = pmval(op[1])
        R2s[n] = regs['R2'][-1, n]
        R2m[n] = sgn[n] * R2s[n]
        Es[n] = regs['E'][-1, n]
        d = {0: X[2, n] - 2 * _conv(X[1], X[4], n),
             2: -hF * X[0, n] + 2 * _conv(X[3], X[4], n),
             4: -X[6, n],
             6: R2s[n],
             8: -(0.5 * (_conv(X[7], R2s, n) + _conv(X[6], R2m, n)) + Es[n])}
        for v, val in d.items():
            X[v, n+1] = val / (n + 1)
            if v != 8:
                X[v+1, n+1] = sgn[n+1] * X[v, n+1]
        X[9, n+1] = -X[9, 0] * np.einsum('kb,kb->b', X[0, 1:n+2], X[9, n::-1])
        X[10, n+1] = sgn[n+1] * X[9, n+1]
        X[11, n+1] = -X[11, 0] * np.einsum('kb,kb->b', X[4, 1:n+2], X[11, n::-1])
        X[12, n+1] = sgn[n+1] * X[11, n+1]
    Xb = np.ascontiguousarray(X.transpose(0, 2, 1))  # (13, B, N+1)
    aux = (np.ascontiguousarray(R2s.T), np.ascontiguousarray(Es.T))
    if not want_xi:
        return Xb, None, aux
    # full series of Xi by Toeplitz products
    idx = np.arange(N+1)[:, None] - np.arange(N+1)[None, :]
    mask = idx >= 0
    idc = np.where(mask, idx, 0)
    T = [np.where(mask[None], Xb[v][:, idc], 0.0) for v in range(13)]

    def ev(node):
        if node[0] == 'c':
            out = np.zeros((B, N+1), dt)
            out[:, 0] = pmval(node[1])
            return out
        if node[0] == 'm':
            if node[2][0] == 'c':
                return pmval(node[2][1])[:, None] * Xb[node[1]]
            return np.matmul(T[node[1]], ev(node[2])[:, :, None])[:, :, 0]
        a = ev(node[1])
        if node[2][0] == 'c':
            a[:, 0] += pmval(node[2][1])
            return a
        a += ev(node[2])
        return a

    return Xb, ev(H['Xi']), aux


# ------------------------------------------------------------------------------------------- mpmath back-end
def series_mp(z, N, mp):
    """z: 9 mpf.  Returns X (13 lists), xi (list), exact rational coefficients, working precision of mp."""
    par = dict(zip(SYM, z[4:]))
    one = mp.mpf(1)

    def pmval(pd):
        tot = mp.mpf(0)
        for pe, c in pd.items():
            v = mp.mpf(c.numerator) / c.denominator
            for s, e in zip(SYM, pe):
                if e:
                    v = v * par[s]**e
            tot += v
        return tot

    def conv(a, b, n):
        return mp.fsum(a[k] * b[n-k] for k in range(n+1))

    X = [[mp.mpf(0)] * (N+1) for _ in range(13)]
    for v, val in ((0, z[0]), (1, z[0]), (2, z[1]), (3, z[1]), (4, z[2]), (5, z[2]), (6, z[3]), (7, z[3]),
                   (9, one / z[0]), (10, one / z[0]), (11, one / z[2]), (12, one / z[2])):
        X[v][0] = val
    regs = {k: [[mp.mpf(0)] * (N+1) for _ in TAPE[k]] for k in TAPE}
    R2s = [mp.mpf(0)] * (N+1)
    R2m = [mp.mpf(0)] * (N+1)
    hF = par['hF']
    for n in range(N):
        for key in ('R2', 'E'):
            rg = regs[key]
            for r, op in enumerate(TAPE[key]):
                if op[0] == 'm':
                    rg[r][n] = conv(X[op[1]], rg[op[2]], n)
                elif op[0] == 'a':
                    rg[r][n] = rg[op[1]][n] + rg[op[2]][n]
                elif n == 0:
                    rg[r][0] = pmval(op[1])
        R2s[n] = regs['R2'][-1][n]
        R2m[n] = R2s[n] * (-1)**n
        En = regs['E'][-1][n]
        d = {0: X[2][n] - 2 * conv(X[1], X[4], n), 2: -hF * X[0][n] + 2 * conv(X[3], X[4], n), 4: -X[6][n],
             6: R2s[n], 8: -((conv(X[7], R2s, n) + conv(X[6], R2m, n)) / 2 + En)}
        s = (-1)**(n+1)
        for v, val in d.items():
            X[v][n+1] = val / (n + 1)
            if v != 8:
                X[v+1][n+1] = s * X[v][n+1]
        X[9][n+1] = -X[9][0] * mp.fsum(X[0][i] * X[9][n+1-i] for i in range(1, n+2))
        X[10][n+1] = s * X[9][n+1]
        X[11][n+1] = -X[11][0] * mp.fsum(X[4][i] * X[11][n+1-i] for i in range(1, n+2))
        X[12][n+1] = s * X[11][n+1]

    def mul(a, b):
        return [conv(a, b, n) for n in range(N+1)]

    def ev(node):
        if node[0] == 'c':
            return [pmval(node[1])] + [mp.mpf(0)] * N
        if node[0] == 'm':
            if node[2][0] == 'c':
                c = pmval(node[2][1])
                return [c * x for x in X[node[1]]]
            return mul(X[node[1]], ev(node[2]))
        a, b = ev(node[1]), ev(node[2])
        return [x + y for x, y in zip(a, b)]

    return X, ev(H['Xi'])


# ------------------------------------------------------------------------------------------- Killing conditions
def killing_np(z, X=None, aux=None):
    """KC1..KC4 on Fix (relative equilibrium of the rotation), from the first-order coefficients; (B, 4)."""
    z = np.atleast_2d(z)
    if X is None:
        X, _, aux = series_np(z, 2, want_xi=False)
    k, gam, bet, rho, hF = (z[:, i] for i in range(5))
    om = (gam - 2 * k * bet) / k
    kc1 = hF * k - 2 * gam * bet + om * gam
    kc2 = rho + 2 * om * bet
    kc3 = aux[0][:, 0] - 2 * om * rho
    kc4 = X[8][:, 1]
    return np.stack([kc1, kc2, kc3, kc4], axis=1)


def resid_np(z, M, s0=1.0):
    """(xi_2, ..., xi_2M) * s0^(2m) and the Killing conditions."""
    X, xi, aux = series_np(z, 2 * M)
    sc = s0 ** (2 * np.arange(1, M+1))
    return xi[:, 2::2] * sc, killing_np(z, X, aux), xi


if __name__ == '__main__':
    print('Horner nodes: R2 %d, E %d, Xi %d' % (count(H['R2']), count(H['E']), count(H['Xi'])))
    print('tape lengths: R2 %d, E %d' % (len(TAPE['R2']), len(TAPE['E'])))
