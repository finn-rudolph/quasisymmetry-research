"""M134 check 4: M35 Proposition 1 at levels 4 and 6 as a SYMBOLIC Cartesian identity (all jets free).

M35 REVIEW verdict 2 asked for "the Cartesian identity with all jets symbolic (not only at sample points)". This script
does it at a general point x0 of the line, where every jet of the line functions is an indeterminate:

1. M35's engine (pline.LineSystem over the jet ring, verify=True) gives the normal coefficients f_pq of beta, B_x,
   psi up to normal degree 6 (B_x up to 5), as polynomials in the jets at x0 (gauge c_1(x0) = 1).
2. HERE, independently of the engine's series code: the true coefficient of w^p wbar^q of a quantity with gauge labels
   (d, e) is c_pq = c_1^A cbar_1^B f_pq, A + B = d, A - B = p - q - e (definition of the invariants f_pq). At x0
   (c_1 = 1): c_pq = f_pq and d/dx c_pq = D f_pq + (A lambda + B lambdabar) f_pq = D f_pq + (d k + i (p-q-e) h) f_pq,
   with D the derivation of the jet ring (the definition of the jet variables). From these we build the REAL
   Cartesian fields B_x, B_y, B_z, psi as polynomials in (y, z) at x = x0 together with their first x-derivatives
   (all that a first-order system needs at x = x0).
3. HERE, in real Cartesian components (no complex notation): the residuals
       R1 = F curl B + P(psi) (B + grad psi x B) + l(psi) F B,   R2 = div B,   R3 = B.grad psi,
       Qn = (B + grad psi x B).grad F,      F = |B|^2,  P(psi) = sum_j P~_j (psi - psi_0)^j / j!  (b = 1 at x0).
4. Checks, as exact identities in the jet ring modulo Q (1 + a^2) = 1, K KI = 1:
   R2, R3, R1_x vanish through normal degree 5; R1_y + i R1_z vanishes at degrees 0, 2 and in the solved slots
   (p <= q) at degree 4; Qn vanishes at degree 1; at degree 3 its w^2 wbar coefficient is E4_re21 (+ 0 i) and its
   w^3 coefficient 0; at degree 5 its w^3 wbar^2 coefficient is E6_re32 (+ 0 i), its w^4 wbar coefficient
   E6_re41 + i E6_im41, its w^5 coefficient 0.
Since x0 is a general point (no relation among the jets is imposed), the identities hold as identities of functions
on the line: E4 and the three E6 of M35 Prop. 1 are exactly Taylor-coefficient components of (F u).grad F of the
field whose lower coefficients are slaved by the other equations.
"""
import sys, os, time, resource
from fractions import Fraction
from math import comb, factorial
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M35'))
from pline import make_base, LineSystem, fq

t0 = time.time()
def log(*a):
    print('[%6.1fs]' % (time.time() - t0), *a, flush=True)

NL = int(sys.argv[1]) if len(sys.argv) > 1 else 6
assert NL % 2 == 0 and NL >= 4
B = make_base(nk=NL + 2, na=NL + 2, nq=NL + 1, nprof=NL + 2)
L = LineSystem(B, verbose=False, verify=True)
for n in range(1, NL + 1):
    L.solve(n)
log('peak RSS so far %.2f GB;' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6), 'engine run to level', NL, '(verify=True); conditions:', {k: len(v) for k, v in L.cond.items()})
Z = B.zero
red = B.red

# ---- real polynomials in (y, z) with jet-ring coefficients: dict {(i, j): poly} ---------------------------------------
def padd(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out[k] + v if k in out else v
    return {k: v for k, v in out.items() if not v.is_zero()}

def pscal(f, c):
    c = fq(c) if not hasattr(c, 'degrees') else c
    return {k: v * c for k, v in f.items()}

def pneg(f):
    return {k: -v for k, v in f.items()}

def pmul(f, g, N):
    out = {}
    for (i1, j1), v1 in f.items():
        for (i2, j2), v2 in g.items():
            if i1 + j1 + i2 + j2 <= N:
                k = (i1 + i2, j1 + j2)
                t = v1 * v2
                out[k] = out[k] + t if k in out else t
    return {k: red(v) for k, v in out.items() if not red(v).is_zero()}

def pdy(f):
    return {(i - 1, j): v * i for (i, j), v in f.items() if i >= 1}

def pdz(f):
    return {(i, j - 1): v * j for (i, j), v in f.items() if j >= 1}

def ptrunc(f, N):
    return {k: v for k, v in f.items() if sum(k) <= N}

def pdeg(f, n):
    return {k: v for k, v in f.items() if sum(k) == n}

# (y + i z)^p (y - i z)^q as (real part, imaginary part), integer coefficients
_wp = {}
def wpq(p, q):
    if (p, q) not in _wp:
        c = {(0, 0): (Fraction(1), Fraction(0))}
        def mult(c, s):          # multiply by (y + s i z)
            out = {}
            for (i, j), (a, b) in c.items():
                for (di, dj, fr, fi) in ((1, 0, 1, 0), (0, 1, 0, s)):
                    k = (i + di, j + dj)
                    re, im = a * fr - b * fi, a * fi + b * fr
                    o = out.get(k, (Fraction(0), Fraction(0)))
                    out[k] = (o[0] + re, o[1] + im)
            return out
        for _ in range(p):
            c = mult(c, 1)
        for _ in range(q):
            c = mult(c, -1)
        _wp[(p, q)] = ({k: v[0] for k, v in c.items() if v[0]}, {k: v[1] for k, v in c.items() if v[1]})
    return _wp[(p, q)]

def realify(coeffs):
    """sum c_pq w^p wbar^q, c_pq = (re, im) jet polys -> (real part, imaginary part) as (y, z)-polynomials"""
    R, I = {}, {}
    for (p, q), (cr, ci) in coeffs.items():
        wr, wi = wpq(p, q)
        for k, c in wr.items():
            R[k] = R.get(k, Z) + cr * fq(c)
            I[k] = I.get(k, Z) + ci * fq(c)
        for k, c in wi.items():
            R[k] = R.get(k, Z) - ci * fq(c)
            I[k] = I.get(k, Z) + cr * fq(c)
    clean = lambda d: {k: red(v) for k, v in d.items() if not red(v).is_zero()}
    return clean(R), clean(I)

k0, h0 = B.k0, B.h0
def series_parts(S):
    """X^0 and X^1 coefficient dicts {(p, q): (re, im)} of a pline Ser, with the derivative computed here"""
    c0, c1 = {}, {}
    for (p, q), v in S.c.items():
        c0[(p, q)] = (v.re, v.im)
        gre, gim = k0 * S.d, h0 * (p - q - S.e)          # A lambda + B lambdabar = d k + i (p - q - e) h
        dre, dim = B.D(v.re), B.D(v.im)
        c1[(p, q)] = (red(dre + gre * v.re - gim * v.im), red(dim + gre * v.im + gim * v.re))
    return c0, c1

NB = NL      # beta, psi known to normal degree 6, B_x to 5
beta0, beta1 = series_parts(L.beta)
bx0, bx1 = series_parts(L.bx)
ps0, ps1 = series_parts(L.psi)
By, Bz = realify(beta0)
By1, Bz1 = realify(beta1)
Bx, Bxi = realify(bx0)
Bx1, Bx1i = realify(bx1)
Ps, Psi_i = realify(ps0)
Ps1, Ps1i = realify(ps1)
assert not Bxi and not Bx1i and not Psi_i and not Ps1i, 'B_x or psi not real'
log('Cartesian fields built; sizes', {n: sum(len(v) for v in f.values()) for n, f in
                                      (('By', By), ('Bz', Bz), ('Bx', Bx), ('psi', Ps), ('By_x', By1), ('psi_x', Ps1))})
N = NL - 1     # residual degrees checked
Bv, Bv1 = [Bx, By, Bz], [Bx1, By1, Bz1]
F = padd(*(pmul(b, b, N + 1) for b in Bv))
F1 = pscal(padd(*(pmul(b, b1, N) for b, b1 in zip(Bv, Bv1))), 2)
gpsi = [ptrunc(Ps1, N), pdy(Ps), pdz(Ps)]
cross = lambda a, b: [padd(pmul(a[1], b[2], N), pneg(pmul(a[2], b[1], N))),
                      padd(pmul(a[2], b[0], N), pneg(pmul(a[0], b[2], N))),
                      padd(pmul(a[0], b[1], N), pneg(pmul(a[1], b[0], N)))]
Fu = [padd(ptrunc(b, N), c) for b, c in zip(Bv, cross(gpsi, Bv))]
curl = [padd(pdy(Bz), pneg(pdz(By))), padd(pdz(Bx), pneg(Bz1)), padd(By1, pneg(pdy(Bx)))]
curl = [ptrunc(c, N) for c in curl]
delta = {k: v for k, v in Ps.items() if k != (0, 0)}
def profile(name):
    out = {(0, 0): B.var(name + '0')}
    pw = {(0, 0): B.one}
    for j in range(1, N // 2 + 1):
        pw = pmul(pw, delta, N)
        out = padd(out, pscal(pw, B.var('%s%d' % (name, j)) * fq(Fraction(1, factorial(j)))))
    return out
Pp, lp = profile('P'), profile('l')
FB = [pmul(F, b, N) for b in Bv]
R1 = [padd(pmul(F, curl[i], N), pmul(Pp, Fu[i], N), pmul(lp, FB[i], N)) for i in range(3)]
R2 = padd(ptrunc(Bx1, N), pdy(By), pdz(Bz))
R3 = padd(pmul(Bx, Ps1, N), pmul(By, pdy(Ps), N), pmul(Bz, pdz(Ps), N))
gF = [F1, pdy(F), pdz(F)]
Qn = padd(*(pmul(Fu[i], gF[i], N) for i in range(3)))
log('residuals computed')

# ---- (y, z) -> (w, wbar): y = (w + wb)/2, z = (w - wb)/(2i) --------------------------------------------------------
_yz = {}
def yz_in_w(i, j):
    """y^i z^j = sum c (w^p wb^q), complex rational c, as {(p, q): (re, im)}"""
    if (i, j) not in _yz:
        c = {(0, 0): (Fraction(1), Fraction(0))}
        def mult(c, lin):        # lin = {(dp, dq): (re, im)}
            out = {}
            for (p, q), (a, b) in c.items():
                for (dp, dq), (lr, li) in lin.items():
                    k = (p + dp, q + dq)
                    o = out.get(k, (Fraction(0), Fraction(0)))
                    out[k] = (o[0] + a * lr - b * li, o[1] + a * li + b * lr)
            return out
        Y = {(1, 0): (Fraction(1, 2), Fraction(0)), (0, 1): (Fraction(1, 2), Fraction(0))}
        Zl = {(1, 0): (Fraction(0), Fraction(-1, 2)), (0, 1): (Fraction(0), Fraction(1, 2))}   # 1/(2i) = -i/2
        for _ in range(i):
            c = mult(c, Y)
        for _ in range(j):
            c = mult(c, Zl)
        _yz[(i, j)] = c
    return _yz[(i, j)]

def to_w(fre, fim=None):
    """complex (y, z)-polynomial fre + i fim -> {(p, q): (re, im)}"""
    out = {}
    for part, f in ((0, fre), (1, fim or {})):
        for (i, j), v in f.items():
            for k, (cr, ci) in yz_in_w(i, j).items():
                if part == 0:
                    add = (v * fq(cr), v * fq(ci))
                else:                      # i v (cr + i ci) = -ci v + i cr v
                    add = (-v * fq(ci), v * fq(cr))
                o = out.get(k, (Z, Z))
                out[k] = (o[0] + add[0], o[1] + add[1])
    return {k: (red(a), red(b)) for k, (a, b) in out.items()}

ok = True
def iszero_pair(v):
    return B.iszero(v[0]) and B.iszero(v[1])

for name, f in (('div B', R2), ('B.grad psi', R3), ('R1_x', R1[0])):
    W_ = to_w(f)
    bad = sorted(k for k, v in W_.items() if sum(k) <= N and not iszero_pair(v))
    print('%-12s vanishes through normal degree %d: %s' % (name, N, 'OK' if not bad else 'FAIL %s' % bad))
    ok &= not bad
C = to_w(R1[1], R1[2])
bad = sorted(k for k, v in C.items() if not iszero_pair(v) and (sum(k) <= 2 or (sum(k) <= N - 1 and k[0] <= k[1])))
rest = {k: len(v[0]) + len(v[1]) for k, v in C.items() if 4 <= sum(k) <= N - 1 and k[0] > k[1] and not iszero_pair(v)}
print('R1_y + i R1_z vanishes at degrees 0, 2 and in the slots p <= q at degrees 4..%d: %s; unsolved slots '
      '(terms): %s' % (N - 1, 'OK' if not bad else 'FAIL %s' % bad, rest))
ok &= not bad
Qw = to_w(Qn)
E = L.cond
expect = {(1, 0): ((Z, Z), '0')}
for n in range(4, NL + 1, 2):
    m = n // 2
    expect[(n - 1, 0)] = ((Z, Z), '0')
    for p in range(m, n - 1):
        q = n - 1 - p
        nm_re, nm_im = 'E%d_re%d%d' % (n, p, q), 'E%d_im%d%d' % (n, p, q)
        expect[(p, q)] = ((E[nm_re], E[nm_im] if nm_im in E else Z), nm_re + (' + i ' + nm_im if nm_im in E else ''))
for k, ((er, ei), label) in sorted(expect.items(), key=lambda t: (sum(t[0]), t[0])):
    good = True
    for kk, (vr, vi) in ((k, (er, ei)), ((k[1], k[0]), (er, -ei))):
        got = Qw.get(kk, (Z, Z))
        good &= B.iszero(got[0] - vr) and B.iszero(got[1] - vi)
    ok &= good
    print('Qn coefficient of w^%d wbar^%d = %-28s %s' % (k[0], k[1], label, 'OK' if good else 'FAIL'))
others = [k for k, v in Qw.items() if sum(k) <= N and k not in expect and (k[1], k[0]) not in expect
          and not iszero_pair(v)]
print('other Qn coefficients through degree %d vanish: %s' % (N, 'OK' if not others else 'FAIL %s' % others))
ok &= not others
# control: the identity must fail for a perturbed condition
ctl = not B.iszero(Qw[(2, 1)][0] - E['E4_re21'] - B.var('q1'))
print('control (E4 + q1 does not match):', 'OK' if ctl else 'FAIL')
ok &= ctl
log('peak RSS %.2f GB' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
log('SYMBOLIC CARTESIAN IDENTITY, LEVELS 4..%d:' % NL, 'ALL OK' if ok else 'FAILED')
raise SystemExit(0 if ok else 3)
