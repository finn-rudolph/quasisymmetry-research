"""X75 brief writer, first test (part 2): Laurent solutions of M126's level-<=4 flow X at an alternative-2 pole, exact
mod p at random constants, and the polar parts of the level-4 and level-5 functions Phi = (Xi_4, M, L) along them.

Part 1 (alt2_kovalevskaya.py) gives the leading balance (Bishop gauge, gauge c = 1, free x0)
  K = 1/s, Kb = -4/s, g = x0/s, gb = -4 x0/s, Q = -1/(8 s), Qb = -2/s, Q1 = 1/(8 s^2), Qb1 = 2/s^2, J = o(1/s^4)
and the resonances -1, 0, 0, 1, 1, 2, 2, 3, 4 (constant-free).  Here, at random constants mod p:
  * the series is solved order by order; at each resonance the compatibility condition (no logarithmic term) is
    checked and the free coefficients are chosen at random;
  * along the resulting solution: w0 (must be constant: control), Xi_4 (X64's Xi), M (the four third derivatives of
    log w, recovered from L5_W12, L5_W21 and their s-derivatives, X73 fibers.md Lemma 1) and L (h_FFFF from L5_H22
    with M and h_FFF = Xi_4 substituted) as Laurent series in s; their valuations and first coefficients.
Modes (from the repository root):
  swarm/sw run X75 swarm/X75/brief/alt2_laurent.py [seed] [order]      generic expansion; stops at the first
                                                                       resonance with a logarithmic obstruction
  swarm/sw run X75 swarm/X75/brief/alt2_laurent.py probe [seed]        the order-2 obstruction at fixed constants for
                                                                       several x0 and order-1 free coefficients
  swarm/sw run X75 swarm/X75/brief/alt2_laurent.py logfree [seed] [N]  sequential repairs by earlier free coefficients
The log-free points with the Phi report: alt2_constprobe.py (O4 is repaired with l_FF there).
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
RES = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
p = 67108837


def sqrt_m1():
    for a in range(2, 1000):
        r = pow(a, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r


IU = sqrt_m1()
STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
PW = dict(K0=1, Kb0=1, g0=1, gb0=1, Q0=1, Qb0=1, Q1=2, Qb1=2, J=4)
INV = dict(u0='K0', ub0='Kb0', q0='Q0', qb0='Qb0')
CONSTS4 = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
NEW_W = ['mFFF', 'mFFG', 'mFGG', 'mGGG']


class L:
    """Laurent series mod p with absolute precision: sum c[i] s^(v+i), known for exponents < v + len(c)."""
    def __init__(self, v, c):
        self.v, self.c = v, [x % p for x in c]

    def prec(self):
        return self.v + len(self.c)

    def norm(self):
        k = 0
        while k < len(self.c) and self.c[k] == 0:
            k += 1
        if k == len(self.c):
            return L(self.prec(), [])
        return L(self.v + k, self.c[k:])

    def __add__(self, o):
        v = min(self.v, o.v)
        P = min(self.prec(), o.prec())
        c = [0] * max(P - v, 0)
        for s_ in (self, o):
            for i, x in enumerate(s_.c):
                j = s_.v + i - v
                if 0 <= j < len(c):
                    c[j] = (c[j] + x) % p
        return L(v, c).norm()

    def scale(self, a):
        return L(self.v, [x * a % p for x in self.c]).norm()

    def __mul__(self, o):
        a, b = self.norm(), o.norm()
        if not a.c or not b.c:
            P = min(a.v + b.prec(), b.v + a.prec()) if (a.c or b.c) else a.prec() + b.prec()
            return L(P, [])
        n = min(len(a.c), len(b.c))
        c = [0] * n
        for i in range(n):
            x = a.c[i]
            if x:
                for j in range(n - i):
                    c[i + j] += x * b.c[j]
        return L(a.v + b.v, [x % p for x in c])

    def inv(self):
        s_ = self.norm()
        assert s_.c, 'inverse of a series not known to be nonzero'
        n = len(s_.c)
        b = [0] * n
        b[0] = pow(s_.c[0], -1, p)
        for m in range(1, n):
            acc = 0
            for k in range(1, m + 1):
                acc += s_.c[k] * b[m - k]
            b[m] = (-acc * b[0]) % p
        return L(-s_.v, b)

    def deriv(self):
        return L(self.v - 1, [(self.v + i) * x for i, x in enumerate(self.c)]).norm()

    def coef(self, e):
        assert e < self.prec(), ('beyond precision', e, self.prec())
        i = e - self.v
        return self.c[i] if 0 <= i < len(self.c) else 0

    def lead(self, k=4):
        s_ = self.norm()
        return s_.v, s_.c[:k], s_.prec()


def parse(terms, scal):
    out = []
    for n, d, mono in terms:
        c = n * pow(d, -1, p) % p
        rest = []
        for v, e in mono:
            if v == 'I':
                c = c * pow(IU, e, p) % p
            elif v in scal:
                c = c * pow(scal[v], e, p) % p
            else:
                rest.append((v, e))
        out.append((c, tuple(rest)))
    return out


def evalpoly(poly, env, zero=None):
    tot = None
    cache = {}
    for c, mono in poly:
        t = None
        for v, e in mono:
            key = (v, e)
            if key not in cache:
                b = env[v]
                pw = b
                for _ in range(e - 1):
                    pw = pw * b
                cache[key] = pw
            t = cache[key] if t is None else t * cache[key]
        if t is None:
            t = L(0, [1] + [0] * 60)
        tot = t.scale(c) if tot is None else tot + t.scale(c)
    return tot


def solve_mod(A, b):
    n, m = len(A), len(A[0])
    M = [list(A[i]) + [b[i]] for i in range(n)]
    piv = []
    r = 0
    for c in range(m):
        k = next((i for i in range(r, n) if M[i][c] % p), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = pow(M[r][c], -1, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    consistent = all(M[i][m] % p == 0 for i in range(r, n))
    return r, consistent, M, piv


TRIES = 3


def obstruction_probe(seed, trials=4):
    """At fixed random constants, vary x0 and the free coefficients of order 1 and report the order-2 obstruction
    (the reduced right-hand side in the rows that the singular order-2 system cannot satisfy)."""
    rng = random.Random(seed)
    consts = {c: rng.randrange(1, p) for c in CONSTS4}
    rows = []
    for t in range(trials):
        x0 = rng.randrange(1, p)
        for u in range(trials):
            ob = expand(consts, x0, 2, random.Random(1000 * seed + 10 * t + u), stop_at_log=True, quiet=True)
            rows.append((t, u, ob))
            print('x0 trial', t, 'order-1 free trial', u, 'obstruction', ob, flush=True)
    return rows


def expand(consts, x0, N, rng, stop_at_log=True, quiet=False, choices=None, want_coef=False):
    """order-by-order solve; returns the obstruction list (reduced rhs of inconsistent rows) at the first
    incompatible order, or None"""
    inv = lambda a: pow(a, -1, p)
    lead = {'K0': 1, 'Kb0': -4, 'g0': x0, 'gb0': -4 * x0, 'Q0': -inv(8), 'Qb0': -2, 'Q1': inv(8), 'Qb1': 2, 'J': 0}
    coef = {v: [lead[v] % p] + [0] * N for v in STATE}
    Q2p, Qb2p, Im3p = (parse(DATA[k], consts) for k in ('Q2', 'Qb2', 'ImQQ3'))
    hF = consts['hF']
    half_i = (-IU * inv(2)) % p

    def residual(n):
        env = {v: L(-PW[v], coef[v][:n + 1]) for v in STATE}
        for iv, v in INV.items():
            env[iv] = env[v].inv()
        Q2 = evalpoly(Q2p, env)
        Qb2 = evalpoly(Qb2p, env)
        Im3 = evalpoly(Im3p, env)
        K, Kb, g, gb, Q, Qb, Q1, Qb1 = (env[v] for v in STATE[:8])
        rhs = {
            'K0': g + (Kb * Q).scale(-2), 'Kb0': gb + (K * Qb).scale(-2),
            'g0': K.scale(hF) + (gb * Q).scale(-2), 'gb0': Kb.scale(hF) + (g * Qb).scale(-2),
            'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2, 'Qb1': Qb2,
            'J': (Q2 * Qb1 + (Qb2 * Q1).scale(-1)).scale(half_i) + Im3,
        }
        return [((n - PW[v]) * coef[v][n] - rhs[v].coef(n - PW[v] - 1)) % p for v in STATE]

    assert all(x == 0 for x in residual(0))
    for n in range(1, N + 1):
        base = residual(n)
        cols = []
        for j, v in enumerate(STATE):
            coef[v][n] = 1
            rj = residual(n)
            coef[v][n] = 0
            cols.append([(a - b) % p for a, b in zip(rj, base)])
        A = [[cols[j][i] for j in range(9)] for i in range(9)]
        rk, ok, M, piv = solve_mod(A, [(-b) % p for b in base])
        if not ok:
            ob = [M[i][9] for i in range(rk, 9)]
            return (n, ob, coef) if want_coef else ob
        free = [j for j in range(9) if j not in piv]
        fv = {}
        for j in free:
            if choices is not None and (n, j) in choices:
                fv[j] = choices[(n, j)]
            else:
                fv[j] = rng.randrange(p)
                if choices is not None:
                    choices[(n, j)] = fv[j]
        sol = [0] * 9
        for j in free:
            sol[j] = fv[j]
        for r_, c in enumerate(piv):
            sol[c] = (M[r_][9] - sum(M[r_][j] * fv[j] for j in free)) % p
        for j, v in enumerate(STATE):
            coef[v][n] = sol[j]
    return (None, None, coef) if want_coef else None


def gf_roots(vals, xs):
    """roots in F_p of the polynomial interpolating (xs, vals)"""
    import sympy as sp
    t = sp.Symbol('t')
    # Lagrange interpolation mod p
    n = len(xs)
    coeffs = [0] * n
    for i in range(n):
        num = [1]
        den = 1
        for j in range(n):
            if j != i:
                num = [(a - xs[j] * b) % p for a, b in zip([0] + num, num + [0])]
                den = den * (xs[i] - xs[j]) % p
        f = vals[i] * pow(den, -1, p) % p
        for k in range(n):
            coeffs[k] = (coeffs[k] + f * num[k]) % p
    P_ = sp.Poly(list(reversed(coeffs)), t, modulus=p)
    if P_.is_zero:
        return None, 0
    deg = P_.degree()
    roots = []
    for fac, _ in P_.factor_list()[1]:
        if fac.degree() == 1:
            a, b = fac.all_coeffs()
            roots.append(int((-b * pow(int(a) % p, -1, p)) % p))
    return roots, deg


def lognfree(seed, N):
    """choose the free coefficients so that no logarithmic term occurs up to order N (repair each obstruction by
    the latest earlier free coefficient it depends on); returns the log-free coefficients and the repair log"""
    rng = random.Random(seed)
    consts = {c: rng.randrange(1, p) for c in CONSTS4}
    x0 = rng.randrange(1, p)
    choices = {}
    repairs = []
    tries = 0
    while True:
        n, ob, coef = expand(consts, x0, N, random.Random(seed + 7), choices=choices, want_coef=True)
        if n is None:
            return consts, x0, coef, choices, repairs
        nz = [i for i, v in enumerate(ob) if v]
        print('order', n, 'obstruction', ob, flush=True)
        done = False
        for slot in sorted([k for k in choices if k[0] < n], reverse=True):
            xs = list(range(1, 10))
            vals = []
            for x in xs:
                ch = {k: v for k, v in choices.items() if k[0] <= slot[0]}
                ch[slot] = x
                r = expand(consts, x0, N, random.Random(seed + 7), choices=ch, want_coef=True)
                vals.append(r[1][nz[0]] if r[0] == n else 0)
            if len(set(vals)) == 1:
                continue
            roots, deg = gf_roots(vals, xs)
            if deg == 2:
                # quadratic through three points: discriminant and its Legendre symbol
                y0, y1, y2 = vals[0], vals[1], vals[2]
                A2 = (y2 - 2 * y1 + y0) * pow(2, -1, p) % p
                B2 = (y1 - y0 - A2 * 3) % p
                C2 = (y0 - A2 - B2) % p
                disc = (B2 * B2 - 4 * A2 * C2) % p
                print('  quadratic: disc', disc, 'square' if pow(disc, (p - 1) // 2, p) in (0, 1) else 'nonsquare', flush=True)
            print('  obstruction as a polynomial in slot', slot, 'degree', deg, 'roots in F_p', roots, flush=True)
            if roots:
                choices = {k: v for k, v in choices.items() if k[0] <= slot[0]}
                choices[slot] = roots[0]
                repairs.append({'order': n, 'slot': slot, 'degree': deg})
                done = True
                break
        if not done and tries < TRIES:
            tries += 1
            # re-randomize the free choices below the obstruction and try again
            choices = {k: (rng.randrange(p) if k[0] < n else v) for k, v in choices.items() if k[0] < n}
            print('  no root in F_p; re-randomizing the earlier free coefficients (try %d)' % tries, flush=True)
            continue
        if not done:
            print('  could not repair the obstruction at order', n)
            repairs.append({'order': n, 'slot': None})
            return consts, x0, None, choices, repairs


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'logfree':
        seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        N = int(sys.argv[3]) if len(sys.argv) > 3 else 8
        consts, x0, coef, choices, repairs = lognfree(seed, N)
        print('repairs', repairs)
        if coef is not None:
            phi_report(consts, coef, N, {'seed': seed, 'repairs': repairs, 'mode': 'logfree'})
        return
    if len(sys.argv) > 1 and sys.argv[1] == 'probe':
        obstruction_probe(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
        return
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    rng = random.Random(seed)
    consts = {c: rng.randrange(1, p) for c in CONSTS4}
    x0 = rng.randrange(1, p)
    inv = lambda a: pow(a, -1, p)
    lead = {'K0': 1, 'Kb0': -4, 'g0': x0, 'gb0': -4 * x0, 'Q0': -inv(8), 'Qb0': -2, 'Q1': inv(8), 'Qb1': 2, 'J': 0}
    coef = {v: [lead[v] % p] + [0] * N for v in STATE}
    Q2p, Qb2p, Im3p = (parse(DATA[k], consts) for k in ('Q2', 'Qb2', 'ImQQ3'))
    hF = consts['hF']
    half_i = (-IU * inv(2)) % p

    def residual(n):
        """the order-n equations (n - p_i) y_{i,n} = [f_i]_{n-p_i-1}, as values r_i (zero when satisfied)"""
        env = {v: L(-PW[v], coef[v][:n + 1]) for v in STATE}
        for iv, v in INV.items():
            env[iv] = env[v].inv()
        zero = L(-8, [0] * (n + 9))
        Q2 = evalpoly(Q2p, env, zero)
        Qb2 = evalpoly(Qb2p, env, zero)
        Im3 = evalpoly(Im3p, env, zero)
        K, Kb, g, gb, Q, Qb, Q1, Qb1 = (env[v] for v in STATE[:8])
        rhs = {
            'K0': g + (Kb * Q).scale(-2), 'Kb0': gb + (K * Qb).scale(-2),
            'g0': K.scale(hF) + (gb * Q).scale(-2), 'gb0': Kb.scale(hF) + (g * Qb).scale(-2),
            'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2, 'Qb1': Qb2,
            'J': (Q2 * Qb1 + (Qb2 * Q1).scale(-1)).scale(half_i) + Im3,
        }
        out = []
        for v in STATE:
            e = n - PW[v] - 1
            out.append(((n - PW[v]) * coef[v][n] - rhs[v].coef(e)) % p)
        return out

    log = {'seed': seed, 'p': p, 'consts': consts, 'x0': x0, 'orders': []}
    assert all(x == 0 for x in residual(0)), residual(0)
    for n in range(1, N + 1):
        base = residual(n)
        cols = []
        for j, v in enumerate(STATE):
            coef[v][n] = 1
            rj = residual(n)
            coef[v][n] = 0
            cols.append([(a - b) % p for a, b in zip(rj, base)])
        A = [[cols[j][i] for j in range(9)] for i in range(9)]
        rk, ok, M, piv = solve_mod(A, [(-b) % p for b in base])
        free = [j for j in range(9) if j not in piv]
        sol = [0] * 9
        fv = {j: rng.randrange(p) for j in free}
        for j in free:
            sol[j] = fv[j]
        for r_, c in enumerate(piv):
            sol[c] = (M[r_][9] - sum(M[r_][j] * fv[j] for j in free)) % p
        for j, v in enumerate(STATE):
            coef[v][n] = sol[j]
        chk = residual(n)
        log['orders'].append({'n': n, 'rank': rk, 'compatible': ok, 'free': len(free), 'check_zero': all(x == 0 for x in chk) if ok else None})
        print('order', n, 'rank', rk, 'compatible (no log term)', ok, 'free', len(free), flush=True)
        if not ok:
            print('incompatible at order', n, '-> a logarithmic term unless a condition holds; stopping')
            break
    phi_report(consts, coef, N, log)


def phi_report(consts, coef, N, log):
    # the solution as Laurent series
    env = {v: L(-PW[v], coef[v]) for v in STATE}
    for iv, v in INV.items():
        env[iv] = env[v].inv()
    zero = L(-12, [0] * (N + 12))
    w0 = (env['Kb0'] * env['g0'] + (env['K0'] * env['gb0']).scale(-1)).scale((-2 * IU) % p)
    print('w0 series (constant expected):', w0.lead(6))
    k = env['K0'] * env['Kb0']
    print('k = K Kb:', k.lead(3))
    Xi = evalpoly(parse(DATA['Xi'], consts), env, zero)
    print('Xi_4 (h_FFF):', Xi.lead(4))
    # jets for the rows: Q_j = j-th s-derivative
    envr = {'K0': env['K0'], 'Kb0': env['Kb0'], 'g0': env['g0'], 'gb0': env['gb0'], 'u0': env['u0'], 'ub0': env['ub0']}
    q, qb = env['Q0'], env['Qb0']
    for j in range(7):
        envr['Q%d' % j], envr['Qb%d' % j] = q, qb
        q, qb = q.deriv(), qb.deriv()
    envr['hFFF'] = Xi
    zr = L(-16, [0] * (N + 4))
    one = L(0, [1] + [0] * (N + 3))

    def split(name):
        poly = parse(RES[name], consts)
        parts = {None: [], 'hFFFF': [], **{u: [] for u in NEW_W}}
        for c, mono in poly:
            us = [v for v, e in mono if v in parts]
            if not us:
                parts[None].append((c, mono))
            else:
                parts[us[0]].append((c, tuple(m for m in mono if m[0] != us[0])))
        return {u: evalpoly(t, envr) for u, t in parts.items() if t}

    W12, W21, H22 = split('L5_W12'), split('L5_W21'), split('L5_H22')
    rows = [[W12[u] for u in NEW_W], [W21[u] for u in NEW_W],
            [W12[u].deriv() for u in NEW_W], [W21[u].deriv() for u in NEW_W]]
    rhs = [W12[None].scale(-1), W21[None].scale(-1), W12[None].deriv().scale(-1), W21[None].deriv().scale(-1)]
    for i, r in enumerate(rows):
        print('row', i, 'coefficient valuations', [x.norm().v for x in r], 'rhs', rhs[i].norm().v)
    import itertools

    def det(Mx):
        n = len(Mx)
        tot = None
        for perm in itertools.permutations(range(n)):
            sgn = 1
            for i in range(n):
                for j in range(i + 1, n):
                    if perm[i] > perm[j]:
                        sgn = -sgn
            t = Mx[0][perm[0]]
            for i in range(1, n):
                t = t * Mx[i][perm[i]]
            t = t.scale(sgn % p)
            tot = t if tot is None else tot + t
        return tot
    dA = det(rows)
    print('det of the 4x4 cubic system (Lemma 1):', dA.lead(2))
    dinv = dA.inv()
    M = []
    for a in range(4):
        Ma = [[rhs[i] if j == a else rows[i][j] for j in range(4)] for i in range(4)]
        M.append(det(Ma) * dinv)
    for a, u in enumerate(NEW_W):
        print('M_%s:' % u[1:], M[a].lead(4))
    print('H22 parts:', sorted(str(k) for k in H22))
    acc = H22[None] + H22['hFFF'] * Xi if 'hFFF' in H22 else H22[None]
    for a, u in enumerate(NEW_W):
        acc = acc + H22[u] * M[a]
    Lh = (acc * H22['hFFFF'].inv()).scale(p - 1)
    print('L (h_FFFF):', Lh.lead(4))
    log.update(w0=w0.lead(6), Xi=Xi.lead(4), M={u: M[a].lead(4) for a, u in enumerate(NEW_W)}, L=Lh.lead(4),
               det=dA.lead(2))
    (Path(__file__).parent / f"alt2_{log.get('mode', 'laurent')}_{log.get('seed')}.json").write_text(json.dumps(log))



if __name__ == '__main__':
    main()
