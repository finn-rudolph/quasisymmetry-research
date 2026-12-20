"""M300: the rank test of rigid_modp.py (all 16 unknowns: 9 state coordinates and 7 constants; rows
c_k = [t^k] Xi_4(x(t)), k = 1..N) in mpmath with first-order jets, at the conic's symmetry point (kappa maximal; M277
units; constants of M277's referee) and, as a control, at P*.  Rigid among all level-<=4 solutions <=> the Jacobian
has exactly the 3-dimensional kernel spanned by the flow, the rotation and the scaling.
Printed: max |c_k|, the singular values of the Jacobian (rows scaled to norm 1, columns relative), and the residues
of the three kernel vectors.
Usage: swarm/sw run M300 swarm/M300/code/rigid_mp.py <conic|pstar> [N] [dps]
"""
import sys
import time
from fractions import Fraction

import mpmath as mp
import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402
import pts  # noqa: E402


class R:
    """the variable lists and the Horner builder of rigid_modp.py (copied: that script has no import guard)"""
    VARS = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J', 'u0', 'ub0', 'q0', 'qb0']
    PARS = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']

    @staticmethod
    def horner(poly):
        zero_ = (0,) * len(R.VARS)
        if all(e == zero_ for e in poly):
            return ('c', poly.get(zero_, {}))
        cnt = [sum(1 for e in poly if e[i]) for i in range(len(R.VARS))]
        v = max(range(len(R.VARS)), key=lambda i: cnt[i])
        p1, p0 = {}, {}
        for e, cc in poly.items():
            if e[v]:
                p1[e[:v] + (e[v] - 1,) + e[v+1:]] = cc
            else:
                p0[e] = cc
        node = ('m', v, R.horner(p1))
        return ('a', node, R.horner(p0)) if p0 else node

    @staticmethod
    def flatten(node, tape):
        if node[0] == 'c':
            tape.append(('c', node[1]))
        elif node[0] == 'm':
            r = R.flatten(node[2], tape)
            tape.append(('m', node[1], r))
        else:
            r1 = R.flatten(node[1], tape)
            r2 = R.flatten(node[2], tape)
            tape.append(('a', r1, r2))
        return len(tape) - 1


T0 = time.time()
name = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
DPS = int(sys.argv[3]) if len(sys.argv) > 3 else 30
NV = 16


def gpoly(terms):
    out = {}
    for num, den, mons in terms:
        c = mp.mpc(mp.mpf(num) / den)
        ex = [0] * len(R.VARS)
        pe = [0] * len(R.PARS)
        for v, e in mons:
            if v == 'I':
                c = c * mp.mpc(0, 1)**e
            elif v in R.PARS:
                pe[R.PARS.index(v)] += e
            else:
                ex[R.VARS.index(v)] += e
        dd = out.setdefault(tuple(ex), {})
        dd[tuple(pe)] = dd.get(tuple(pe), 0) + c
    return out


def jmul(a, b):
    out = a[0] * b
    out[1:] = out[1:] + b[0] * a[1:]
    return out


def jinv(a):
    r = 1 / a[0]
    out = (-(r * r)) * a
    out[0] = r
    return out


def zero():
    return np.array([mp.mpc(0)] * (NV + 1), dtype=object)


def coeffs(x0, c0, H, TP):
    mono = {}

    def pmval(pd):
        tot = zero()
        for pe, c in pd.items():
            if pe not in mono:
                v = zero()
                v[0] = mp.mpc(1)
                for q, e in zip(c0, pe):
                    for _ in range(e):
                        v = jmul(v, q)
                mono[pe] = v
            tot = tot + c * mono[pe]
        return tot

    def conv(a, b, n):
        s = zero()
        for k in range(n + 1):
            s = s + jmul(a[k], b[n - k])
        return s

    Z = lambda: [zero() for _ in range(N + 1)]  # noqa: E731
    X = [Z() for _ in range(13)]
    for v in range(9):
        X[v][0] = x0[v]
    for v, s in ((9, 0), (10, 1), (11, 4), (12, 5)):
        X[v][0] = jinv(x0[s])
    regs = {k: [Z() for _ in TP[k]] for k in TP}
    S = {k: Z() for k in TP}
    hF = c0[0]
    for n in range(N):
        for key in TP:
            rg = regs[key]
            for r, op in enumerate(TP[key]):
                if op[0] == 'm':
                    rg[r][n] = conv(X[op[1]], rg[op[2]], n)
                elif op[0] == 'a':
                    rg[r][n] = rg[op[1]][n] + rg[op[2]][n]
                elif n == 0:
                    rg[r][0] = pmval(op[1])
            S[key][n] = rg[-1][n]
        K, Kb, g, gb, Q, Qb, Q1, Qb1, J = X[:9]
        d = [g[n] - 2 * conv(Kb, Q, n), gb[n] - 2 * conv(K, Qb, n), jmul(hF, K[n]) - 2 * conv(gb, Q, n),
             jmul(hF, Kb[n]) - 2 * conv(g, Qb, n), Q1[n], Qb1[n], S['Q2'][n], S['Qb2'][n],
             (conv(Qb1, S['Q2'], n) - conv(Q1, S['Qb2'], n)) * (1 / mp.mpc(0, 2)) + S['ImQQ3'][n]]
        for v in range(9):
            X[v][n + 1] = d[v] * (mp.mpf(1) / (n + 1))
        for v, s in ((9, 0), (10, 1), (11, 4), (12, 5)):
            acc = zero()
            for i in range(1, n + 2):
                acc = acc + jmul(X[s][i], X[v][n + 1 - i])
            X[v][n + 1] = -jmul(X[v][0], acc)

    def ev(node):
        if node[0] == 'c':
            out = Z()
            out[0] = pmval(node[1])
            return out
        if node[0] == 'm':
            if node[2][0] == 'c':
                c = pmval(node[2][1])
                return [jmul(c, X[node[1]][n]) for n in range(N + 1)]
            b = ev(node[2])
            return [conv(X[node[1]], b, n) for n in range(N + 1)]
        a, b = ev(node[1]), ev(node[2])
        return [x + y for x, y in zip(a, b)]

    return ev(H['Xi']), X


mp.mp.dps = DPS
H = {k: R.horner(gpoly(eng.DATA[k])) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}
TP = {}
for k in ('Q2', 'Qb2', 'ImQQ3'):
    TP[k] = []
    R.flatten(H[k], TP[k])
if name == 'conic':
    z = pts.conic(DPS)[0]
else:
    z = pts.pstar(1, 1, DPS)
mp.mp.dps = DPS
k, gam, bet, rho = z[:4]
I = mp.mpc(0, 1)
x = [mp.mpc(k), mp.mpc(k), I * gam, -I * gam, I * bet, -I * bet, mp.mpc(rho), mp.mpc(rho), mp.mpc(0)]
c = [mp.mpc(z[4]), mp.mpc(z[5]), mp.mpc(z[6]), mp.mpc(0), mp.mpc(z[7]), mp.mpc(0), mp.mpc(z[8])]
vals = x + c
jets = []
for i, v in enumerate(vals):
    a = zero()
    a[0] = v
    a[1 + i] = mp.mpc(1)
    jets.append(a)
xi, X = coeffs(jets[:9], jets[9:], H, TP)
ck = [xi[j][0] for j in range(1, N + 1)]
J = [[xi[j][1 + i] for i in range(NV)] for j in range(1, N + 1)]
print('%s, %d digits, rows c_1..c_%d, 16 unknowns (K Kb g gb Q Qb Q1 Qb1 J | hF hFF omF omG lFF lFG lGG)  (%.0f s)' % (name, DPS, N, time.time() - T0))
print('   max |c_k| = %s   (the input point has about 19 digits for the conic, all digits for P*)' % mp.nstr(max(abs(v) for v in ck), 3))
flow = [X[v][1][0] for v in range(9)] + [mp.mpc(0)] * 7
rot = [I * x[0], -I * x[1], I * x[2], -I * x[3], 2 * I * x[4], -2 * I * x[5], 2 * I * x[6], -2 * I * x[7], mp.mpc(0)] + [mp.mpc(0)] * 7
wst = [1, 1, 2, 2, 1, 1, 2, 2, 4]
wpa = [2, 2, 0, -1, 0, -1, -2]
sca = [w * v for w, v in zip(wst, x)] + [w * v for w, v in zip(wpa, c)]
for lab, vec in (('flow', flow), ('rotation', rot), ('scaling', sca)):
    r = max(abs(mp.fsum(J[j][i] * vec[i] for i in range(NV))) / mp.sqrt(mp.fsum(abs(J[j][i])**2 for i in range(NV))) for j in range(N))
    print('   %s: max over rows of |J v| / |row| = %s' % (lab, mp.nstr(r, 3)))
Cs = [abs(v) + mp.mpf('0.01') for v in vals]
A = mp.matrix(N, NV)
for j in range(N):
    nr = mp.sqrt(mp.fsum(abs(J[j][i] * Cs[i])**2 for i in range(NV)))
    for i in range(NV):
        A[j, i] = J[j][i] * Cs[i] / nr
S = mp.svd_c(A, compute_uv=False)
print('   singular values (rows scaled, columns relative): %s' % [mp.nstr(s, 3) for s in S])
print('   rigid <=> exactly 3 singular values at the noise level (kernel: flow, rotation, scaling)')
print('time %.0f s' % (time.time() - T0))
