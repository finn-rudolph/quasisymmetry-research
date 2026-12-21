"""M299, check V3.  The pole of w in M126's vacuum hierarchy: an engine whose equations are independent of X162.

M126 (swarm/M126/lane/code/level4.py) gives the level-3 condition C3 and the level-4 residuals w11, e03, e12 as
polynomials in K, Kb, g, gb, 1/K, 1/Kb, jets Q_j, Qb_j and the constants hF, hFF, omF, omG, hFFF, lFF, lFG, lGG.
Dictionary (M126 Theorem 3(b); verified on the vacuum conic in swarm/M277/review/m126_conic.py, and here by (L2)):
   a = sigma, om0 = -n, hF = -n^2,  Qt = -(kappa'/kappa + om0 a)/2 + i (om0/kappa^2 - tau)/2,
   K = kappa e^{i Theta}, Q = Qt e^{2 i Theta}, g = K' + 2 Kb Q,  Theta' = tau.
Every polynomial is homogeneous under the frame rotation (weights K, g, ub: 1; Kb, gb, u: -1; Q_j: 2; Qb_j: -2), so
the factor e^{i Theta} (a non-integer power of l at the pole) drops out: we use kappa, (D + 2 i tau)^j Qt, ...

Vacuum stratum data at the pole (I2 = 0), over F_p with p = 1 mod 4, own Laurent arithmetic:
   w = i/l + a0 + a1 l + ..., xi' = 2i(w+n) xi, xi = 8 e^2/l^2 + ..., K = A + (xi + e^2/xi)/2, S = (xi - e^2/xi)/(2i),
   sigma = -S/K, kappa = sqrt(K), tau = Y - n/K with Y from Riccati.
For a complex l the 'conjugate' polynomials (bar: K <-> Kb, g <-> gb, u <-> ub, Q_j <-> Qb_j, I -> -I) must vanish too.

The script finds by experiment at which orders the constants and a2 enter, solves what C3 allows, and prints the
first Laurent coefficient of the level-4 residuals that cannot be removed.
"""
import sys, random, itertools
sys.path.insert(0, 'swarm/M126/lane/code')
import level4


def is_prime(m):
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return m > 1


P = int(sys.argv[1]) if len(sys.argv) > 1 else next(m for m in range(1000004, 1100000) if m % 4 == 1 and is_prime(m))
N = 20
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 3


def inv(a):
    a %= P
    assert a
    return pow(a, P - 2, P)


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
        a = self.c
        out = [0] * N
        i0 = inv(a[0])
        out[0] = i0
        for m in range(1, N):
            out[m] = (-sum(a[j] * out[m - j] for j in range(1, m + 1))) * i0 % P
        return Lau(-self.v, out)

    def pw(self, e):
        out = None
        for _ in range(e):
            out = self if out is None else out * self
        return out

    def coef(self, power):
        j = power - self.v
        assert j < N, "beyond precision"
        return self.c[j] if j >= 0 else 0

    def low(self, upto):
        """coefficients from the valuation up to l^upto as a dict power -> value (non-zero ones)."""
        return {self.v + j: x for j, x in enumerate(self.c) if x and self.v + j <= upto}


def const(x):
    return Lau(0, [x] + [0] * (N - 1))


def tonelli(a):
    a %= P
    assert pow(a, (P - 1) // 2, P) == 1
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
        s_ = c[m] - sum(out[j] * out[m - j] for j in range(1, m))
        out[m] = s_ % P * i2 % P
    return out


d = level4.compute(3, verbose=False)
POLYS = {k: d[k] for k in ('C3', 'w11', 'e03', 'e12')}
JMAX = 4
BAR = {'K0': 'Kb0', 'Kb0': 'K0', 'g0': 'gb0', 'gb0': 'g0', 'u0': 'ub0', 'ub0': 'u0'}
for j in range(JMAX + 1):
    BAR[f'Q{j}'], BAR[f'Qb{j}'] = f'Qb{j}', f'Q{j}'


def build(a, A, e, n):
    w = Lau(-1, [IMAG] + a[:N - 1])
    m = [0] + [(a[j] + (n if j == 0 else 0)) % P for j in range(N - 1)]
    Xi = [0] * N
    Xi[0] = 8 * e * e % P
    for j in range(1, N):
        Xi[j] = 2 * IMAG * (sum(m[q] * Xi[j - q] for q in range(1, j + 1)) % P) % P * inv(j) % P
    xi = Lau(-2, Xi)
    eta = xi.inv().scale(e * e)
    K = const(A) + (xi + eta).scale(inv(2))
    S = (xi - eta).scale(inv(2 * IMAG))
    Ki = K.inv()
    sigma = (S * Ki).scale(-1)
    x = sigma.scale(-n)
    kap = Lau(-1, sqrt_series(K.c, 2 * e % P))
    Y = (K * (x.der() - x * x - (const(1) - Ki * Ki).scale(n * n))).scale(inv(2 * n))
    tau = Y - Ki.scale(n)                                   # vacuum: I2 = 0
    om0, hF = (-n) % P, (-n * n) % P
    dlk = kap.der() * kap.inv()
    reQ = (dlk + sigma.scale(om0)).scale(-inv(2))
    imQ = (Ki.scale(om0) - tau).scale(inv(2))
    Qt, Qtb = reQ + imQ.scale(IMAG), reQ - imQ.scale(IMAG)
    env = {'K0': kap, 'Kb0': kap, 'u0': kap.inv(), 'ub0': kap.inv()}
    q, qb = Qt, Qtb
    for j in range(JMAX + 1):
        env[f'Q{j}'], env[f'Qb{j}'] = q, qb
        q = q.der() + (tau * q).scale(2 * IMAG)
        qb = qb.der() - (tau * qb).scale(2 * IMAG)
    gh = kap.der() + (tau * kap).scale(IMAG) + (kap * Qt).scale(2)
    gbh = kap.der() - (tau * kap).scale(IMAG) + (kap * Qtb).scale(2)
    env['g0'], env['gb0'] = gh, gbh
    # (L2): (D + i tau) g = hF K - 2 gb Q
    l2 = gh.der() + (tau * gh).scale(IMAG) - kap.scale(hF) + (gbh * Qt).scale(2)
    assert all(v == 0 for v in l2.c[:N - 6]), "(L2) fails: dictionary"
    return env, hF


def ev(p, env, sc, bar=False):
    acc = None
    cache = {}
    for mon, c in p.d.items():
        coef = c.numerator % P * inv(c.denominator) % P
        ser = None
        for v, e in mon:
            if v == 'I':
                coef = coef * pow((-IMAG) % P if bar else IMAG, e, P) % P
                continue
            if bar and v in BAR:
                v = BAR[v]
            if v in env:
                key = (v, e)
                if key not in cache:
                    cache[key] = env[v].pw(e)
                ser = cache[key] if ser is None else ser * cache[key]
            else:
                coef = coef * pow(sc[v], e, P) % P
        term = const(coef) if ser is None else ser.scale(coef)
        acc = term if acc is None else acc + term
    return acc


random.seed(SEED)
C3N = ('hFF', 'omF', 'omG')
L4N = ('hFFF', 'lFF', 'lFG', 'lGG')
ok_all = True
for trial in range(3):
    t = random.randrange(2, P)
    A = (t + inv(t)) * inv(2) % P
    e = (t - inv(t)) * inv(2) % P
    n = random.randrange(1, P)
    a = [random.randrange(P) for _ in range(N)]
    sc = {nm: random.randrange(P) for nm in C3N + L4N}

    def c3(a_, sc_, bar=False):
        env, hF = build(a_, A, e, n)
        return ev(POLYS['C3'], env, {**sc_, 'hF': hF}, bar)

    s0 = c3(a, sc)
    lowest = s0.v
    zero_until = next((s0.v + j for j, x in enumerate(s0.c) if x), None)
    # where do a2 and the constants enter?
    def first_change(mod):
        s1 = mod()
        return next((s0.v + j for j in range(N - 2) if s0.c[j] != s1.c[j]), None)
    enter = {}
    for nm in C3N:
        enter[nm] = first_change(lambda: c3(a, {**sc, nm: sc[nm] + 1}))
    for j in (0, 1, 2, 3):
        a_ = list(a); a_[j] = (a_[j] + 1) % P
        enter[f'a{j}'] = first_change(lambda: c3(a_, sc))
    print(f"trial {trial}: C3 monomial valuation {lowest}; first non-zero coefficient at l^{zero_until}; "
          f"first order touched by: {enter}")
    o_c = zero_until                    # compatibility order (no a2), then a2 enters at enter['a2']
    # solve one constant from the compatibility order (affine): choose the constant that enters there
    cst = next(nm for nm in C3N if enter[nm] == o_c)
    f0 = c3(a, {**sc, cst: 0}).coef(o_c)
    f1 = c3(a, {**sc, cst: 1}).coef(o_c)
    sc[cst] = (-f0) * inv(f1 - f0) % P
    o_a2 = enter['a2']
    a0_ = list(a); a0_[2] = 0
    a1_ = list(a); a1_[2] = 1
    f0, f1 = c3(a0_, sc).coef(o_a2), c3(a1_, sc).coef(o_a2)
    a[2] = (-f0) * inv(f1 - f0) % P
    s1 = c3(a, sc)
    s1b = c3(a, sc, bar=True)
    print(f"   solved {cst} at l^{o_c} and a2 at l^{o_a2}: C3 now zero up to l^{o_a2}: "
          f"{all(s1.coef(j) == 0 for j in range(s1.v, o_a2 + 1))}; bar(C3) zero up to l^{o_a2}: "
          f"{all(s1b.coef(j) == 0 for j in range(s1b.v, o_a2 + 1))}")
    env, hF = build(a, A, e, n)
    scf = {**sc, 'hF': hF}
    e2 = (A * A - 1) % P
    for nm in ('w11', 'e03', 'e12'):
        for bar in (False, True):
            s_ = ev(POLYS[nm], env, scf, bar)
            first = next((s_.v + j for j, x in enumerate(s_.c[:N - 4]) if x), None)
            # at which order do the level-4 constants enter?
            ent = {}
            for cn in L4N + ('omF', 'omG', 'hFF'):
                if cn == cst:
                    continue
                s2 = ev(POLYS[nm], env, {**scf, cn: scf[cn] + 1}, bar)
                ent[cn] = next((s_.v + j for j in range(N - 4) if s_.c[j] != s2.c[j]), None)
            val = s_.coef(first) if first is not None else None
            line = (f"   {'bar ' if bar else '    '}{nm}: monomial valuation {s_.v}; first non-zero coefficient at "
                    f"l^{first} = {val}; constants first enter at {ent}")
            if nm == 'w11':
                expect = 96 * IMAG * A % P * e2 % P
                good = first == -5 and val == expect and all(v is None or v >= -2 for v in ent.values())
                line += f"; 96 i A (A^2-1) = {expect}: {'equal' if good else 'DIFFERENT'}"
                ok_all &= good
            print(line)
            if first is None:
                ok_all = False
    ok_all &= all(s1.coef(j) == 0 for j in range(s1.v, o_a2 + 1)) and all(s1b.coef(j) == 0 for j in range(s1b.v, o_a2 + 1))
print(f"V3 (p = {P}): " + ("PASS: in M126's vacuum hierarchy [l^-5] w11 = 96 i A (A^2-1) after C3 is solved; "
                          "no level-4 constant enters w11 before l^-2" if ok_all else "FAIL"))
sys.exit(0 if ok_all else 1)
