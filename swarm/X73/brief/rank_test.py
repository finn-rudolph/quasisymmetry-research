"""X73 brief writer, first test: do the level-5 conditions make the orbits of M126's level-<=4 flow algebraic?

Structure tested. Along a solution of levels <= 4 (an integral curve of X on W = {(K, g, Q, Q', J)}, X64's export
r4_exact.json, along which Xi_4 = h_FFF), the level-5 conditions are linear in the five new constants
(m_FFF, m_FFG, m_FGG, m_GGG, h_FFFF). Pointwise, the W-equation [W - w]_3 has two components (zeta zb^2, zeta^2 zb;
complex conjugates on real data) that contain only the four m's. With their first s-derivatives they give a 4x4
linear system, so (where it is invertible) m = M(x) is a rational function on W, and "the W-equation holds along the
orbit with constant m" is equivalent to "M is constant along the orbit". One H-component (zeta^2 zb^2) gives
h_FFFF = Xi_5(x) likewise. So every solution of levels <= 5 lies in a level set of the seven functions
  Phi = (W, Xi_4, M_1, M_2, M_3, M_4, Xi_5)
on W (9 dimensions; the frame rotation U(1) acts and leaves all seven invariant). If d Phi has rank 7 at a point of
the orbit, the level set is 2-dimensional there (U(1) x a curve), so the orbit mod U(1) is an algebraic curve.

This script computes d Phi exactly mod p at random complex points x (all 9 coordinates and the 7 level-<=4
constants random in F_p; complexified: barred variables independent), by Taylor integration of X over the ring
F_p[e_1..e_9]/(e_i e_j) (value + 9 partial derivatives), then evaluates the level-5 residuals of M132's first
referee's engine (res_L45.json, from export_L5.py) along the orbit to order s^2.

Controls printed:
  (C1) the level-4 residuals (w11, e03, e12 and conjugates) vanish at s = 0 with h_FFF := Xi_4(x), value and all 9
       partial derivatives (an identity on W: X64's flow and Xi_4 against the engine's polynomials);
  (C2) every component of Phi is U(1)-invariant: d Phi . v_U = 0, v_U the frame-rotation generator;
  (C3) d W . X(x) = 0.
Usage: swarm/sw run X73 swarm/X73/brief/rank_test.py [npoints] [seed]
"""
import json
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

p = 67108837            # prime, = 1 mod 4, < 2^26 (int64 sums below stay < 2^63); reset by main() for P*


def sqrt_m1(p):
    for a in range(2, 1000):
        r = pow(a, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


IU = sqrt_m1(p)


def set_prime(q):
    global p, IU
    p, IU = q, sqrt_m1(q)
STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
NV = len(STATE)
DIM = NV + 1             # value + 9 partials
CONSTS4 = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
NEW_W = ['mFFF', 'mFFG', 'mFGG', 'mGGG']
NEW = ['hFFFF'] + NEW_W


def modq(fr):
    fr = Fraction(fr)
    return fr.numerator * pow(fr.denominator, -1, p) % p


# ---------------- series over R = F_p[e]/(e^2), e in 9 directions: arrays (T+1, DIM)
def smul(A, B, T):
    C = np.zeros((T + 1, DIM), dtype=np.int64)
    for n in range(T + 1):
        v = 0
        d = np.zeros(NV, dtype=np.int64)
        for k in range(n + 1):
            a, b = A[k], B[n - k]
            v += int(a[0]) * int(b[0])
            d += (a[0] * b[1:]) % p + (a[1:] * b[0]) % p
        C[n, 0] = v % p
        C[n, 1:] = d % p
    return C


def rinv(a):
    i0 = pow(int(a[0]), -1, p)
    out = np.zeros(DIM, dtype=np.int64)
    out[0] = i0
    out[1:] = (-(a[1:] * i0 % p) * i0) % p
    return out


def rmul(a, b):
    out = np.zeros(DIM, dtype=np.int64)
    out[0] = int(a[0]) * int(b[0]) % p
    out[1:] = ((a[0] * b[1:]) % p + (a[1:] * b[0]) % p) % p
    return out


def sinv(A, T):
    B = np.zeros((T + 1, DIM), dtype=np.int64)
    B[0] = rinv(A[0])
    for n in range(1, T + 1):
        acc = np.zeros(DIM, dtype=np.int64)
        for k in range(1, n + 1):
            acc = (acc + rmul(A[k], B[n - k])) % p
        B[n] = (-rmul(B[0], acc)) % p
    return B


def trunc(A, T):
    out = np.zeros((T + 1, DIM), dtype=np.int64)
    m = min(T + 1, A.shape[0])
    out[:m] = A[:m]
    return out


# ---------------- polynomials: list of (coef mod p, ((var, e), ...)); 'I' folded into the coefficient
def parse(terms, scalars):
    """scalars: name -> int mod p (folded into coefficients)"""
    out = {}
    for num, den, mono in terms:
        c = num * pow(den, -1, p) % p
        rest = []
        for v, e in mono:
            if v == 'I':
                c = c * pow(IU, e, p) % p
            elif v in scalars:
                c = c * pow(scalars[v], e, p) % p
            else:
                rest.append((v, e))
        key = tuple(sorted(rest))
        out[key] = (out.get(key, 0) + c) % p
    return [(c, m) for m, c in out.items() if c]


def split_linear(poly, unknowns):
    """poly linear in unknowns -> {None: rest, u: coefficient poly}"""
    parts = {None: []}
    for u in unknowns:
        parts[u] = []
    for c, m in poly:
        us = [(v, e) for v, e in m if v in unknowns]
        if not us:
            parts[None].append((c, m))
        else:
            assert len(us) == 1 and us[0][1] == 1, ('not linear', m)
            parts[us[0][0]].append((c, tuple((v, e) for v, e in m if v not in unknowns)))
    return parts


def peval(poly, env, T, cache):
    tot = np.zeros((T + 1, DIM), dtype=np.int64)
    for c, m in poly:
        t = None
        for v, e in m:
            key = (v, e)
            if key not in cache:
                base = env[v]
                pw = base
                for _ in range(e - 1):
                    pw = smul(pw, base, T)
                cache[key] = pw
            t = cache[key] if t is None else smul(t, cache[key], T)
        if t is None:
            tot[0, 0] = (tot[0, 0] + c) % p
        else:
            tot = (tot + (t * c) % p) % p
    return tot


# ---------------- the flow X (X64's export) and its Taylor integration
DATA = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
RES = json.loads((HERE / 'res_L45.json').read_text())


def orbit(x0, consts, N):
    """Taylor series to order N of the state along X through x0 (ordinary coefficients), over R."""
    sc = dict(consts)
    Q2p, Qb2p, Im3p = (parse(DATA[k], sc) for k in ('Q2', 'Qb2', 'ImQQ3'))
    hF = consts['hF']
    Y = {}
    for i, v in enumerate(STATE):
        A = np.zeros((N + 1, DIM), dtype=np.int64)
        A[0, 0] = x0[i] % p
        A[0, 1 + i] = 1
        Y[v] = A
    half_i = (-IU * pow(2, -1, p)) % p          # 1/(2i) = -i/2
    for n in range(N):
        T = n
        env = {v: trunc(Y[v], T) for v in STATE}
        env['u0'] = sinv(env['K0'], T)
        env['ub0'] = sinv(env['Kb0'], T)
        env['q0'] = sinv(env['Q0'], T)
        env['qb0'] = sinv(env['Qb0'], T)
        cache = {}
        Q2 = peval(Q2p, env, T, cache)
        Qb2 = peval(Qb2p, env, T, cache)
        Im3 = peval(Im3p, env, T, cache)
        K, Kb, g, gb, Q, Qb, Q1, Qb1 = (env[v] for v in STATE[:8])
        rhs = {
            'K0': (g - 2 * smul(Kb, Q, T)) % p,
            'Kb0': (gb - 2 * smul(K, Qb, T)) % p,
            'g0': (hF * K - 2 * smul(gb, Q, T)) % p,
            'gb0': (hF * Kb - 2 * smul(g, Qb, T)) % p,
            'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2, 'Qb1': Qb2,
            'J': ((smul(Q2, Qb1, T) - smul(Qb2, Q1, T)) % p * half_i + Im3) % p,
        }
        inv = pow(n + 1, -1, p)
        for v in STATE:
            Y[v][n + 1] = rhs[v][n] * inv % p
    return Y


def deriv_series(A, j, T):
    """series of the j-th derivative, to order T (needs A to order T + j)"""
    out = np.zeros((T + 1, DIM), dtype=np.int64)
    for n in range(T + 1):
        f = 1
        for k in range(n + 1, n + j + 1):
            f = f * k % p
        out[n] = A[n + j] * f % p
    return out


# ---------------- linear algebra mod p
def rank_mod(M):
    M = [list(map(int, r)) for r in M]
    rk, cols = 0, len(M[0]) if M else 0
    for c in range(cols):
        piv = next((r for r in range(rk, len(M)) if M[r][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], -1, p)
        M[rk] = [x * iv % p for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] % p:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def solve_mod(A, b):
    """A square invertible mod p (lists), b list -> x"""
    n = len(A)
    M = [list(map(int, A[i])) + [int(b[i])] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] % p)
        M[c], M[piv] = M[piv], M[c]
        iv = pow(M[c][c], -1, p)
        M[c] = [x * iv % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] % p:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def run_point(rng, N=9, T=2, verbose=True, given=None):
    if given is None:
        x0 = [rng.randrange(1, p) for _ in range(NV)]
        consts = {c: rng.randrange(p) for c in CONSTS4}
    else:
        x0, consts = given
    t0 = time.time()
    Y = orbit(x0, consts, N)
    t1 = time.time()
    # Xi_4 and W at s = 0 as R-elements
    env0 = {v: trunc(Y[v], 0) for v in STATE}
    env0['u0'] = sinv(env0['K0'], 0)
    env0['ub0'] = sinv(env0['Kb0'], 0)
    env0['q0'] = sinv(env0['Q0'], 0)
    env0['qb0'] = sinv(env0['Qb0'], 0)
    Xi = peval(parse(DATA['Xi'], consts), env0, 0, {})[0]
    Wv = ((-2 * IU) % p * ((smul(env0['Kb0'], env0['g0'], 0) - smul(env0['K0'], env0['gb0'], 0)) % p))[0] % p
    # jets for the residuals, to order T in s
    env = {'K0': trunc(Y['K0'], T), 'Kb0': trunc(Y['Kb0'], T), 'g0': trunc(Y['g0'], T), 'gb0': trunc(Y['gb0'], T)}
    env['u0'] = sinv(env['K0'], T)
    env['ub0'] = sinv(env['Kb0'], T)
    for j in range(7):
        env['Q%d' % j] = deriv_series(Y['Q0'], j, T)
        env['Qb%d' % j] = deriv_series(Y['Qb0'], j, T)
    hfff = np.zeros((T + 1, DIM), dtype=np.int64)
    hfff[0] = Xi
    env['hFFF'] = hfff
    cache = {}
    # (C1) level-4 residuals at s = 0
    c1 = {}
    for k in ('L4_W11', 'L4_H03', 'L4_H12', 'L4_H21', 'L4_H30'):
        r = peval(parse(RES[k], consts), env, T, cache)
        c1[k] = (int(np.count_nonzero(r[0])), int(np.count_nonzero(r[1])))
    # level 5
    R5 = {}
    for k in ('L5_W12', 'L5_W21', 'L5_H04', 'L5_H13', 'L5_H22', 'L5_H31', 'L5_H40'):
        parts = split_linear(parse(RES[k], consts), NEW)
        R5[k] = {u: peval(parts[u], env, T, cache) for u in parts}
    t2 = time.time()
    hfff_in_W = any(np.count_nonzero(R5[k]['hFFFF']) for k in ('L5_W12', 'L5_W21'))
    # pointwise ranks (values only) of the level-5 system: s^0 rows, then s^0 + s^1 rows
    rows0 = [[int(R5[k][u][0, 0]) for u in NEW] + [int(R5[k][None][0, 0])] for k in R5]
    rows1 = rows0 + [[int(R5[k][u][1, 0]) for u in NEW] + [int(R5[k][None][1, 0])] for k in R5]
    rows2 = rows1 + [[int(R5[k][u][2, 0]) for u in NEW] + [int(R5[k][None][2, 0])] for k in R5]
    rk = lambda rows: (rank_mod([r[:-1] for r in rows]), rank_mod(rows))
    # M(x): rows W12, W21 at s^0 and s^1 (4 x 4 in the m's), over R
    wrows = [('L5_W12', 0), ('L5_W21', 0), ('L5_W12', 1), ('L5_W21', 1)]
    A = [[R5[k][u][o] for u in NEW_W] for k, o in wrows]          # R-elements
    b = [(-R5[k][None][o]) % p for k, o in wrows]
    A0 = [[int(a[0]) for a in row] for row in A]
    det_ok = rank_mod(A0) == 4
    m0 = solve_mod(A0, [int(x[0]) for x in b])
    dm = []
    for i in range(NV):
        rhs = [(int(b[r][1 + i]) - sum(int(A[r][c][1 + i]) * m0[c] for c in range(4))) % p for r in range(4)]
        dm.append(solve_mod(A0, rhs))
    M = [np.array([m0[c]] + [dm[i][c] for i in range(NV)], dtype=np.int64) for c in range(4)]
    # Xi_5 from H22 at s^0: c_h hFFFF + sum m_a coef_a + rest = 0
    H = R5['L5_H22']
    acc = H[None][0].copy()
    for c, u in enumerate(NEW_W):
        acc = (acc + rmul(H[u][0], M[c])) % p
    ch = H['hFFFF'][0]
    xi5 = (-rmul(acc, rinv(ch))) % p if ch[0] % p else None
    # variant: all five constants from the pointwise (s^0) system alone, 5 independent rows chosen greedily
    keys = list(R5)
    sel = []
    for k in keys:
        trial = sel + [k]
        if rank_mod([[int(R5[q][u][0, 0]) for u in NEW] for q in trial]) == len(trial):
            sel = trial
        if len(sel) == 5:
            break
    Mh = None
    if len(sel) == 5:
        A5 = [[R5[k][u][0] for u in NEW] for k in sel]
        b5 = [(-R5[k][None][0]) % p for k in sel]
        A50 = [[int(a[0]) for a in row] for row in A5]
        h0 = solve_mod(A50, [int(x[0]) for x in b5])
        dh = []
        for i in range(NV):
            rhs = [(int(b5[r][1 + i]) - sum(int(A5[r][c][1 + i]) * h0[c] for c in range(5))) % p for r in range(5)]
            dh.append(solve_mod(A50, rhs))
        Mh = [np.array([h0[c]] + [dh[i][c] for i in range(NV)], dtype=np.int64) for c in range(5)]
    # Jacobian
    funcs = [('W', Wv), ('Xi4', Xi)] + [('M%d' % (c + 1), M[c]) for c in range(4)] + [('Xi5', xi5)]
    Jrows = [[int(f[1 + i]) for i in range(NV)] for _, f in funcs]
    # U(1) generator and X(x0)
    xv = dict(zip(STATE, x0))
    vU = [IU * xv['K0'], -IU * xv['Kb0'], IU * xv['g0'], -IU * xv['gb0'], 2 * IU * xv['Q0'], -2 * IU * xv['Qb0'],
          2 * IU * xv['Q1'], -2 * IU * xv['Qb1'], 0]
    vX = [int(Y[v][1, 0]) for v in STATE]
    dot = lambda r, v: sum(a * b_ for a, b_ in zip(r, v)) % p
    u1 = [dot(r, vU) for r in Jrows]
    out = {
        'time_orbit_s': round(t1 - t0, 1), 'time_res_s': round(t2 - t1, 1),
        'C1_level4_nonzero_entries_(s0,s1)': c1,
        'hFFFF_in_W_eq': hfff_in_W,
        'level5_pointwise_rank_s0_(A,aug)': rk(rows0), 'rank_s0s1': rk(rows1), 'rank_s0s1s2': rk(rows2),
        'M_system_invertible': det_ok,
        'C2_U1_invariance_dPhi.vU': u1,
        'C3_dW.X': dot(Jrows[0], vX),
        'rank_W_Xi4': rank_mod(Jrows[:2]), 'rank_W_Xi4_M': rank_mod(Jrows[:6]), 'rank_all7': rank_mod(Jrows),
        'pointwise_rows_used': sel,
        'rank_W_Xi4_Mhat5': rank_mod(Jrows[:2] + [[int(f[1 + i]) for i in range(NV)] for f in Mh]) if Mh else None,
        'Mhat_U1': [dot([int(f[1 + i]) for i in range(NV)], vU) for f in Mh] if Mh else None,
        'M_vs_Mhat_equal_values': [int(M[c][0]) == int(Mh[1 + c][0]) for c in range(4)] if Mh else None,
    }
    if verbose:
        print(json.dumps(out), flush=True)
    return out


def pstar(seed_primes=200):
    """P* (M132 Theorem A) reduced mod a prime p = 1 mod 4 where gam^2 is a square: state in the k = 1 chart
    (K = Kb = 1, g = i gam, gb = -i gam, Q = i bet, Qb = -i bet, Q1 = Qb1 = rho, J = 0), omG = lFG = 0."""
    from sympy import prevprime, sqrt_mod
    ex = json.loads((ROOT / 'swarm/M132/lane/exact_point.json').read_text())
    D = ex['D']
    q = 2 ** 26
    for _ in range(seed_primes):
        q = prevprime(q)
        if q % 4 != 1:
            continue
        r = sqrt_mod(D % q, q)
        if r is None:
            continue
        val = lambda k: (modq_p(ex['coords'][k][0], q) + modq_p(ex['coords'][k][1], q) * r) % q
        g2 = val('gam*gam')
        gm = sqrt_mod(g2, q)
        if gm is None or gm == 0:
            continue
        set_prime(q)
        bet = val('gam*bet') * pow(gm, -1, q) % q
        assert bet * bet % q == val('bet*bet')
        x0 = [1, 1, IU * gm % q, -IU * gm % q, IU * bet % q, -IU * bet % q, val('rho'), val('rho'), 0]
        consts = {k: val(k) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')}
        consts.update(omG=0, lFG=0)
        return q, x0, consts
    raise ValueError('no prime found')


def modq_p(fr, q):
    fr = Fraction(fr)
    return fr.numerator * pow(fr.denominator, -1, q) % q


def pstar_orbit_point(q, x0, consts, x):
    """the point Phi(x) of P*'s orbit mod U(1) (M132 result.md, Theorem A): K = Kb = 1, g = u = x + i y, gb = ub,
    Q = q = (u - i w)/2, Qb = (ub + i w)/2, Q1 = i w u + w^2 + (C - x^2)/2, Qb1 = conj form, J = j(x) solved from
    Q2(Phi(x)) = 2 i w q1 + (i w - x)(C - x^2) (Q2 is affine in J)."""
    gm = x0[2] * pow(IU, -1, q) % q
    bet = x0[4] * pow(IU, -1, q) % q
    y, w = gm, (gm - 2 * bet) % q
    C = (consts['hF'] - y * y + 2 * w * y) % q
    u, ub = (x + IU * y) % q, (x - IU * y) % q
    qq, qb = (u - IU * w) * pow(2, -1, q) % q, (ub + IU * w) * pow(2, -1, q) % q
    q1 = (IU * w * u + w * w + (C - x * x) * pow(2, -1, q)) % q
    qb1 = (-IU * w * ub + w * w + (C - x * x) * pow(2, -1, q)) % q
    st = [1, 1, u, ub, qq, qb, q1, qb1, 0]
    Q2p = parse(DATA['Q2'], consts)

    def q2at(J):
        env = {}
        for i, v in enumerate(STATE):
            A = np.zeros((1, DIM), dtype=np.int64)
            A[0, 0] = (J if v == 'J' else st[i]) % q
            env[v] = A
        for a, b_ in (('u0', 'K0'), ('ub0', 'Kb0'), ('q0', 'Q0'), ('qb0', 'Qb0')):
            env[a] = sinv(env[b_], 0)
        return int(peval(Q2p, env, 0, {})[0, 0])
    a0, a1 = q2at(0), q2at(1)
    target = (2 * IU * w * q1 + (IU * w - x) * (C - x * x)) % q
    J = (target - a0) * pow((a1 - a0) % q, -1, q) % q
    st[8] = J
    return st


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'fix':
        # random points of the symmetric fixed set (k = 1 chart; M128/M132's Fix), symmetric constants
        rng = random.Random(11)
        for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2):
            gm, bt, rho = (rng.randrange(1, p) for _ in range(3))
            x0 = [1, 1, IU * gm % p, -IU * gm % p, IU * bt % p, -IU * bt % p, rho, rho, 0]
            consts = {c: rng.randrange(p) for c in CONSTS4}
            consts.update(omG=0, lFG=0)
            print('random Fix point', flush=True)
            run_point(None, given=(x0, consts))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == 'pstar_orbit':
        q, x0, consts = pstar()
        assert pstar_orbit_point(q, x0, consts, 0) == x0, 'Phi(0) != P*'
        rng = random.Random(5)
        for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2):
            x = rng.randrange(1, q)
            print('P* orbit point Phi(x), x = %d, mod p = %d' % (x, q), flush=True)
            run_point(None, given=(pstar_orbit_point(q, x0, consts, x), consts))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == 'pstar':
        q, x0, consts = pstar()
        print('P* mod p = %d (i = %d)' % (q, IU), flush=True)
        run_point(None, given=(x0, consts))
        sys.exit(0)
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(seed)
    print('p = %d, i = %d; %d random complex points, seed %d' % (p, IU, npts, seed), flush=True)
    for _ in range(npts):
        run_point(rng)
