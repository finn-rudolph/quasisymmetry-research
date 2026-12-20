"""Referee engine for M300 results 0 and 2: the tangent space of the level-<=4 solution set, from M126's own rows.

Independent of X64's export (r4_exact.json), of the lane's flow X, Xi_4, prolongation and Jacobian code: it uses only
M126's polynomials C3, w11, e03, e12 (swarm/M126/lane/code/level4.py, confirmed by independent derivations, fact
64f35a61) and M126's derivation (K' = g - 2 Kb Q, g' = hF K - 2 gb Q, conjugates; D Q_j = Q_{j+1}).

Unknowns (complexified, all independent): K0, Kb0, g0, gb0, the Taylor coefficients q_0..q_M, qb_0..qb_M of Q(t),
Qb(t), and the 8 constants hF, hFF, omF, omG, hFFF, lFF, lFG, lGG.  Rows: every Taylor coefficient of C3, w11, e03,
cj(e03), e12, cj(e12) (C3 and w11 are real: cj = itself, checked) that involves only q_j with j <= M.

1. Base series.  From initial data (K0, Kb0, g0, gb0, q0, qb0, q1, qb1) and the constants, q_{n+2}, qb_{n+2} are
   solved order by order from C3[n] = 0 and w11[n-1] = 0 (affine in them; the 2x2 minor is checked to be a unit);
   at n = 0 the second equation is J = Im(conj(Q) Q'') = 0 (Fix).  hFFF is solved from e03[0] (affine).
   Positive control: then every row (also e03, e12 and conjugates at all orders) must vanish mod p.
2. Jacobian of all rows in all unknowns at the base series (first-order jets over F_p), its kernel, and the projection
   of the kernel onto the initial data (K0, Kb0, g0, gb0, q0, qb0, q1, qb1, q2, qb2, 8 constants): an upper bound for
   the Zariski tangent space of the solution set (initial data of formal solutions).  The projections decrease with
   M.  Rigid <=> it equals the span of the flow, the rotation and the scaling (checked to lie in the kernel).

Usage: swarm/sw run <ID> swarm/M300/review/jet126.py pstar|conic|killing M [primes...]
"""
import json
import sys
import time
from fractions import Fraction

import numpy as np
from flint import nmod_mat

sys.path.insert(0, 'swarm/M126/lane/code')
import level4  # noqa: E402

T0 = time.time()
WHAT = sys.argv[1]
M = int(sys.argv[2])
PRIMES = [int(x) for x in sys.argv[3:] if x.isdigit()]
L = M + 1
CN = ['hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG']
NU = 4 + 2 * L + 8
IK = {'K0': 0, 'Kb0': 1, 'g0': 2, 'gb0': 3}
IQ, IQB = 4, 4 + L
IC = {c: 4 + 2 * L + i for i, c in enumerate(CN)}
INIT = [0, 1, 2, 3, IQ, IQB, IQ + 1, IQB + 1, IQ + 2, IQB + 2] + [IC[c] for c in CN]

D126 = level4.compute(3, verbose=False)
POLYS = {}
for k in ('C3', 'w11', 'e03', 'e12'):
    POLYS[k] = D126[k]
    cjk = level4.cj(D126[k])
    if (cjk - D126[k]).is_zero():
        print('%s: real (cj = itself), %d terms' % (k, D126[k].nterms()))
    else:
        POLYS[k + 'b'] = cjk
        print('%s: not real; rows of %s and of its conjugate, %d terms each' % (k, k, D126[k].nterms()))
ORDER = {}
for k, P in POLYS.items():
    dmax = 0
    for mono, _ in P.d.items():
        for v, e in mono:
            if v.startswith('Q'):
                dmax = max(dmax, int(v.lstrip('Qb')))
    ORDER[k] = dmax
print('highest derivative of Q in each polynomial:', ORDER)


def toep(a):
    n = len(a)
    T = np.zeros((n, n), np.int64)
    for i in range(n):
        T[i:, i] = a[:n - i]
    return T


class Ring:
    def __init__(self, p, ii):
        self.p, self.ii = p, ii

    def smul(self, A, B):
        """product of two jet-series (L, NU+1)"""
        p = self.p
        TA, TB = toep(A[:, 0]), toep(B[:, 0])
        out = np.empty_like(A)
        out[:, 0] = TA.dot(B[:, 0]) % p
        out[:, 1:] = (TA.dot(B[:, 1:]) % p + TB.dot(A[:, 1:]) % p) % p
        return out

    def cmul(self, c, S):
        """constant jet c (NU+1,) times jet-series S"""
        p = self.p
        out = (c[0] * S) % p
        out[:, 1:] = (out[:, 1:] + np.outer(S[:, 0], c[1:]) % p) % p
        return out

    def jmul(self, a, b):
        p = self.p
        out = (a[0] * b) % p
        out[1:] = (out[1:] + b[0] * a[1:]) % p
        return out

    def jinv(self, a):
        p = self.p
        r = pow(int(a[0]), -1, p)
        out = (-(r * r) % p) * a % p
        out[0] = r
        return out


def build(R, base, cvals):
    """base: dict K0, Kb0, g0, gb0 (ints), q, qb (lists of L ints); cvals: dict of the 8 constants (ints).
    Returns the dict of jet-series of M126's generators and the constant jets."""
    p = R.p
    unit = lambda idx, val: (lambda a: (a.__setitem__(0, val % p), a.__setitem__(1 + idx, 1), a)[2])(np.zeros(NU + 1, np.int64))  # noqa: E731
    C = {c: unit(IC[c], cvals[c]) for c in CN}
    Z = lambda: np.zeros((L, NU + 1), np.int64)  # noqa: E731
    Q, Qb = Z(), Z()
    for j in range(L):
        Q[j] = unit(IQ + j, base['q'][j])
        Qb[j] = unit(IQB + j, base['qb'][j])
    K, Kb, g, gb = Z(), Z(), Z(), Z()
    for nm, S in (('K0', K), ('Kb0', Kb), ('g0', g), ('gb0', gb)):
        S[0] = unit(IK[nm], base[nm])
    hF = C['hF']

    def cv(A, B, n):
        acc = np.zeros(NU + 1, np.int64)
        for k in range(n + 1):
            acc = (acc + R.jmul(A[k], B[n - k])) % p
        return acc
    for n in range(L - 1):
        iv = pow(n + 1, -1, p)
        K[n + 1] = (g[n] - 2 * cv(Kb, Q, n)) % p * iv % p
        Kb[n + 1] = (gb[n] - 2 * cv(K, Qb, n)) % p * iv % p
        g[n + 1] = (R.jmul(hF, K[n]) - 2 * cv(gb, Q, n)) % p * iv % p
        gb[n + 1] = (R.jmul(hF, Kb[n]) - 2 * cv(g, Qb, n)) % p * iv % p

    def sinv(S):
        U = Z()
        U[0] = R.jinv(S[0])
        for n in range(1, L):
            acc = np.zeros(NU + 1, np.int64)
            for i in range(1, n + 1):
                acc = (acc + R.jmul(S[i], U[n - i])) % p
            U[n] = (-R.jmul(U[0], acc)) % p
        return U
    G = {'K0': K, 'Kb0': Kb, 'g0': g, 'gb0': gb, 'u0': sinv(K), 'ub0': sinv(Kb)}
    for base_, S in (('Q', Q), ('Qb', Qb)):
        cur = S
        for j in range(6):
            G['%s%d' % (base_, j)] = cur
            nxt = Z()
            for n in range(L - 1):
                nxt[n] = cur[n + 1] * (n + 1) % p
            cur = nxt
    return G, C


def evalpoly(R, P, G, C):
    p, ii = R.p, R.ii
    cache = {}
    tot = np.zeros((L, NU + 1), np.int64)
    for mono, cf in P.d.items():
        c = cf.numerator % p * pow(cf.denominator, -1, p) % p
        cj = np.zeros(NU + 1, np.int64)
        cj[0] = 1
        svars = []
        for v, e in mono:
            if v == 'I':
                c = c * pow(ii, e, p) % p
            elif v in C:
                for _ in range(e):
                    cj = R.jmul(cj, C[v])
            else:
                svars += [v] * e
        key = tuple(svars)
        if key not in cache:
            S = None
            for i in range(len(svars)):
                sub = tuple(svars[:i + 1])
                if sub in cache:
                    S = cache[sub]
                    continue
                S = G[svars[i]].copy() if S is None else R.smul(S, G[svars[i]])
                cache[sub] = S
            if S is None:
                S = np.zeros((L, NU + 1), np.int64)
                S[0, 0] = 1
            cache[key] = S
        tot = (tot + c * R.cmul(cj, cache[key])) % p
    return tot


def rows_of(R, G, C):
    rows, vals, labels = [], [], []
    for k, P in POLYS.items():
        S = evalpoly(R, P, G, C)
        for n in range(L - ORDER[k]):
            rows.append(S[n, 1:])
            vals.append(int(S[n, 0]))
            labels.append((k, n))
    return np.array(rows), vals, labels


def solve_series(R, init, cvals, verbose=True):
    """order-by-order solution of C3[n] = 0, w11[n-1] = 0 for q_{n+2}, qb_{n+2} (n = 0: C3[0] = 0 and J = 0)"""
    p = R.p
    base = dict(init)
    base['q'] = list(init['q']) + [0] * (L - len(init['q']))
    base['qb'] = list(init['qb']) + [0] * (L - len(init['qb']))
    minors = []
    for n in range(0, L - 2):
        G, C = build(R, base, cvals)
        S3 = evalpoly(R, POLYS['C3'], G, C)
        r1 = S3[n]
        if n == 0:
            # J = (Qb Q'' - Q Qb'')/(2i) = 0 at t = 0, Q'' = 2 q2:  qb0 q2 - q0 qb2 = 0
            r2 = np.zeros(NU + 1, np.int64)
            r2[0] = (base['qb'][0] * base['q'][2] - base['q'][0] * base['qb'][2]) % p
            r2[1 + IQ + 2] = base['qb'][0] % p
            r2[1 + IQB + 2] = (-base['q'][0]) % p
        else:
            S11 = evalpoly(R, POLYS['w11'], G, C)
            r2 = S11[n - 1]
        a = [[int(r1[1 + IQ + n + 2]), int(r1[1 + IQB + n + 2])], [int(r2[1 + IQ + n + 2]), int(r2[1 + IQB + n + 2])]]
        det = (a[0][0] * a[1][1] - a[0][1] * a[1][0]) % p
        minors.append(det)
        assert det, 'singular 2x2 minor at order %d' % n
        b = [(-int(r1[0])) % p, (-int(r2[0])) % p]
        di = pow(det, -1, p)
        x = ((a[1][1] * b[0] - a[0][1] * b[1]) * di % p, (-a[1][0] * b[0] + a[0][0] * b[1]) * di % p)
        base['q'][n + 2] = (base['q'][n + 2] + x[0]) % p
        base['qb'][n + 2] = (base['qb'][n + 2] + x[1]) % p
    return base, minors


def solve_consts(R, base, cvals, unknowns, polys):
    """the constants in `unknowns` from the rows of `polys` (affine in them; asserted by the residual check)"""
    p = R.p
    G, C = build(R, base, cvals)
    A, b = [], []
    for k in polys:
        S = evalpoly(R, POLYS[k], G, C)
        for n in range(L - ORDER[k]):
            A.append([int(S[n, 1 + IC[u]]) for u in unknowns])
            b.append((-int(S[n, 0])) % p)
    Mt = nmod_mat(len(A), len(unknowns) + 1, [v for r, bb in zip(A, b) for v in r + [bb]], p)
    Rr = Mt.rref()[0]
    rk = nmod_mat(len(A), len(unknowns), [v for r in A for v in r], p).rank()
    assert rk == len(unknowns), 'constants not determined: rank %d' % rk
    sol = [int(Rr[i, len(unknowns)]) for i in range(len(unknowns))]
    out = dict(cvals)
    out.update(dict(zip(unknowns, sol)))
    return out, rk, len(A)


def analyse(R, base, cvals, label, extra_q=None):
    p, ii = R.p, R.ii
    t = time.time()
    G, C = build(R, base, cvals)
    J, vals, labels = rows_of(R, G, C)
    nz = [lab for v, lab in zip(vals, labels) if v]
    print('  %s: %d rows, %d unknowns; rows nonzero at the base point: %d %s'
          % (label, J.shape[0], NU, len(nz), nz[:6]), flush=True)
    Mt = nmod_mat(J.shape[0], NU, [int(v) for v in J.flatten()], p)
    rk = Mt.rank()
    X, nul = Mt.nullspace()
    ker = [[int(X[i, j]) for i in range(NU)] for j in range(nul)]
    proj = nmod_mat(len(ker), len(INIT), [v[i] for v in ker for i in INIT], p) if ker else None
    dproj = proj.rank() if ker else 0
    # flow, rotation, scaling as full vectors
    q, qb = base['q'], base['qb']
    flow = [0] * NU
    flow[0], flow[1], flow[2], flow[3] = (int(G['K0'][1, 0]), int(G['Kb0'][1, 0]), int(G['g0'][1, 0]), int(G['gb0'][1, 0]))
    for j in range(L):
        qn = q[j + 1] if j + 1 < L else extra_q[0]
        qbn = qb[j + 1] if j + 1 < L else extra_q[1]
        flow[IQ + j] = (j + 1) * qn % p
        flow[IQB + j] = (j + 1) * qbn % p
    rot = [0] * NU
    rot[0], rot[1], rot[2], rot[3] = ii * base['K0'] % p, -ii * base['Kb0'] % p, ii * base['g0'] % p, -ii * base['gb0'] % p
    for j in range(L):
        rot[IQ + j], rot[IQB + j] = 2 * ii * q[j] % p, -2 * ii * qb[j] % p
    WC = {'hF': 2, 'hFF': 2, 'omF': 0, 'omG': -1, 'hFFF': 2, 'lFF': 0, 'lFG': -1, 'lGG': -2}
    sca = [0] * NU
    sca[0], sca[1], sca[2], sca[3] = base['K0'], base['Kb0'], 2 * base['g0'] % p, 2 * base['gb0'] % p
    for j in range(L):
        sca[IQ + j], sca[IQB + j] = (1 + j) * q[j] % p, (1 + j) * qb[j] % p
    for c in CN:
        sca[IC[c]] = WC[c] * cvals[c] % p
    res = []
    for vec in (flow, rot, sca):
        r = J.dot(np.array(vec, dtype=object) % p) % p
        res.append(int(max(r)) if len(r) else 0)
    three = nmod_mat(3, len(INIT), [v[i] % p for v in (flow, rot, sca) for i in INIT], p)
    both = nmod_mat(len(ker) + 3, len(INIT), [v[i] % p for v in ker + [flow, rot, sca] for i in INIT], p)
    print('    rank %d, kernel dimension %d; kernel projected to the initial data: dimension %d;'
          ' flow, rotation, scaling: Jacobian residues %s, their rank %d, rank with the projected kernel %d  (%.0f s)'
          % (rk, nul, dproj, res, three.rank(), both.rank(), time.time() - t), flush=True)
    return dproj, three.rank(), both.rank(), res, len(nz)


def sqrt_mod(a, p):
    from sympy.ntheory.residue_ntheory import sqrt_mod as sm
    return sm(a % p, p)


def frac(x, p):
    f = Fraction(x)
    return f.numerator * pow(f.denominator, -1, p) % p


def pstar_point(p):
    d = json.load(open('swarm/M132/lane/exact_point.json'))
    s = sqrt_mod(d['D'], p)
    if not s:
        return None
    ii = sqrt_mod(p - 1, p)
    for rt in (s, (-s) % p):
        val = lambda nm: (frac(d['coords'][nm][0], p) + frac(d['coords'][nm][1], p) * rt) % p  # noqa: E731
        gam = sqrt_mod(val('gam*gam'), p)
        if not gam:
            continue
        bet = val('gam*bet') * pow(gam, -1, p) % p
        assert bet * bet % p == val('bet*bet')
        if bet == 0:
            return None
        rho = val('rho')
        cvals = {c: val(c) for c in ('hF', 'hFF', 'omF', 'lFF', 'lGG')}
        cvals.update(omG=0, lFG=0, hFFF=0)
        init = dict(K0=1, Kb0=1, g0=ii * gam % p, gb0=-ii * gam % p, q=[ii * bet % p, rho], qb=[-ii * bet % p, rho])
        return ii, init, cvals, 'sqrt(D) = %d, gam = %d' % (rt, gam)
    return None


def killing_point(p):
    ii = sqrt_mod(p - 1, p)
    kp = dict(zip(['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG'],
                  [frac(v, p) for v in ('-4/5', '-616/125', '3/10', '-1/5', '-11241/700', '2/5', '1/2')]))
    kp['hFFF'] = 0
    q = (1 + 2 * ii) * pow(10, -1, p) % p
    qb = (1 - 2 * ii) * pow(10, -1, p) % p
    init = dict(K0=1, Kb0=1, g0=(ii + 2 * q) % p, gb0=(-ii + 2 * qb) % p, q=[q, 2 * ii * q % p], qb=[qb, -2 * ii * qb % p])
    return ii, init, kp, 'X64 Killing point'


def run(R, init, cvals, label, solve_level4):
    base, minors = solve_series(R, init, cvals)
    # one more order for the flow vector
    if solve_level4:
        cvals, rk4, n4 = solve_consts(R, base, cvals, ['hFFF', 'lFF', 'lFG', 'lGG'], ['w11', 'e03', 'e03b', 'e12', 'e12b'])
        base, minors = solve_series(R, init, cvals)
        print('  level-4 constants solved from w11, e03, e12 and conjugates (%d rows, rank %d)' % (n4, rk4))
    else:
        cvals, rk4, n4 = solve_consts(R, base, cvals, ['hFFF'], ['e03'])
        print('  hFFF solved from e03 (%d rows, rank %d): %d' % (n4, rk4, cvals['hFFF']))
    print('  series solved to order %d; 2x2 minors all units: %s' % (M, all(minors)))
    return base, cvals


if __name__ == '__main__':
    print('%s, M = %d (q_j for j <= %d), primes %s' % (WHAT, M, M, PRIMES))
    for p in PRIMES:
        if WHAT == 'pstar':
            pt = pstar_point(p)
        elif WHAT == 'killing':
            pt = killing_point(p)
        else:
            raise SystemExit('use conic_jet126.py for the conic')
        if pt is None:
            print('p = %d: no usable point' % p)
            continue
        ii, init, cvals, lab = pt
        R = Ring(p, ii)
        print('p = %d, i = %d, %s' % (p, ii, lab), flush=True)
        base, cvals = run(R, init, cvals, lab, solve_level4=False)
        # extra order for the flow vector: solve with M + 1
        globals()['L'] += 1
        globals()['NU'] = 4 + 2 * L + 8
        globals()['IQB'] = 4 + L
        globals()['IC'] = {c: 4 + 2 * L + i for i, c in enumerate(CN)}
        b2, _ = solve_series(R, init, cvals)
        extra = (b2['q'][L - 1], b2['qb'][L - 1])
        assert b2['q'][:L - 1] == base['q'] and b2['qb'][:L - 1] == base['qb']
        globals()['L'] -= 1
        globals()['NU'] = 4 + 2 * L + 8
        globals()['IQB'] = 4 + L
        globals()['IC'] = {c: 4 + 2 * L + i for i, c in enumerate(CN)}
        globals()['INIT'] = [0, 1, 2, 3, IQ, IQB, IQ + 1, IQB + 1, IQ + 2, IQB + 2] + [IC[c] for c in CN]
        out = analyse(R, base, cvals, 'p = %d' % p, extra_q=extra)
        print('  RESULT p = %d: projected kernel dimension %d (flow/rotation/scaling rank %d, combined %d), '
              'rows nonzero %d' % (p, out[0], out[1], out[2], out[4]), flush=True)
    print('time %.0f s' % (time.time() - T0))
