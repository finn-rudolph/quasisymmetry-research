"""X64 referee: independent check of the lane's prolonged numerators X^k Xi_4 (raw and quotient).

Independent construction: Taylor series of a solution of (L2), C3 = 0, w11 = 0 through a random state
(K, Kb, g, gb, Q, Qb, Q', Qb', J) over F_p, from the polynomials in polys/ (parsed with sympy, own series
arithmetic). The unknown Taylor coefficients q_{n+2}, qb_{n+2} are found by solving the coefficient of s^n of C3
and of s^(n-1) of w11 (n >= 1; n = 0: C3 and J = (Qb Q'' - Q Qb'')/(2i)) as an affine 2x2 system, the affine map
being measured by evaluation (no use of the leading-term structure). Then Xi_4(s) = 6 e03|_{hFFF=0} / K^3 and
X^k Xi_4 = k! [s^k] Xi_4(s). Also checks K e12 = 3 Kb e03 along the series (Prop. 7.1).
Compared with the lane's Model (r4_mod.py) in raw and quotient coordinates, at constants and delta of my own
choice, on a prime the lane did not use.

Usage: python series_check.py LANE_DIR [prime] [seed] [kmax]
"""
import sys, random
from math import factorial
sys.path.insert(0, sys.argv[1])
sys.path.insert(0, sys.argv[1] + '/polys')
import sympy as sp
from sympy import sqrt_mod, isprime

LANE = sys.argv[1]
p = int(sys.argv[2]) if len(sys.argv) > 2 else 1000033
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2026
KMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 12
assert isprime(p) and p % 4 == 1
I = int(sqrt_mod(-1, p))
rng = random.Random(seed)
PARAM = ('hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG')
params = {k: rng.randrange(1, p) for k in PARAM}

import ring as R  # polys/ring.py
POL = R.load()


def to_terms(expr):
    poly = sp.Poly(expr, *sorted(expr.free_symbols, key=str))
    gens = [str(g) for g in poly.gens]
    out = []
    for mon, cf in poly.terms():
        # cf may contain I
        cf = sp.nsimplify(cf)
        re, im = sp.re(cf), sp.im(cf)
        c = (int(sp.Rational(re).p) * pow(int(sp.Rational(re).q), -1, p)
             + I * int(sp.Rational(im).p) * pow(int(sp.Rational(im).q), -1, p)) % p
        out.append((c, [(g, e) for g, e in zip(gens, mon) if e]))
    return out


TERMS = {}
for name in ('C3', 'w11', 'e03', 'e12'):
    e = POL[name].subs(sp.Symbol('hFFF'), 0) if name in ('e03', 'e12') else POL[name]
    TERMS[name] = to_terms(sp.expand(e))

N = KMAX + 6  # series length


def mul(a, b):
    c = [0] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                c[i + j] = (c[i + j] + x * b[j]) % p
    return c


def inv(a):
    b = [0] * N
    b[0] = pow(a[0], -1, p)
    for k in range(1, N):
        b[k] = -b[0] * sum(a[i] * b[k - i] for i in range(1, k + 1)) % p
    return b


def const(c):
    return [c % p] + [0] * (N - 1)


def deriv(a):  # d/ds of a Taylor series (coefficients of s^n)
    return [(n + 1) * a[n + 1] % p for n in range(N - 1)] + [0]


def evaluate(terms, env):
    tot = [0] * N
    cache = {}
    for c, fac in terms:
        t = const(c)
        for g, e in fac:
            key = (g, e)
            if key not in cache:
                v = env[g]
                pw = const(1)
                for _ in range(e):
                    pw = mul(pw, v)
                cache[key] = pw
            t = mul(t, cache[key])
        tot = [(x + y) % p for x, y in zip(tot, t)]
    return tot


def series_solution(state):
    K0, Kb0, g0, gb0, Q0, Qb0, Q1, Qb1, J = state
    q = [Q0, Q1] + [0] * (N - 2)       # Taylor coefficients of Q (s^n coefficient)
    qb = [Qb0, Qb1] + [0] * (N - 2)

    def env_for(q, qb):
        # integrate level 2 with the given Q series
        K, Kb, g, gb = [K0] + [0] * (N - 1), [Kb0] + [0] * (N - 1), [g0] + [0] * (N - 1), [gb0] + [0] * (N - 1)
        for n in range(N - 1):
            KbQ = sum(Kb[i] * q[n - i] for i in range(n + 1))
            KQb = sum(K[i] * qb[n - i] for i in range(n + 1))
            gbQ = sum(gb[i] * q[n - i] for i in range(n + 1))
            gQb = sum(g[i] * qb[n - i] for i in range(n + 1))
            inv_n = pow(n + 1, -1, p)
            K[n + 1] = (g[n] - 2 * KbQ) * inv_n % p
            Kb[n + 1] = (gb[n] - 2 * KQb) * inv_n % p
            g[n + 1] = (params['hF'] * K[n] - 2 * gbQ) * inv_n % p
            gb[n + 1] = (params['hF'] * Kb[n] - 2 * gQb) * inv_n % p
        env = {'K0': K, 'Kb0': Kb, 'g0': g, 'gb0': gb, 'u0': inv(K), 'ub0': inv(Kb)}
        a, b = q, qb
        for j in range(5):
            env[f'Q{j}'] = a
            env[f'Qb{j}'] = b
            a, b = deriv(a), deriv(b)
        for k, v in params.items():
            env[k] = const(v)
        return env

    for n in range(0, N - 2):
        def residuals(x, y):
            qq, qqb = list(q), list(qb)
            qq[n + 2], qqb[n + 2] = x, y
            env = env_for(qq, qqb)
            r1 = evaluate(TERMS['C3'], env)[n]
            if n == 0:
                # J = Im(Qb Q'') = (Qb Q'' - Q Qb'')/(2i) at s = 0; Q''(0) = 2 q_2
                r2 = ((qqb[0] * 2 * qq[2] - qq[0] * 2 * qqb[2]) * pow(2 * I, -1, p) - J) % p
            else:
                r2 = evaluate(TERMS['w11'], env)[n - 1]
            return r1, r2
        f00 = residuals(0, 0)
        f10 = residuals(1, 0)
        f01 = residuals(0, 1)
        a11, a21 = (f10[0] - f00[0]) % p, (f10[1] - f00[1]) % p
        a12, a22 = (f01[0] - f00[0]) % p, (f01[1] - f00[1]) % p
        det = (a11 * a22 - a12 * a21) % p
        assert det, 'singular top-order system'
        b1, b2 = -f00[0] % p, -f00[1] % p
        x = (b1 * a22 - a12 * b2) * pow(det, -1, p) % p
        y = (a11 * b2 - a21 * b1) * pow(det, -1, p) % p
        q[n + 2], qb[n + 2] = x, y
        chk = residuals(x, y)
        assert chk == (0, 0), (n, chk)   # affine check
    env = env_for(q, qb)
    C3 = evaluate(TERMS['C3'], env)
    w11 = evaluate(TERMS['w11'], env)
    e03 = evaluate(TERMS['e03'], env)
    e12 = evaluate(TERMS['e12'], env)
    L = N - 4   # trustworthy length (e03 needs Q4 = 24 q_{n+4})
    assert all(v == 0 for v in C3[:N - 2]) and all(v == 0 for v in w11[:N - 3])
    lhs = mul(env['K0'], e12)
    rhs = mul(env['Kb0'], e03)
    assert all((lhs[n] - 3 * rhs[n]) % p == 0 for n in range(L)), 'K e12 != 3 Kb e03'
    uK = env['u0']
    xi = mul(mul(mul(e03, uK), uK), uK)
    return [6 * xi[k] * factorial(k) % p for k in range(L)]


def main():
    import r4_mod
    orig = r4_mod.settings
    delta = rng.randrange(1, p)

    def settings(pp, s, killing):
        return I, dict(params), delta
    r4_mod.settings = settings
    raw = r4_mod.Model(p, 0, False, 'raw')
    quo = r4_mod.Model(p, 0, False, 'quotient')
    # random quotient state, lifted to a raw state with a random phase (weights 1,-1,1,-1,2,-2,2,-2,0)
    t, a, c, d, u, v, j = (rng.randrange(1, p) for _ in range(7))
    b = (a + delta * t) % p
    ti = pow(t, -1, p)
    section = [1, ti, a, b * ti, c * t, d * ti, c * t * u, d * ti * v, c * d * j]
    ph = rng.randrange(2, p)
    raw_state = [x * pow(ph, w, p) % p for x, w in zip(section, (1, -1, 1, -1, 2, -2, 2, -2, 0))]
    # check delta = K gb - Kb g
    K0, Kb0, g0, gb0 = raw_state[:4]
    assert (K0 * gb0 - Kb0 * g0) % p == delta % p
    # J = Im(Qb Q'') is the input; the lane's quotient j = J/(cd) where cd = Q Qb
    series = series_solution(raw_state)
    kmax = min(KMAX, len(series) - 1)
    print('p', p, 'i', I, 'params', params, 'delta', delta, flush=True)
    print('raw state', raw_state, 'quotient state', [t, a, c, d, u, v, j], flush=True)
    print('series X^k Xi4, k=0..%d:' % kmax, series[:kmax + 1], flush=True)
    for model, pt in ((raw, raw_state), (quo, [t, a, c, d, u, v, j])):
        f, den = model.num0, model.den0
        vals = []
        for k in range(kmax + 1):
            if k:
                f, den = model.prolong(f, den)
            dv = 1
            for x, e in zip(pt, den):
                dv = dv * pow(x, e, p) % p
            vals.append(int(f(*pt)) * pow(dv, -1, p) % p)
        print(model.names, 'lane prolongation:', vals, flush=True)
        assert vals == series[:kmax + 1], 'MISMATCH'
        print('MATCH through k =', kmax, 'in', model.names, flush=True)


if __name__ == '__main__':
    main()
