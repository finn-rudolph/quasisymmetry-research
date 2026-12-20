"""M299, check V4.  Proposition G (the obstruction at a general curvature pole) in two other engines, mod p.

General particular-branch data at a simple pole of k with x regular (no stratum):
    K = l^-2 (kap0 + kap1 l + ...),  x = x0 + x1 l + x2 l^2 + ...,  kap0 = -4(1+y^2),  x1 = x0^2+n^2,
    x2 = x0^3 + n^2 x0 + n y/kap0;   p = x + K'/(2K),  Y = K/(2n)(x' - x^2 - n^2(1-K^-2)) = y/l + ...
(A) X162's raw rows through p4lib.rows, own Laurent arithmetic with k = sqrt(K) as a series.  Claim:
    [l^-5]C32 = -(1+y^2)/n [l^-1]Q2 + (3 kap1 + 4 x0 (1+y^2))/(4n) [l^-2]Q2 - 12 y (1+y^2)
    [l^-6]Q3  = -6 x0 (1+y^2)/n^2 [l^-1]Q2 - 6(-kap1 x0 + (6 n^2 + 8 x0^2)(1+y^2))/n^2 [l^-2]Q2 - 72 x0 y (1+y^2)/n
(B) M126's vacuum hierarchy (I2 = 0; dictionary a = sigma, om0 = -n, hF = -n^2): after C3 is solved at its two
    lowest non-trivial orders (for hFF and for x5),  [l^-5] w11 = -96 y (1+y^2).
"""
import sys, random
sys.path.insert(0, "swarm/M277")
sys.path.insert(0, 'swarm/M126/lane/code')
import p4lib as L
import level4


def is_prime(m):
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return m > 1


P = int(sys.argv[1]) if len(sys.argv) > 1 else next(m for m in range(1000004, 1100000) if m % 4 == 1 and is_prime(m))
L.setprime(P)
N = 18
inv = L.inv
g_ = next(g for g in range(2, 100) if pow(g, (P - 1) // 2, P) == P - 1)
IMAG = pow(g_, (P - 1) // 4, P)


class Lau:
    __slots__ = ("v", "c")

    def __init__(self, v, c):
        self.v, self.c = v, [x % P for x in c]

    def __mul__(self, o):
        out = [0] * N
        for i, x in enumerate(self.c):
            if x:
                for j in range(N - i):
                    out[i + j] = (out[i + j] + x * o.c[j]) % P
        return Lau(self.v + o.v, out)

    def scale(self, s):
        return Lau(self.v, [s * x for x in self.c])

    def __add__(self, o):
        v = min(self.v, o.v)
        out = [0] * N
        for s_ in (self, o):
            for j, x in enumerate(s_.c):
                idx = s_.v + j - v
                if idx < N:
                    out[idx] = (out[idx] + x) % P
        return Lau(v, out)

    def __sub__(self, o):
        return self + o.scale(-1)

    def der(self):
        return Lau(self.v - 1, [(self.v + j) * x for j, x in enumerate(self.c)])

    def inv(self):
        return Lau(-self.v, L.sinv(self.c))

    def pw(self, e):
        base = self if e > 0 else self.inv()
        out = None
        for _ in range(abs(e)):
            out = base if out is None else out * base
        return out

    def coef(self, power):
        j = power - self.v
        assert j < N
        return self.c[j] if j >= 0 else 0


def const(x):
    return Lau(0, [x] + [0] * (N - 1))


def tonelli(a):
    a %= P
    if pow(a, (P - 1) // 2, P) != 1:
        return None
    q, s_ = P - 1, 0
    while q % 2 == 0:
        q //= 2
        s_ += 1
    m, c, t, r = s_, pow(g_, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % P
            i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, b * b % P, t * b * b % P, r * b % P
    return r


def sqrt_series(c, r0):
    out = [0] * N
    out[0] = r0
    i2 = inv(2 * r0)
    for m in range(1, N):
        out[m] = (c[m] - sum(out[j] * out[m - j] for j in range(1, m))) % P * i2 % P
    return out


def data(y, kap, xs, n):
    """kap: list kap1.. ; xs: dict index -> value for x0, x3, x4, ...  Returns K, x, kser, p, Y."""
    kap0 = (-4 * (1 + y * y)) % P
    K = Lau(-2, [kap0] + kap[:N - 1])
    x0 = xs[0]
    xl = [x0, (x0 * x0 + n * n) % P, (pow(x0, 3, P) + n * n * x0 + n * y % P * inv(kap0)) % P]
    xl += [xs[j] for j in range(3, N)]
    x = Lau(0, xl)
    Ki = K.inv()
    kser = Lau(-1, sqrt_series(K.c, tonelli(kap0)))
    p = x + (K.der() * Ki).scale(inv(2))
    Y = (K * (x.der() - x * x - (const(1) - Ki * Ki).scale(n * n))).scale(inv(2 * n))
    assert Y.coef(-3) == 0 and Y.coef(-2) == 0 and Y.coef(-1) == y % P, "Y = y/l + ..."
    return K, Ki, x, kser, p, Y


RAW = L.rows(False)


def raw_row(name, vals, sc):
    acc, cache = None, {}
    for mon, c in RAW[name]:
        coef, ser = c, None
        for i, ex in mon:
            nm = L.NAMES[i]
            if nm in vals:
                key = (nm, ex)
                if key not in cache:
                    cache[key] = vals[nm].pw(ex)
                ser = cache[key] if ser is None else ser * cache[key]
            else:
                coef = coef * pow(sc[nm], ex, P) % P
        term = const(coef) if ser is None else ser.scale(coef)
        acc = term if acc is None else acc + term
    return acc


d = level4.compute(3, verbose=False)
C3P, W11 = d['C3'], d['w11']


def m126_env(K, Ki, x, kser, Y, n):
    sigma = x.scale(-inv(n))
    tau = Y - Ki.scale(n)
    om0, hF = (-n) % P, (-n * n) % P
    dlk = kser.der() * kser.inv()
    reQ = (dlk + sigma.scale(om0)).scale(-inv(2))
    imQ = (Ki.scale(om0) - tau).scale(inv(2))
    Qt, Qtb = reQ + imQ.scale(IMAG), reQ - imQ.scale(IMAG)
    env = {'K0': kser, 'Kb0': kser, 'u0': kser.inv(), 'ub0': kser.inv()}
    q, qb = Qt, Qtb
    for j in range(5):
        env[f'Q{j}'], env[f'Qb{j}'] = q, qb
        q = q.der() + (tau * q).scale(2 * IMAG)
        qb = qb.der() - (tau * qb).scale(2 * IMAG)
    gh = kser.der() + (tau * kser).scale(IMAG) + (kser * Qt).scale(2)
    gbh = kser.der() - (tau * kser).scale(IMAG) + (kser * Qtb).scale(2)
    env['g0'], env['gb0'] = gh, gbh
    l2 = gh.der() + (tau * gh).scale(IMAG) - kser.scale(hF) + (gbh * Qt).scale(2)
    assert all(v == 0 for v in l2.c[:N - 6]), "(L2)"
    return env, hF


def m126_ev(p, env, sc):
    acc, cache = None, {}
    for mon, c in p.d.items():
        coef = c.numerator % P * inv(c.denominator) % P
        ser = None
        for v, e in mon:
            if v == 'I':
                coef = coef * pow(IMAG, e, P) % P
            elif v in env:
                key = (v, e)
                if key not in cache:
                    cache[key] = env[v].pw(e)
                ser = cache[key] if ser is None else ser * cache[key]
            else:
                coef = coef * pow(sc[v], e, P) % P
        term = const(coef) if ser is None else ser.scale(coef)
        acc = term if acc is None else acc + term
    return acc


random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
bad = 0
for trial in range(4):
    while True:
        y = random.randrange(1, P)
        if tonelli(-4 * (1 + y * y)) and (1 + y * y) % P:
            break
    n = random.randrange(1, P)
    kap = [random.randrange(P) for _ in range(N)]
    xs = {j: random.randrange(P) for j in range(N + 2)}
    u = (1 + y * y) % P
    # ---------------- (A) X162 raw rows
    sc = {nm: random.randrange(P) for nm in L.LIN2 + L.LIN3}
    sc.update(nu=n, ni=inv(n), I2=random.randrange(P))
    K, Ki, x, kser, p, Y = data(y, kap, xs, n)
    vals = {"k": kser, "ki": kser.inv(), "x": x}
    pj, tj = p, Y
    for j in range(6):
        vals[f"P{j}"], vals[f"T{j}"] = pj, tj
        pj, tj = pj.der(), tj.der()
    q2, c32, q3 = (raw_row(nm, vals, sc) for nm in ("Q2", "C32", "Q3"))
    E2, E3 = q2.coef(-2), q2.coef(-1)
    k1, x0 = kap[0], xs[0]
    lead = all(q2.coef(j) == 0 for j in range(q2.v, -2)) and all(c32.coef(j) == 0 for j in range(c32.v, -6)) \
        and all(q3.coef(j) == 0 for j in range(q3.v, -7)) and c32.coef(-6) == (-3 * u) * inv(n) % P * E2 % P
    rhsC = ((-u) * inv(n) % P * E3 + (3 * k1 + 4 * x0 * u) * inv(4 * n) % P * E2 - 12 * y * u) % P
    rhsM = ((-6 * x0 * u) * inv(n * n) % P * E3
            - 6 * (-k1 * x0 + (6 * n * n + 8 * x0 * x0) * u) % P * inv(n * n) % P * E2
            - 72 * x0 * y % P * u % P * inv(n)) % P
    okA = lead and c32.coef(-5) == rhsC and q3.coef(-6) == rhsM
    print(f"trial {trial} (A) X162: leading orders zero {lead}; [l^-5]C32 = {c32.coef(-5)} vs identity {rhsC}; "
          f"[l^-6]Q3 = {q3.coef(-6)} vs identity {rhsM}: {'equal' if okA else 'DIFFERENT'}")
    # ---------------- (B) M126 vacuum
    scm = {nm: random.randrange(P) for nm in ('hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG')}

    def c3(xs_, scm_):
        K_, Ki_, x_, ks_, p_, Y_ = data(y, kap, xs_, n)
        env, hF = m126_env(K_, Ki_, x_, ks_, Y_, n)
        return m126_ev(C3P, env, {**scm_, 'hF': hF})

    s0 = c3(xs, scm)
    o1 = next(s0.v + j for j, v in enumerate(s0.c) if v)
    f0, f1 = c3(xs, {**scm, 'hFF': 0}).coef(o1), c3(xs, {**scm, 'hFF': 1}).coef(o1)
    scm['hFF'] = (-f0) * inv(f1 - f0) % P
    xa, xb = dict(xs), dict(xs)
    xa[5], xb[5] = 0, 1
    sa, sb = c3(xa, scm), c3(xb, scm)
    o2 = next(sa.v + j for j in range(N - 2) if sa.c[j] != sb.c[j])
    f0, f1 = sa.coef(o2), sb.coef(o2)
    xs[5] = (-f0) * inv(f1 - f0) % P
    s1 = c3(xs, scm)
    K, Ki, x, kser, p, Y = data(y, kap, xs, n)
    env, hF = m126_env(K, Ki, x, kser, Y, n)
    w = m126_ev(W11, env, {**scm, 'hF': hF})
    first = next((w.v + j for j, v in enumerate(w.c[:N - 4]) if v), None)
    expect = (-96 * y * u) % P
    okB = o1 == -4 and o2 == -3 and all(s1.coef(j) == 0 for j in range(s1.v, o2 + 1)) and first == -5 \
        and w.coef(-5) == expect
    print(f"        (B) M126: C3 solved at l^{o1} (hFF) and l^{o2} (x5); first non-zero coefficient of w11 at "
          f"l^{first} = {w.coef(first) if first is not None else None}; -96 y (1+y^2) = {expect}: "
          f"{'equal' if okB else 'DIFFERENT'}")
    bad += not (okA and okB)
print(f"V4 (p = {P}):", "PASS" if not bad else "FAIL")
sys.exit(0 if not bad else 1)
