"""M299, check V5.  Proposition G' (a simple pole of x with K regular) in two other engines, mod p.

General particular-branch data:  K = K0 + K1 l + ... (K0 != 0),  x = -1/l + x0 + x1 l + ...;
p = x + K'/(2K) = -1/l + ...,  Y = K/(2n)(x' - x^2 - n^2(1-K^-2)) = y/l + ...,  y = K0 x0 / n.
(A) X162's raw rows (p4lib.rows), own Laurent arithmetic, k = sqrt(K) as a series.  Claim, identically in all data:
    [l^-4]Q2 = [l^-6]C32 = [l^-8]Q3 = 0,
    [l^-5]C32 = (5 K0/(4n)) [l^-3]Q2 - 9 y (1+y^2),     [l^-7]Q3 = -(3 K0/n^2) [l^-3]Q2 + (54/n) y (1+y^2).
(B) M126's vacuum hierarchy (I2 = 0): the first non-zero coefficient of C3 is solved for x1 (affine); then the first
    non-zero coefficient of w11 is reported together with -72 y (1+y^2) (= 8 x the X162 value, as on the stratum).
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


def data(Kc, xc, n):
    """Kc: list K0, K1, ...; xc: list x0, x1, ...  Returns K, Ki, x, kser, p, Y."""
    K = Lau(0, Kc[:N])
    x = Lau(-1, [P - 1] + xc[:N - 1])
    Ki = K.inv()
    kser = Lau(0, sqrt_series(K.c, tonelli(Kc[0])))
    p = x + (K.der() * Ki).scale(inv(2))
    Y = (K * (x.der() - x * x - (const(1) - Ki * Ki).scale(n * n))).scale(inv(2 * n))
    assert Y.coef(-2) == 0 and Y.coef(-1) == Kc[0] * xc[0] % P * inv(n) % P, "Y = y/l + ..."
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
        Kc = [random.randrange(1, P) for _ in range(N)]
        if tonelli(Kc[0]):
            break
    n = random.randrange(1, P)
    xc = [random.randrange(1, P) for _ in range(N)]
    y = Kc[0] * xc[0] % P * inv(n) % P
    u = (1 + y * y) % P
    # ---------------- (A) X162 raw rows
    sc = {nm: random.randrange(P) for nm in L.LIN2 + L.LIN3}
    sc.update(nu=n, ni=inv(n), I2=random.randrange(P))
    K, Ki, x, kser, p, Y = data(Kc, xc, n)
    vals = {"k": kser, "ki": kser.inv(), "x": x}
    pj, tj = p, Y
    for j in range(6):
        vals[f"P{j}"], vals[f"T{j}"] = pj, tj
        pj, tj = pj.der(), tj.der()
    q2, c32, q3 = (raw_row(nm, vals, sc) for nm in ("Q2", "C32", "Q3"))
    E1 = q2.coef(-3)
    lead = all(q2.coef(j) == 0 for j in range(q2.v, -3)) and all(c32.coef(j) == 0 for j in range(c32.v, -5)) \
        and all(q3.coef(j) == 0 for j in range(q3.v, -7))
    rhsC = (5 * Kc[0] * inv(4 * n) % P * E1 - 9 * y * u) % P
    rhsM = ((-3 * Kc[0]) * inv(n * n) % P * E1 + 54 * inv(n) % P * y % P * u) % P
    okA = lead and c32.coef(-5) == rhsC and q3.coef(-7) == rhsM
    print(f"trial {trial} (A) X162: leading orders zero {lead}; [l^-5]C32 = {c32.coef(-5)} vs identity {rhsC}; "
          f"[l^-7]Q3 = {q3.coef(-7)} vs identity {rhsM}: {'equal' if okA else 'DIFFERENT'}")
    # ---------------- (B) M126 vacuum
    scm = {nm: random.randrange(P) for nm in ('hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lGG', 'lFG')}

    def c3(xc_):
        K_, Ki_, x_, ks_, p_, Y_ = data(Kc, xc_, n)
        env, hF = m126_env(K_, Ki_, x_, ks_, Y_, n)
        return m126_ev(C3P, env, {**scm, 'hF': hF})

    s0 = c3(xc)
    o1 = next(s0.v + j for j, v in enumerate(s0.c) if v)
    xa, xb = list(xc), list(xc)
    xa[1], xb[1] = 0, 1
    f0, f1 = c3(xa).coef(o1), c3(xb).coef(o1)
    affine = (c3(xa[:1] + [2] + xa[2:]).coef(o1) - f0) % P == 2 * (f1 - f0) % P
    xc[1] = (-f0) * inv(f1 - f0) % P
    s1 = c3(xc)
    K, Ki, x, kser, p, Y = data(Kc, xc, n)
    env, hF = m126_env(K, Ki, x, kser, Y, n)
    w = m126_ev(W11, env, {**scm, 'hF': hF})
    first = next((w.v + j for j, v in enumerate(w.c[:N - 4]) if v), None)
    val = w.coef(first) if first is not None else None
    expect = (-72 * y * u) % P
    okB = affine and all(s1.coef(j) == 0 for j in range(s1.v, o1 + 1)) and val == expect
    print(f"        (B) M126: C3 first non-zero at l^{o1}, solved for x1 (affine: {affine}); first non-zero "
          f"coefficient of w11 at l^{first} = {val}; -72 y (1+y^2) = {expect}: {'equal' if okB else 'DIFFERENT'}")
    bad += not (okA and okB)
print(f"V5 (p = {P}):", "PASS" if not bad else "FAIL")
sys.exit(0 if not bad else 1)
