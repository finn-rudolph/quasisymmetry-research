r"""M128 referee: a second derivation of the Job S equations, by Taylor series, checked against the input FILES.

At random points x0 of Fix (k, gam, bet, rho on the torus; K = Kb = k, g = i gam, gb = -i gam, Q = i bet,
Qb = -i bet, Q1 = Qb1 = rho, J = 0) it integrates x' = X(x) as a truncated power series mod p (Picard iteration on
the raw Laurent field of r4_mod: no use of r4_mod.Model.prolong, of the cleared numerators, of compose or of strip),
reads X^j Xi_4(x0) = j! [s^j] Xi_4(x(s)), and checks against the chart-(1) `_ctl.ms` file of M128:
  * X^j Xi_4(x0) = 0 for odd j <= 11 (the odd prolongations vanish on Fix);
  * N_j(x0) = C_j k^a gam^b bet^c X^j Xi_4(x0) for even j = 2..12 with fixed (C_j, a, b, c) (exponents found by
    multiplying one coordinate by a primitive root, then verified at fresh random points), and no rho-dependence of the factor;
  * KC1..KC4 of the file at the points against the Killing conditions written from the field directly.
Usage: python swarm/M128/review/series_fix_check.py CTL_FILE SEED P
"""
import random, sys
from math import factorial
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'swarm' / 'X64' / 'lane'))
from qslib import msolve
import r4_mod
from sympy import sqrt_mod, primitive_root

ctl, seed, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ORD = 13
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
G = int(primitive_root(p))   # multiplier of one coordinate: exponents are then unique mod p - 1
rng = random.Random(seed)
ints = {nm: 0 for nm in r4_mod.PARAM}
for nm in ('hF', 'hFF', 'omF', 'lFF', 'lGG'):
    v = 0
    while v == 0:
        v = rng.randint(-10 ** 6, 10 ** 6)
    ints[nm] = v
ints['hF'] = -abs(ints['hF'])
params = {nm: v % p for nm, v in ints.items()}
r4_mod.settings = lambda pp, s, killing: (I, dict(params), 1)
m = r4_mod.Model(p, 0, False, 'raw')
rhs, xi = m.rhs, m.xi
NV = len(m.names)


def smul(a, b):
    c = [0] * ORD
    for i, x in enumerate(a):
        if x:
            for j in range(ORD - i):
                c[i + j] = (c[i + j] + x * b[j]) % p
    return c


def sinv(a):
    a0 = pow(a[0], -1, p)
    b = [0] * ORD
    b[0] = a0
    for n in range(1, ORD):
        s = sum(a[i] * b[n - i] for i in range(1, n + 1)) % p
        b[n] = (-s * a0) % p
    return b


def seval(f, xs):
    cache = {}

    def pw(j, e):
        key = (j, e)
        if key not in cache:
            if e == 0:
                r = [1] + [0] * (ORD - 1)
            elif e > 0:
                r = smul(pw(j, e - 1), xs[j])
            else:
                r = smul(pw(j, e + 1), pw(j, -1) if e != -1 else sinv(xs[j]))
                if e == -1:
                    r = sinv(xs[j])
            cache[key] = r
        return cache[key]
    out = [0] * ORD
    for e, c in f.items():
        t = [c % p] + [0] * (ORD - 1)
        for j, ej in enumerate(e):
            if ej:
                t = smul(t, pw(j, ej))
        out = [(u + v) % p for u, v in zip(out, t)]
    return out


def solve(x0):
    xs = [[v % p] + [0] * (ORD - 1) for v in x0]
    for _ in range(ORD):
        fs = [seval(f, xs) for f in rhs]
        new = []
        for j in range(NV):
            s = [x0[j] % p] + [0] * (ORD - 1)
            for n in range(1, ORD):
                s[n] = fs[j][n - 1] * pow(n, -1, p) % p
            new.append(s)
        xs = new
    return xs


def prolongs(pt):
    k, gam, bet, rho = pt
    x0 = [k, k, I * gam, -I * gam, I * bet, -I * bet, rho, rho, 0]
    xs = solve(x0)
    xv = seval(xi, xs)
    return [xv[j] * factorial(j) % p for j in range(ORD)], xs


P = msolve.parse_input(open(ctl).read(), ctl)
assert P.report.summary() == 'OK' and P.char == p


def ev(d, pt):
    s = 0
    for e, c in d.items():
        t = c
        for v, ex in zip(pt, e):
            t = t * pow(v, ex, p) % p
        s += t
    return s % p


rows = P.polys
Nrows, KCrows = rows[:6], rows[6:10]
R = random.Random(4242)


def rp():
    return [R.randrange(1, p) for _ in range(4)]


base = rp()
Sb, xsb = prolongs(base)
odd_ok = all(Sb[j] == 0 for j in range(1, ORD, 2))
print('p %d seed %d: odd X^j Xi_4 (j = 1..11) vanish at a random Fix point: %s; even values nonzero: %s'
      % (p, seed, odd_ok, all(Sb[j] for j in range(2, ORD, 2))))
ok = odd_ok
for idx, j in enumerate(range(2, ORD, 2)):
    r0 = ev(Nrows[idx], base + [0]) * pow(Sb[j], -1, p) % p
    expo = []
    for var in range(4):
        q = list(base); q[var] = G * q[var] % p
        Sq, _ = prolongs(q)
        rq = ev(Nrows[idx], q + [0]) * pow(Sq[j], -1, p) % p
        ratio = rq * pow(r0, -1, p) % p
        e = next((e for e in range(-200, 201) if pow(G, e % (p - 1), p) == ratio), None)
        expo.append(e)
    a, b, c, d = expo
    C = r0 * pow(pow(base[0], a % (p - 1), p) * pow(base[1], b % (p - 1), p) * pow(base[2], c % (p - 1), p), -1, p) % p
    fresh_ok = True
    for _ in range(3):
        q = rp()
        Sq, _ = prolongs(q)
        lhs = ev(Nrows[idx], q + [0])
        rhs_ = C * pow(q[0], a % (p - 1), p) * pow(q[1], b % (p - 1), p) * pow(q[2], c % (p - 1), p) * Sq[j] % p
        fresh_ok &= lhs == rhs_ and Sq[j] != 0
    good = d == 0 and None not in expo and fresh_ok
    ok &= good
    print('  N_%d(file) = %d * k^%s gam^%s bet^%s (rho^%s) * X^%d Xi_4: verified at 3 fresh points: %s'
          % (j, C, a, b, c, d, j, good))
# Killing conditions from the field: X(x0) = tau' * (i * weight * x0), tau' = -rho / (2 bet) (REVIEW.md).  Residual
# res = X(x0) - tau' i W x0 on Fix: res_Q = 0 by the choice of tau'; 2 bet res_K = i KC2; 2 bet k res_g = 2 bet KC1 - gam KC2;
# res_Q1 * i bet = KC3 / (monomial); res_J = KC4 / (monomial).  The monomials are fitted as above and verified.
W = [1, -1, 1, -1, 2, -2, 2, -2, 0]


def residual(q):
    k, gam, bet, rho = q
    x0 = [k, k, I * gam % p, -I * gam % p, I * bet % p, -I * bet % p, rho, rho, 0]
    Fx = [seval(f, [[v] + [0] * (ORD - 1) for v in x0])[0] for f in rhs]
    tau = (-rho) * pow(2 * bet, -1, p) % p
    return [(Fx[j] - tau * I * W[j] * x0[j]) % p for j in range(NV)]


def comps(q):
    k, gam, bet, rho = q
    r = residual(q)
    kc = [ev(d, q + [0]) for d in KCrows]
    return r, kc, [r[6] * I * bet % p, r[8]]          # to compare with kc[2], kc[3] up to monomials


kc_ok = True
for _ in range(3):
    q = rp()
    k, gam, bet, rho = q
    r, kc, _x = comps(q)
    kc_ok &= r[4] == 0 and 2 * bet * r[0] % p == I * kc[1] % p
    kc_ok &= 2 * bet * k * r[2] % p == (2 * bet * kc[0] - gam * kc[1]) % p
fit = []
for which in (2, 3):
    r0, kc0, x0_ = comps(base)
    rat0 = kc0[which] * pow(x0_[which - 2], -1, p) % p
    expo = []
    for var in range(4):
        q = list(base); q[var] = G * q[var] % p
        r1, kc1, x1 = comps(q)
        ratio = kc1[which] * pow(x1[which - 2], -1, p) % p * pow(rat0, -1, p) % p
        expo.append(next((e for e in range(-200, 201) if pow(G, e % (p - 1), p) == ratio), None))
    a, b, c, d = expo
    C = rat0 * pow(pow(base[0], a % (p - 1), p) * pow(base[1], b % (p - 1), p) * pow(base[2], c % (p - 1), p), -1, p) % p
    good = d == 0 and None not in expo
    for _ in range(3):
        q = rp()
        r1, kc1, x1 = comps(q)
        good &= kc1[which] == C * pow(q[0], a % (p - 1), p) * pow(q[1], b % (p - 1), p) * pow(q[2], c % (p - 1), p) * x1[which - 2] % p
    fit.append('KC%d = %d k^%s gam^%s bet^%s x (%s): %s' % (which + 1, C, a, b, c, 'i bet res_Q1' if which == 2 else 'res_J', good))
    kc_ok &= good
print('  Killing conditions vs the residual X(x0) - tau i W x0: res_Q = 0, 2 bet res_K = i KC2, 2 bet k res_g = '
      '2 bet KC1 - gam KC2 (3 points); %s: %s' % ('; '.join(fit), kc_ok))
ok &= kc_ok
print('VERDICT:', 'the file equations are X^j Xi_4 on Fix up to monomial units; odd ones vanish' if ok else 'MISMATCH')
sys.exit(0 if ok else 1)
