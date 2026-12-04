"""M140 referee: check the lane's Z_J points from the level-4/5 rows themselves, not from Phi.

Independent of the lane's code and of its construction of Phi: no Xi_4 polynomial, no cubic recovery (W12, W21 and
their frozen derivatives), no L from H22. Only the accepted inputs are used: X64's field X (Q2, Qb2, ImQQ3 of
r4_exact.json [6ef55225]) and the exported level-4 and level-5 rows (res_L45.json [c0286807], confirmed from the
definitions by X73's referee).

At a point p (state and the seven lower constants):
  1. the orbit of X through p as a Taylor series in s (own recursion, mpmath, 60 digits);
  2. the 12 rows L4_W11, L4_H03..H30, L5_W12, L5_W21, L5_H04..H40 along the orbit (Q_j = j-th s-derivative of Q),
     each affine in c = (hFFF, mFFF, mFFG, mFGG, mGGG, hFFFF);
  3. c* from the rows at s^0 (least squares; the 12 x 6 coefficient matrix has rank 6 on the guard), with the
     consistency residual (X73's compatibility lemma);
  4. the rows with c frozen at c* along the orbit. Levels <= 5 hold along the orbit to order J, i.e. Phi(x(s)) =
     Phi(p) + O(s^(J+1)), iff [s^j] rows = 0 for 1 <= j <= J (rank 6 at p). So a point of Z'_J has scaled row
     coefficients ~ its accuracy for j <= J and O(1) at j = J + 1.
Also: Dk, D^2 k (k = K Kb), Da (a = g/K), and the identity J = Im(conj(Q) Q'') along the orbit.

Usage: indep_rows_check.py   (runs the lane's certified and refined points and two random controls)
"""
import json
import sys
import time
from math import factorial
from pathlib import Path

import mpmath as mp

mp.mp.dps = 60
ROOT = Path(__file__).resolve().parents[3]
X = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
R = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
UNK = ['hFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG', 'hFFFF']
CONST = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
ROWS = list(R.keys())


def smul(a, b):
    T = len(a) - 1
    return [mp.fsum(a[i] * b[n - i] for i in range(n + 1)) for n in range(T + 1)]


def sinv(a):
    T = len(a) - 1
    b = [1 / a[0]]
    for n in range(1, T + 1):
        b.append(-b[0] * mp.fsum(a[k] * b[n - k] for k in range(1, n + 1)))
    return b


def const_series(x, T):
    return [mp.mpc(x)] + [mp.mpc(0)] * T


def eval_poly(terms, env, T, split=(), with_abs=False):
    """terms (num, den, [(var, e)]) -> {None or unknown: series to order T}; variables in split appear linearly."""
    powers = {}

    def pw(v, e):
        key = (v, e)
        if key not in powers:
            if e == 1:
                powers[key] = [env[v][n] for n in range(T + 1)]
            else:
                powers[key] = smul(pw(v, e - 1), pw(v, 1))
        return powers[key]

    out = {}
    absout = {}
    for num, den, mono in terms:
        c = mp.mpc(mp.mpf(num) / den)
        ser = None
        key = None
        for v, e in mono:
            if v == 'I':
                c *= mp.mpc(0, 1) ** e
                continue
            if v in split:
                assert e == 1 and key is None
                key = v
                continue
            p = pw(v, e)
            ser = p if ser is None else smul(ser, p)
        if ser is None:
            ser = const_series(1, T)
        acc = out.setdefault(key, [mp.mpc(0)] * (T + 1))
        aacc = absout.setdefault(key, [mp.mpf(0)] * (T + 1))
        for n in range(T + 1):
            t = c * ser[n]
            acc[n] += t
            aacc[n] += abs(t)
    if with_abs:
        return out, absout
    return out


def orbit(state, consts, N):
    """Taylor coefficients to order N of K, Kb, g, gb, Q, Qb, Q1, Qb1, J along X."""
    names = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
    Y = {v: [mp.mpc(state[v])] for v in names}
    hF = mp.mpc(consts['hF'])
    for n in range(N):
        env = {v: Y[v][:n + 1] for v in names}
        env['u0'], env['ub0'] = sinv(env['K0']), sinv(env['Kb0'])
        env['q0'], env['qb0'] = sinv(env['Q0']), sinv(env['Qb0'])
        for c in CONST:
            env[c] = const_series(consts[c], n)
        Q2 = eval_poly(X['Q2'], env, n)[None]
        Qb2 = eval_poly(X['Qb2'], env, n)[None]
        Im3 = eval_poly(X['ImQQ3'], env, n)[None]
        K, Kb, g, gb, Q, Qb, Q1, Qb1 = (env[v] for v in names[:8])
        m = lambda a, b: smul(a, b)
        rhs = {'K0': [x - 2 * y for x, y in zip(g, m(Kb, Q))],
               'Kb0': [x - 2 * y for x, y in zip(gb, m(K, Qb))],
               'g0': [hF * x - 2 * y for x, y in zip(K, m(gb, Q))],
               'gb0': [hF * x - 2 * y for x, y in zip(Kb, m(g, Qb))],
               'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2, 'Qb1': Qb2,
               'J': [(x - y) / mp.mpc(0, 2) + z for x, y, z in zip(m(Q2, Qb1), m(Qb2, Q1), Im3)]}
        for v in names:
            Y[v].append(rhs[v][n] / (n + 1))
    return Y


def deriv(a, j, T):
    return [a[n + j] * mp.mpf(factorial(n + j)) / factorial(n) for n in range(T + 1)]


def check(state, consts, T, label):
    t0 = time.time()
    N = T + 7
    Y = orbit(state, consts, N)
    env = {v: Y[v][:T + 1] for v in ('K0', 'Kb0', 'g0', 'gb0')}
    env['u0'], env['ub0'] = sinv(env['K0']), sinv(env['Kb0'])
    for j in range(7):
        env['Q%d' % j] = deriv(Y['Q0'], j, T)
        env['Qb%d' % j] = deriv(Y['Qb0'], j, T)
    for c in CONST:
        env[c] = const_series(consts[c], T)
    # J = Im(conj(Q) Q'') = (Qb Q2 - Q Qb2) / (2i), against the flow's J
    Jdef = [(x - y) / mp.mpc(0, 2) for x, y in zip(smul(env['Qb0'], env['Q2']), smul(env['Q0'], env['Qb2']))]
    Jerr = max(abs(x - y) for x, y in zip(Jdef, Y['J'][:T + 1])) / max(abs(x) for x in Jdef)
    parts, absparts = {}, {}
    for r in ROWS:
        parts[r], absparts[r] = eval_poly(R[r], env, T, UNK, with_abs=True)
    # c* at s^0
    A = mp.matrix(len(ROWS), len(UNK))
    b = mp.matrix(len(ROWS), 1)
    for i, r in enumerate(ROWS):
        for k, u in enumerate(UNK):
            A[i, k] = parts[r].get(u, [0] * (T + 1))[0]
        b[i] = -parts[r].get(None, [0] * (T + 1))[0]
    AH = A.H
    cstar = mp.lu_solve(AH * A, AH * b)
    sv = mp.svd_c(A, compute_uv=False)
    svs = sorted([abs(x) for x in sv], reverse=True)
    out = {'label': label, 'cstar': [complex(x) for x in cstar], 'sv_max': float(svs[0]), 'sv_min': float(svs[-1])}
    # frozen rows: scaled coefficient per order
    per_order = []
    for n in range(T + 1):
        worst = mp.mpf(0)
        for r in ROWS:
            p = parts[r]
            terms = [p.get(None, [0] * (T + 1))[n]] + [p.get(u, [0] * (T + 1))[n] * cstar[k] for k, u in enumerate(UNK)]
            tot = mp.fsum(terms)
            pa = absparts[r]
            # scale: the sum of the absolute values of the monomial contributions (c frozen at c*)
            scale = pa.get(None, [0] * (T + 1))[n] + mp.fsum(pa.get(u, [0] * (T + 1))[n] * abs(cstar[k])
                                                            for k, u in enumerate(UNK))
            if scale > 0:
                worst = max(worst, abs(tot) / scale)
        per_order.append(worst)
    k = smul(Y['K0'][:4], Y['Kb0'][:4])
    a = smul(Y['g0'][:3], sinv(Y['K0'][:3]))
    out.update(dict(Dk=complex(k[1]), D2k=complex(2 * k[2]), D3k=complex(6 * k[3]), absDa=float(abs(a[1])),
                    absQ=float(abs(Y['Q0'][0])), Jerr=float(Jerr),
                    scaled_rows=[float(x) for x in per_order], seconds=round(time.time() - t0, 1)))
    return out


def real_point(z, w0=6):
    """the lane's real chart: z = (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, log(-hF), hFF, omF, omG, lFF, lFG,
    lGG); frame K = Kb = kappa, Im g = w0 / (4 kappa)."""
    z = [mp.mpf(v) for v in z]
    kap = mp.exp(z[0])
    g = mp.mpc(z[1], w0 / (4 * kap))
    Q = mp.mpc(z[2], z[3])
    Q1 = mp.mpc(z[4], z[5])
    state = dict(K0=kap, Kb0=kap, g0=g, gb0=mp.conj(g), Q0=Q, Qb0=mp.conj(Q), Q1=Q1, Qb1=mp.conj(Q1), J=z[6])
    consts = dict(zip(CONST, [-mp.exp(z[7])] + z[8:14]))
    return state, consts


SYMIDX = [0, 3, 4, 7, 8, 9, 11, 13]


def sym_point(y):
    z = ['0'] * 14
    for k, i in enumerate(SYMIDX):
        z[i] = y[k]
    return real_point(z)


def show(o, J):
    print('%s: |Da| %.4f |Q| %.4f  sv(A) %.2e .. %.2e  J-identity %.1e  (%.0f s)' % (
        o['label'], o['absDa'], o['absQ'], o['sv_max'], o['sv_min'], o['Jerr'], o['seconds']))
    print('   Dk %.2e  D2k %+.15f (imag %.1e)  D3k %+.6f' % (abs(o['Dk']), o['D2k'].real, o['D2k'].imag, o['D3k'].real))
    print('   c* = (hFFF, mFFF, mFFG, mFGG, mGGG, hFFFF) = ' + ', '.join('%.10g%+.1ei' % (c.real, c.imag) for c in o['cstar']))
    print('   scaled frozen rows by order s^0..s^%d: %s' % (len(o['scaled_rows']) - 1,
                                                          ' '.join('%.1e' % x for x in o['scaled_rows'])))
    zero = all(x < 1e-15 for x in o['scaled_rows'][:J + 1])
    print('   => levels <= 5 hold through order %d: %s; order %d: %.1e' % (
        J, 'YES' if zero else 'NO', J + 1, o['scaled_rows'][J + 1]), flush=True)
    return zero


if __name__ == '__main__':
    lane = ROOT / 'swarm/M140/lane/runs'
    T = 5
    results = []
    ok = True
    import random
    rng = random.Random(7)
    for t in range(2):
        z = [rng.gauss(0, 0.5) for _ in range(7)] + [rng.gauss(0, 0.5)] + [rng.gauss(0, 2) for _ in range(6)]
        st, cs = real_point(z)
        o = check(st, cs, T, 'control: random real point %d' % t)
        print('%s: scaled frozen rows by order: %s  (expected: s^0 ~ 0 (compatibility), s^1 not 0)' % (
            o['label'], ' '.join('%.1e' % x for x in o['scaled_rows'])), flush=True)
        ok &= o['scaled_rows'][0] < 1e-40 and o['scaled_rows'][1] > 1e-6
        results.append(o)
    for i, p in enumerate(json.load(open(lane / 'zj_seed1_mp_J3.json'))):
        st, cs = real_point(p['z'])
        o = check(st, cs, T, 'generic Z_3 point %d (zj_seed1_mp_J3.json)' % i)
        ok &= show(o, 3)
        results.append(o)
    for f in ('sym4_all_mp.json', 'sym4_new_mp.json'):
        for i, p in enumerate(json.load(open(lane / f))):
            st, cs = sym_point(p['y'])
            o = check(st, cs, T, 'symmetric Z_4 point %d (%s)' % (i, f))
            ok &= show(o, 4)
            results.append(o)
    json.dump(results, open(ROOT / 'swarm/M140/review/indep_rows_check.json', 'w'), indent=1, default=str)
    print('ALL AS CLAIMED' if ok else 'SOME CHECK FAILED')
    sys.exit(0 if ok else 1)
