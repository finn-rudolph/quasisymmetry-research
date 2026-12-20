"""M299, check V6.  Proposition M (generic mixed place) in two other engines, mod p.

Data: K = l^m (K0 + K1 l + ...), x = l^-1 (xi + x0 l + ...), xi (1+xi) != 0, m even (so that k = sqrt(K) is a
Laurent series; M126 needs k), p = x + K'/(2K), Y from Riccati.
(A) X162's raw rows (p4lib.rows), own Laurent arithmetic mod p: the first coefficients of Q2 and C32 are at
    l^(2m-6) and l^(3m-8) and equal the formulas of genpole_mixed_m.py:
    Q2: K0^2 xi^2 (1+xi)^2 q_m(xi)/(6 n^2),  C32: K0^3 xi^2 (1+xi)^2 c_m(xi)/(48 n^3).
(B) M126's vacuum hierarchy: the first non-zero orders of C3 and w11 for random xi, and for xi a root of q_m
    (Q2's leading balance). Expected: at a root of q_m the first order of C3 moves up, and w11 still has a
    non-zero coefficient at the order where C32 does (the place is excluded in this engine too).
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




def data(m, Kc, xi, xc, n):
    K = Lau(m, Kc[:N])
    x = Lau(-1, [xi] + xc[:N - 1])
    Ki = K.inv()
    kser = Lau(m // 2, sqrt_series(K.c, tonelli(Kc[0])))
    p = x + (K.der() * Ki).scale(inv(2))
    Y = (K * (x.der() - x * x - (const(1) - Ki * Ki).scale(n * n))).scale(inv(2 * n))
    return K, Ki, x, kser, p, Y


def qm(m, X):
    return (X * X + (23 - 11 * m) * X + 4 * (m - 2) * (m - 5)) % P


def cm(m, X):
    return (16 * m**4 - 36 * m**3 * X - 216 * m**3 - 62 * m**2 * X**2 + 274 * m**2 * X + 1056 * m**2 + 162 * m * X**3
            + 499 * m * X**2 - 644 * m * X - 2216 * m - 11 * X**4 - 358 * X**3 - 767 * X**2 + 486 * X + 1680) % P


def first_nz(s, upto):
    return next((s.v + j for j, v in enumerate(s.c[:upto]) if v), None)


random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 17)
bad = 0
for m in (0, -2, -4):
    for trial in range(3):
        while True:
            Kc = [random.randrange(1, P) for _ in range(N)]
            if tonelli(Kc[0]):
                break
        n = random.randrange(1, P)
        xc = [random.randrange(1, P) for _ in range(N)]
        disc = ((23 - 11 * m) ** 2 - 16 * (m - 2) * (m - 5)) % P
        r = tonelli(disc)
        roots = [] if r is None else [((-(23 - 11 * m) + s_ * r) * inv(2)) % P for s_ in (1, -1)]
        if trial == 0 and m in (0, -2):
            croots = [z for z in range(2, P) if cm(m, z) == 0 and z != P - 1][:1]     # a root of C32's quartic
        else:
            croots = []
        for label, xi in ([("random xi", random.randrange(2, P))] + [("xi root of q_m", z) for z in roots[:1]]
                          + [("xi root of c_m", z) for z in croots]):
            K, Ki, x, kser, p, Y = data(m, Kc, xi, xc, n)
            # (A) X162 raw rows
            sc = {nm: random.randrange(P) for nm in L.LIN2 + L.LIN3}
            sc.update(nu=n, ni=inv(n), I2=random.randrange(P))
            vals = {"k": kser, "ki": kser.inv(), "x": x}
            pj, tj = p, Y
            for j in range(6):
                vals[f"P{j}"], vals[f"T{j}"] = pj, tj
                pj, tj = pj.der(), tj.der()
            q2, c32 = (raw_row(nm, vals, sc) for nm in ("Q2", "C32"))
            pref = Kc[0] * Kc[0] % P * xi % P * xi % P * (1 + xi) % P * (1 + xi) % P
            fq = pref * qm(m, xi) % P * inv(6 * n * n) % P
            fc = pref * Kc[0] % P * cm(m, xi) % P * inv(48 * n * n * n) % P
            lowQ = all(q2.coef(j) == 0 for j in range(q2.v, 2 * m - 6))
            lowC = all(c32.coef(j) == 0 for j in range(c32.v, 3 * m - 8))
            okA = lowQ and lowC and q2.coef(2 * m - 6) == fq and c32.coef(3 * m - 8) == fc
            # (B) M126
            scm = {nm: random.randrange(P) for nm in ('hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lGG', 'lFG')}
            env, hF = m126_env(K, Ki, x, kser, Y, n)
            s3 = m126_ev(C3P, env, {**scm, 'hF': hF})
            w = m126_ev(W11, env, {**scm, 'hF': hF})
            o3, ow = first_nz(s3, N - 8), first_nz(w, N - 8)
            print(f"m = {m}, trial {trial}, {label}: (A) X162 Q2 lead at l^{2*m-6} = formula: {q2.coef(2*m-6) == fq} "
                  f"(value {q2.coef(2*m-6)}), C32 lead at l^{3*m-8} = formula: {c32.coef(3*m-8) == fc}, lower orders "
                  f"zero: {lowQ and lowC}  |  (B) M126: C3 first non-zero at l^{o3}, w11 first non-zero at l^{ow}")
            bad += not okA
print(f"V6 (p = {P}): (A)", "PASS" if not bad else "FAIL")
sys.exit(0 if not bad else 1)
