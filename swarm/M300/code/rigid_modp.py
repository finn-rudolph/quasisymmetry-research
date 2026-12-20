"""M300: is P* rigid among ALL level-<=4 solutions (not only the symmetric ones)?  Exact modulo primes.

Unknowns: the 9 state coordinates (K, Kb, g, gb, Q, Qb, Q', Qb', J), independent (complexified), and all 7
constants (hF, hFF, omF, omG, lFF, lFG, lGG): 16.  Rows: the Taylor coefficients c_k = [t^k] Xi_4(x(t)) = X^k Xi_4 / k!,
k = 1..N, of the flow of X (X64's export r4_exact.json: K' = g - 2 Kb Q, g' = hF K - 2 gb Q, Q'' = Q2,
J' = (Qb' Q2 - Q' Qb2)/(2i) + ImQQ3), computed over F_p (p = 1 mod 4, i = sqrt(-1)) with first-order jets in the 16
unknowns.  On the solution set V = {X^k Xi_4 = 0, k >= 1} the Jacobian kills three vectors at every point: the flow
X(x), the rotation generator and the scaling generator (weights of weights.py).  So rank <= 13, and rank = 13 at P*
means: near P*, V is the 3-dimensional orbit of the flow, the rotation and the scaling, i.e. P* is rigid among all
solutions of levels <= 4, symmetric or not, real or complex.  Reduction argument as in pstar_modp.py.
Checks printed: c_k = 0 mod p at P* (positive control), the three kernel vectors, the rank for N = 13..NMAX, a
random point (control).
Usage: swarm/sw run M300 swarm/M300/code/rigid_modp.py [NMAX] [nprimes]
"""
import json
import random
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

T0 = time.time()
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
NPR = int(sys.argv[2]) if len(sys.argv) > 2 else 3
N = NMAX
NV = 16
STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
VARS = STATE + ['u0', 'ub0', 'q0', 'qb0']
PARS = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']


def isprime(n):
    return n > 1 and all(n % i for i in range(2, int(n**0.5) + 1))


def sqrt_mod(a, p):
    a %= p
    for x in range(p):
        if x * x % p == a:
            return x
    return None


def jmul(a, b, p):
    out = a[0] * b
    out[1:] += b[0] * a[1:]
    return out % p


def jinv(a, p):
    r = pow(int(a[0]), -1, p)
    out = (-(r * r) % p) * a % p
    out[0] = r
    return out


def gpoly(terms, p, ii):
    """JSON terms -> {var exps: {param exps: coefficient mod p}} (i -> ii)"""
    out = {}
    for num, den, mons in terms:
        c = Fraction(num, den)
        assert c.denominator % p
        c = c.numerator * pow(c.denominator, -1, p) % p
        ex = [0] * len(VARS)
        pe = [0] * len(PARS)
        for v, e in mons:
            if v == 'I':
                c = c * pow(ii, e, p) % p
            elif v in PARS:
                pe[PARS.index(v)] += e
            else:
                ex[VARS.index(v)] += e
        dd = out.setdefault(tuple(ex), {})
        dd[tuple(pe)] = (dd.get(tuple(pe), 0) + c) % p
    return out


def horner(poly):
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


def coeffs(x0, c0, p, ii, H, TP):
    """x0: 9 state jets, c0: 7 constant jets.  Returns the Taylor coefficients of Xi_4 (N+1 jets)."""
    mono = {}

    def pmval(pd):
        tot = np.zeros(NV + 1, np.int64)
        for pe, c in pd.items():
            if pe not in mono:
                v = np.zeros(NV + 1, np.int64)
                v[0] = 1
                for q, e in zip(c0, pe):
                    for _ in range(e):
                        v = jmul(v, q, p)
                mono[pe] = v
            tot = (tot + c * mono[pe]) % p
        return tot

    def conv(a, b, n):
        s = np.zeros(NV + 1, np.int64)
        for k in range(n + 1):
            s = (s + jmul(a[k], b[n - k], p)) % p
        return s

    Z = lambda: np.zeros((N + 1, NV + 1), np.int64)  # noqa: E731
    X = [Z() for _ in range(13)]
    for v in range(9):
        X[v][0] = x0[v]
    for v, s in ((9, 0), (10, 1), (11, 4), (12, 5)):
        X[v][0] = jinv(x0[s], p)
    regs = {k: [Z() for _ in TP[k]] for k in TP}
    S = {k: Z() for k in TP}
    hF = c0[0]
    inv2i = pow(2 * ii, -1, p)
    for n in range(N):
        for key in TP:
            rg = regs[key]
            for r, op in enumerate(TP[key]):
                if op[0] == 'm':
                    rg[r][n] = conv(X[op[1]], rg[op[2]], n)
                elif op[0] == 'a':
                    rg[r][n] = (rg[op[1]][n] + rg[op[2]][n]) % p
                elif n == 0:
                    rg[r][0] = pmval(op[1])
            S[key][n] = rg[-1][n]
        K, Kb, g, gb, Q, Qb, Q1, Qb1, J = X[:9]
        d = [(g[n] - 2 * conv(Kb, Q, n)) % p,
             (gb[n] - 2 * conv(K, Qb, n)) % p,
             (jmul(hF, K[n], p) - 2 * conv(gb, Q, n)) % p,
             (jmul(hF, Kb[n], p) - 2 * conv(g, Qb, n)) % p,
             Q1[n] % p, Qb1[n] % p, S['Q2'][n] % p, S['Qb2'][n] % p,
             ((conv(Qb1, S['Q2'], n) - conv(Q1, S['Qb2'], n)) * inv2i + S['ImQQ3'][n]) % p]
        inv = pow(n + 1, -1, p)
        for v in range(9):
            X[v][n + 1] = d[v] * inv % p
        for v, s in ((9, 0), (10, 1), (11, 4), (12, 5)):
            acc = np.zeros(NV + 1, np.int64)
            for i in range(1, n + 2):
                acc = (acc + jmul(X[s][i], X[v][n + 1 - i], p)) % p
            X[v][n + 1] = (-jmul(X[v][0], acc, p)) % p

    def smul(a, b):
        out = Z()
        for n in range(N + 1):
            out[n] = conv(a, b, n)
        return out

    def ev(node):
        if node[0] == 'c':
            out = Z()
            out[0] = pmval(node[1])
            return out
        if node[0] == 'm':
            if node[2][0] == 'c':
                c = pmval(node[2][1])
                out = Z()
                for n in range(N + 1):
                    out[n] = jmul(c, X[node[1]][n], p)
                return out
            return smul(X[node[1]], ev(node[2]))
        return (ev(node[1]) + ev(node[2])) % p

    return ev(H['Xi']), X


def rank_mod(M, p):
    A = [list(map(int, row)) for row in M]
    m, n = len(A), len(A[0])
    rk = 0
    for c in range(n):
        piv = next((r for r in range(rk, m) if A[r][c] % p), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = pow(A[rk][c], -1, p)
        for r in range(m):
            if r != rk and A[r][c] % p:
                f = A[r][c] * iv % p
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk


def jets(vals, p):
    out = []
    for i, v in enumerate(vals):
        a = np.zeros(NV + 1, np.int64)
        a[0] = v % p
        a[1 + i] = 1
        out.append(a)
    return out


d = json.load(open('swarm/M132/lane/exact_point.json'))
Dv = d['D']
print('P*: Taylor coefficients c_k = [t^k] Xi_4(x(t)), k = 1..%d, Jacobian in the 9 state coordinates and the 7 constants' % N)
done = 0
for p in range(N + 2, 1 << 16):
    if done >= NPR or not isprime(p) or p % 4 != 1:
        continue
    s = sqrt_mod(Dv, p)
    if not s:
        continue
    ii = sqrt_mod(p - 1, p)
    try:
        H = {k: horner(gpoly(eng.DATA[k], p, ii)) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}
    except AssertionError:
        print('p = %d divides a denominator: skipped' % p)
        continue
    TP = {}
    for k in ('Q2', 'Qb2', 'ImQQ3'):
        TP[k] = []
        flatten(H[k], TP[k])
    for sgn in (1, -1):
        rt = sgn * s % p

        def val(name):
            a, b = d['coords'][name][:2]
            fa, fb = Fraction(a), Fraction(b)
            return (fa.numerator * pow(fa.denominator, -1, p) + fb.numerator * pow(fb.denominator, -1, p) * rt) % p
        gam = sqrt_mod(val('gam*gam'), p)
        if not gam:
            continue
        bet = val('gam*bet') * pow(gam, -1, p) % p
        assert bet * bet % p == val('bet*bet')
        if bet == 0:
            print('p = %d: P* reduces to bet = 0 (outside the chart): skipped' % p)
            continue
        rho, hF, hFF, omF, lFF, lGG = (val(nm) for nm in ('rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG'))
        # Fix point, chart k = 1: K = Kb = 1, g = i gam, gb = -i gam, Q = i bet, Qb = -i bet, Q' = Qb' = rho, J = 0
        x = [1, 1, ii * gam % p, -ii * gam % p, ii * bet % p, -ii * bet % p, rho, rho, 0]
        c = [hF, hFF, omF, 0, lFF, 0, lGG]
        t = time.time()
        xi, X = coeffs(jets(x + c, p)[:9], jets(x + c, p)[9:], p, ii, H, TP)
        vals = [int(xi[k][0]) for k in range(1, N + 1)]
        Jm = np.array([xi[k][1:] for k in range(1, N + 1)])
        # kernel vectors: flow, rotation, scaling
        flow = [int(X[v][1][0]) for v in range(9)] + [0] * 7            # x'(0) = X(x0)
        rot = [ii * x[0], -ii * x[1], ii * x[2], -ii * x[3], 2 * ii * x[4], -2 * ii * x[5], 2 * ii * x[6], -2 * ii * x[7], 0] + [0] * 7
        wst = [1, 1, 2, 2, 1, 1, 2, 2, 4]
        wpa = [2, 2, 0, -1, 0, -1, -2]
        sca = [w * v for w, v in zip(wst, x)] + [w * v for w, v in zip(wpa, c)]
        kern = [int(np.max(Jm.dot(np.array(vec, dtype=object) % p) % p)) for vec in (flow, rot, sca)]
        ranks = {n: rank_mod(Jm[:n], p) for n in range(13, N + 1)}
        print('p = %d, i = %d, sqrt(D) = %d: P* = %s' % (p, ii, rt, x + c))
        print('   c_k mod p, k = 1..%d: all zero = %s' % (N, all(v == 0 for v in vals)))
        print('   Jacobian (16 unknowns) applied to flow, rotation, scaling: max residue %s (0 = in the kernel)' % kern)
        print('   rank of the Jacobian of c_1..c_n: %s   (%.0f s)' % (ranks, time.time() - t), flush=True)
        rnd = random.Random(p)
        xr = [rnd.randrange(1, p) for _ in range(16)]
        xir, _ = coeffs(jets(xr, p)[:9], jets(xr, p)[9:], p, ii, H, TP)
        print('   control, random point: c_1..c_4 = %s' % [int(xir[k][0]) for k in range(1, 5)])
        # control with a positive-dimensional solution set: X64's Killing point (r4_mod.KILLING_PAR, killing_point)
        kp = [Fraction(v) for v in ('-4/5', '-616/125', '3/10', '-1/5', '-11241/700', '2/5', '1/2')]
        ck = [v.numerator * pow(v.denominator, -1, p) % p for v in kp]
        q = (1 + 2 * ii) * pow(10, -1, p) % p
        qb = (1 - 2 * ii) * pow(10, -1, p) % p
        xk = [1, 1, (ii + 2 * q) % p, (-ii + 2 * qb) % p, q, qb, 2 * ii * q % p, -2 * ii * qb % p, 0]
        xik, _ = coeffs(jets(xk + ck, p)[:9], jets(xk + ck, p)[9:], p, ii, H, TP)
        Jk = np.array([xik[k][1:] for k in range(1, N + 1)])
        print('   control, Killing point (X64): c_k all zero = %s; rank of the Jacobian of c_1..c_n: %s'
              % (all(int(xik[k][0]) == 0 for k in range(1, N + 1)), {n: rank_mod(Jk[:n], p) for n in range(13, N + 1, 3)}), flush=True)
        done += 1
        break
print('time %.0f s' % (time.time() - T0))
