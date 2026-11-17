"""Independent Cartesian check of the engine (sympy, exact rationals), WITH pressure and NON-symmetric random line data.
The engine's coefficient functions (levels <= 6) and their covariant x-derivatives are evaluated at random rational
jets; this gives polynomial fields B(x,y,z), psi(x,y,z) (total degree <= 6).  The residuals of the Cartesian system
    R1 = F curl B + P(psi)(B + grad psi x B) + l(psi) F B,   R2 = div B,   R3 = B.grad psi,   Qn = (B + grad psi x B).grad F
are expanded: R2, R3, R1_x must vanish through total degree 5; R1_perp through normal degree 2; and Qn at x = 0 must be
    normal degree 1: 0;   degree 3: w^3 -> 0, w^2 wbar -> E4 (real);   degree 5: w^5 -> 0, w^3 wbar^2 -> E6_re32 (real),
    w^4 wbar -> E6_re41 + i E6_im41,
with the engine's closed-form conditions evaluated at the same jets."""
import sys, random
from fractions import Fraction as Fr
import sympy as sp
from pline import *
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)
B = make_base()
L = LineSystem(B, verbose=False)
for n in range(1, 7):
    L.solve(n)
vals = {}
for n in B.names:
    vals[n] = Fr(rng.choice([-3, -2, -1, 1, 2, 3]), rng.randint(1, 3))
vals['K0'] = Fr(rng.randint(1, 3), rng.randint(1, 2))
vals['Q'] = 1 / (1 + vals['a0'] ** 2)
vals['KI'] = 1 / vals['K0']
vals['psi0'] = Fr(0)
for n in B.names:
    if n[0] == 't':
        vals[n] = Fr(0)
vv = [fmpq(vals[n].numerator, vals[n].denominator) for n in B.names]
def ev(f):
    if f.is_zero():
        return sp.Integer(0)
    r = f(*vv)
    return sp.Rational(int(r.p), int(r.q))
NT = 6
x, y, z = sp.symbols('x y z', real=True)
w = y + sp.I * z
wb = y - sp.I * z
def field(S):
    """sum over r, p, q with r + p + q <= NT of (D_cov^r c_pq)(0)/r! x^r w^p wbar^q"""
    out = 0
    cur = S
    for r in range(NT + 1):
        for (p, q), c in cur.c.items():
            if r + p + q <= NT:
                out += (ev(c.re) + sp.I * ev(c.im)) / sp.factorial(r) * x ** r * w ** p * wb ** q
        if r < NT:
            cur = cur.trunc(NT - r - 1).dx()
    return sp.expand(out)
beta = field(L.beta)
Bx = sp.re(field(L.bx)); assert sp.im(field(L.bx)) == 0
psi = field(L.psi); assert sp.im(psi) == 0
psi = sp.re(psi)
By, Bz = sp.re(beta), sp.im(beta)
Bv = sp.Matrix([Bx, By, Bz])
def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])
def curl(V):
    return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x), sp.diff(V[1], x) - sp.diff(V[0], y)])
def tr(f, n=NT):
    """drop the terms of total degree > n"""
    P = sp.Poly(sp.expand(f), x, y, z)
    return sum(c * x ** i * y ** jy * z ** jz for (i, jy, jz), c in P.terms() if i + jy + jz <= n)
def tmul(f, g_):
    return tr(sp.expand(f * g_))
def tdot(U, V):
    return tr(sum(sp.expand(U[i] * V[i]) for i in range(3)))
F = tdot(Bv, Bv)
gp = grad(psi)
gpxB = gp.cross(Bv).applyfunc(tr)
Fu = Bv + gpxB
def profser(letter):
    out, pw = 0, 1
    for k in range(7):
        out += sp.Rational(vals['%s%d' % (letter, k)].numerator, vals['%s%d' % (letter, k)].denominator) * pw / sp.factorial(k)
        pw = tmul(pw, psi)
    return tr(out)
Pp, lp = profser('P'), profser('l')
cB = curl(Bv)
R1 = sp.Matrix([tr(tmul(F, cB[i]) + tmul(Pp, Fu[i]) + tmul(lp, tmul(F, Bv[i]))) for i in range(3)])
R2 = sp.expand(sum(sp.diff(Bv[i], v) for i, v in enumerate((x, y, z))))
R3 = tdot(Bv, gp)
gF = grad(F)
Qn = tdot(Fu, gF)
def coeffs(f, maxtot):
    """dict (r, n) -> polynomial part of x-degree r and normal degree n, for r + n <= maxtot"""
    P = sp.Poly(f, x, y, z)
    out = {}
    for (i, jy, jz), c in P.terms():
        if i + jy + jz <= maxtot:
            out[(i, jy + jz)] = out.get((i, jy + jz), 0) + c * x ** i * y ** jy * z ** jz
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}
ok = True
c2, c3, c1x = coeffs(R2, 5), coeffs(R3, 5), coeffs(R1[0], 5)
print('div B: non-zero parts of total degree <= 5:', sorted(c2)); ok &= not c2
print('B.grad psi: non-zero parts of total degree <= 5:', sorted(c3)); ok &= not c3
print('R1_x: non-zero parts of total degree <= 5:', sorted(c1x)); ok &= not c1x
cy, cz = coeffs(R1[1], 5), coeffs(R1[2], 5)
bad = sorted(k for k in set(cy) | set(cz) if k[1] <= 2)
print('R1_perp: non-zero parts with normal degree <= 2:', bad, '; with normal degree 4 (expected: multiples of E4):', sorted(k for k in set(cy) | set(cz) if k[1] > 2)); ok &= not bad
# Qn at x = 0 in (w, wbar)
W, WB = sp.symbols('W WB')
Q0 = sp.expand(Qn.subs(x, 0).subs({y: (W + WB) / 2, z: (W - WB) / (2 * sp.I)}))
PQ = sp.Poly(Q0, W, WB)
def qc(p, q):
    return sp.nsimplify(PQ.coeff_monomial(W ** p * WB ** q))
E4 = ev(L.cond['E4_re21']); E632 = ev(L.cond['E6_re32']); E641 = ev(L.cond['E6_re41']) + sp.I * ev(L.cond['E6_im41'])
tests = [('Qn(1,0) = 0', qc(1, 0) == 0), ('Qn(3,0) = 0', qc(3, 0) == 0), ('Qn(2,1) = E4', sp.simplify(qc(2, 1) - E4) == 0),
         ('Qn(5,0) = 0', qc(5, 0) == 0), ('Qn(3,2) = E6_re32', sp.simplify(qc(3, 2) - E632) == 0), ('Qn(4,1) = E6_re41 + i E6_im41', sp.simplify(qc(4, 1) - E641) == 0)]
for t, o in tests:
    print('   %-32s %s' % (t, 'OK' if o else 'FAIL')); ok &= bool(o)
print('   values: E4 = %s, E6_re32 = %s' % (E4, E632))
# x-dependence of the level-1 condition: d/dx Qn(2,1) at x = 0 against the covariant derivative of E4
# the redundant component of the perpendicular current equation at normal degree 4: engine against Cartesian
R4 = L.info[('Crest', 5)].get(3, 1)
C0 = sp.expand((R1[1] + sp.I * R1[2]).subs(x, 0).subs({y: (W + WB) / 2, z: (W - WB) / (2 * sp.I)}))
c31 = sp.nsimplify(sp.Poly(C0, W, WB).coeff_monomial(W ** 3 * WB))
eng31 = ev(R4.re) + sp.I * ev(R4.im)
okc = sp.simplify(eng31 - c31) == 0 and sp.simplify(eng31 + sp.Rational(vals['P0'].numerator, vals['P0'].denominator) * E4 / 3) == 0
print('   (C)_4 component (3,1) = -(1/3) P0 E4 (engine = Cartesian = %s): %s' % (c31, 'OK' if okc else 'FAIL'))
print('   P0 = %s, l0 = %s, a0 = %s, K = %s' % (vals['P0'], vals['l0'], vals['a0'], vals['K0']))
print('CARTESIAN CHECK (seed %d):' % seed, 'ALL OK' if ok and okc and E4 != 0 and E632 != 0 and c31 != 0 else 'FAILED')
