"""M299, validation V2.  The pole obstruction on the RAW X162 rows, with an independent Laurent engine mod p.

Nothing from rows.py / pole.py is used.  Over F_p (p = 1 mod 4, so i exists):
  w = i/l + a0 + a1 l + ...,   xi' = 2 i (w + n) xi,  xi = 8 e^2 / l^2 + ...   (xi = e exp(i phi))
  K = A + (xi + e^2/xi)/2,  S = (xi - e^2/xi)/(2i),  sigma = -S/K,  x = -n sigma,  k = sqrt(K) = 2e/l + ...
  p = x + K'/(2K),  Y = K/(2n) (x' - x^2 - n^2 (1 - K^-2))      (Riccati solved for Y)
  jets P_j = p^(j), T_j = Y^(j); the raw rows Q2, C32, Q3 of swarm/X162/cartesian.py (through p4lib.rows).
Random a0, a1, a3.., n, I2, constants;  b20 is solved from Q2[l^-2] = 0 and a2 from Q2[l^-1] = 0 (both affine).
Claim checked:  Q2 = O(1);  C32 = 12 i A (A^2-1) l^-5 + O(l^-4);  Q3 = 72 A (A^2-1) l^-6 + O(l^-5).
"""
import sys, random
sys.path.insert(0, "swarm/M277")
import p4lib as L


def is_prime(m):
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


P = int(sys.argv[1]) if len(sys.argv) > 1 else next(m for m in range(1000004, 1100000) if m % 4 == 1 and is_prime(m))
assert P % 4 == 1 and is_prime(P)
L.setprime(P)
N = 18                      # relative precision of every Laurent series
inv = L.inv
g_ = next(g for g in range(2, 100) if pow(g, (P - 1) // 2, P) == P - 1)
IMAG = pow(g_, (P - 1) // 4, P)
assert IMAG * IMAG % P == P - 1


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
        top = min(self.v, o.v) + N           # keep N coefficients from the lower valuation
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
        assert self.c[0] % P
        return Lau(-self.v, L.sinv(self.c))

    def pw(self, e):
        out = None
        base = self if e > 0 else self.inv()
        for _ in range(abs(e)):
            out = base if out is None else out * base
        return out

    def coef(self, power):
        j = power - self.v
        assert j < N, "beyond precision"
        return self.c[j] if j >= 0 else 0

    def strip(self):
        j = 0
        while j < N - 1 and self.c[j] == 0:
            j += 1
        return Lau(self.v + j, self.c[j:] + [0] * j), j


def const(x):
    return Lau(0, [x] + [0] * (N - 1))


def sqrt_series(c):
    """sqrt of a power series with c[0] a square; returns list."""
    r0 = next(r for r in range(1, P) if r * r % P == c[0]) if c[0] < 2000 else None
    if r0 is None:
        # Tonelli via exponent when P = 5 mod 8 or generic Cipolla is overkill: brute force is too slow; use pow trick
        r0 = tonelli(c[0])
    out = [0] * N
    out[0] = r0
    i2 = inv(2 * r0)
    for m in range(1, N):
        s_ = c[m]
        for j in range(1, m):
            s_ -= out[j] * out[m - j]
        out[m] = s_ % P * i2 % P
    return out


def tonelli(a):
    a %= P
    assert pow(a, (P - 1) // 2, P) == 1, "not a square"
    q, s_ = P - 1, 0
    while q % 2 == 0:
        q //= 2
        s_ += 1
    z = g_
    m, c, t, r = s_, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % P
            i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, b * b % P, t * b * b % P, r * b % P
    return r


RAW = L.rows(False)


def build(a, A, e, n):
    """a: list a0.. (length N-1).  Returns dict of Laurent series for the exporter's variables."""
    w = Lau(-1, [IMAG] + a[:N - 1])
    m = [0] + [(a[j] + (n if j == 0 else 0)) % P for j in range(N - 1)]       # (w + n) l - i
    Xi = [0] * N
    Xi[0] = 8 * e * e % P
    for j in range(1, N):
        s_ = sum(m[q] * Xi[j - q] for q in range(1, j + 1)) % P
        Xi[j] = 2 * IMAG * s_ % P * inv(j) % P
    xi = Lau(-2, Xi)
    eta = xi.inv().scale(e * e)
    K = const(A) + (xi + eta).scale(inv(2))
    S = (xi - eta).scale(inv(2 * IMAG))
    Ki = K.inv()
    sigma = (S * Ki).scale(-1)
    x = sigma.scale(-n)
    assert K.v == -2
    kser = Lau(-1, sqrt_series(K.c))
    assert (kser * kser - K).strip()[0].c[0] == 0 or all(v == 0 for v in (kser * kser - K).c)
    p = x + (K.der() * Ki).scale(inv(2))
    Y = (K * (x.der() - x * x - (const(1) - Ki * Ki).scale(n * n))).scale(inv(2 * n))
    vals = {"k": kser, "ki": kser.inv(), "x": x}
    pj, tj = p, Y
    for j in range(6):
        vals[f"P{j}"], vals[f"T{j}"] = pj, tj
        pj, tj = pj.der(), tj.der()
    return vals, w, K, S, p, Y


def row(name, vals, sc):
    acc = None
    cache = {}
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


random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
bad = 0
for trial in range(4):
    t = random.randrange(2, P)
    A = (t + inv(t)) * inv(2) % P
    e = (t - inv(t)) * inv(2) % P
    n, I2 = random.randrange(1, P), random.randrange(P)
    sc = {nm: random.randrange(P) for nm in L.LIN2 + L.LIN3}
    sc.update(nu=n, ni=inv(n), I2=I2)
    a = [random.randrange(P) for _ in range(N)]

    def q2coef(power, a_, sc_):
        vals, *_ = build(a_, A, e, n)
        return row("Q2", vals, sc_).coef(power)

    # the stratum identities on this series: (p, Y) = w (a, b)
    vals, w, K, S, p, Y = build(a, A, e, n)
    d1 = p + w * S * K.inv()
    d2 = Y - w * (const(A) - K.inv())
    assert all(v == 0 for v in d1.c[:N - 4]) and all(v == 0 for v in d2.c[:N - 4]), "(p,Y) = w(a,b) on the Laurent series"
    # solve b20 from Q2[l^-2] (affine in b20)
    f0 = q2coef(-2, a, {**sc, "b20": 0})
    f1 = q2coef(-2, a, {**sc, "b20": 1})
    sc["b20"] = (-f0) * inv(f1 - f0) % P
    # solve a2 from Q2[l^-1] (affine in a2)
    a0_ = list(a); a0_[2] = 0
    a1_ = list(a); a1_[2] = 1
    f0, f1 = q2coef(-1, a0_, sc), q2coef(-1, a1_, sc)
    a[2] = (-f0) * inv(f1 - f0) % P
    vals, *_ = build(a, A, e, n)
    q2 = row("Q2", vals, sc)
    c32 = row("C32", vals, sc)
    q3 = row("Q3", vals, sc)
    e2 = (A * A - 1) % P
    exp_c = 12 * IMAG * A % P * e2 % P
    exp_q = 72 * A * e2 % P
    okq2 = all(q2.coef(j) == 0 for j in range(q2.v, 0))
    okc = all(c32.coef(j) == 0 for j in range(c32.v, -5)) and c32.coef(-5) == exp_c
    okq = all(q3.coef(j) == 0 for j in range(q3.v, -6)) and q3.coef(-6) == exp_q
    print(f"trial {trial}: lowest term valuations Q2 {q2.v}, C32 {c32.v}, Q3 {q3.v} (precision to l^{q2.v+N-1}, "
          f"l^{c32.v+N-1}, l^{q3.v+N-1})")
    print(f"   Q2 coefficients l^{q2.v}..l^-1 all zero: {okq2}")
    print(f"   C32[l^-5] = {c32.coef(-5)}, 12 i A (A^2-1) = {exp_c}; lower orders zero and equal: {okc}")
    print(f"   Q3[l^-6]  = {q3.coef(-6)}, 72 A (A^2-1)   = {exp_q}; lower orders zero and equal: {okq}")
    bad += not (okq2 and okc and okq)
print(f"V2 (p = {P}):", "PASS" if not bad else "FAIL")
sys.exit(0 if not bad else 1)
