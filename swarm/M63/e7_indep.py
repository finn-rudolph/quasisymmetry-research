"""M63 e7: independent exact check (over Q, (h, g, s) and the invariant 3-jet symbolic) of the first- and
second-generation columns of the invariant stage-10 system, straight from the definitions.  No code of M16/M21/M40.

System: chi harmonic, B = grad chi, div u = 0, [u, B] = (u.grad)B - (B.grad)u = 0, u.B = 1;  Psi = Delta(u.grad|B|^2).
Background: the invariant jet through level 3 in axis-type normal form (P = u11 = 0), level-3 part general
(4 parameters after the level-3 equations).  For a level-8 kernel element delta_8 in ker T_9 the level-9 response
delta_9 is found by solving the linearised level-9 equations (constant rational matrix, right-hand side polynomial in
h, g, s; python-flint fmpq rref), and the degree-6 part of D Psi[delta_8 + delta_9] is expanded with sympy.
Compared with the formulas read off M40's engine (NOTES.md item 5): the nine z-type coefficients.
(The z-free coefficients depend on the choice of delta_9 modulo the level-9 kernel and are not compared.)
usage: swarm/sw run M63 swarm/M63/e7_indep.py
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import time
import sympy as sp
from flint import fmpq_mat, fmpq

t0 = time.time()
x, y, z, h, g, s = sp.symbols('x y z h g s', real=True)
V = (x, y, z)
u12 = h - g / 2
u21 = 2 * s - h + g / 2


def grad(f):
    return [sp.diff(f, v) for v in V]


def lap(f):
    return sum(sp.diff(f, v, 2) for v in V)


def dotv(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def adv(a, b):
    """(a . grad) b for a vector field b"""
    return [sum(a[j] * sp.diff(b[i], V[j]) for j in range(3)) for i in range(3)]


def hom(expr, d):
    P = sp.Poly(sp.expand(expr), x, y, z)
    return sum(c * x ** i * y ** j * z ** k for (i, j, k), c in P.terms() if i + j + k == d)


def coeffs(expr):
    return {m: c for m, c in sp.Poly(sp.expand(expr), x, y, z).terms() if c != 0}


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def mono(m):
    return x ** m[0] * y ** m[1] * z ** m[2]


# ---------------------------------------------------------------- background through level 3 (invariant jets)
chi2 = h * x * y + x * z
u1 = [u12 * y + z, u21 * x, -x]
ca = sp.symbols('a0:6', real=True)
cb = sp.symbols('b0:10', real=True)
m3 = [m for m in mons(3) if (m[1] + m[2]) % 2 == 1]
chi3 = sum(c * mono(m) for c, m in zip(ca, m3))
m2o = [m for m in mons(2) if (m[1] + m[2]) % 2 == 1]
m2e = [m for m in mons(2) if (m[1] + m[2]) % 2 == 0]
u2 = [sum(c * mono(m) for c, m in zip(cb[0:2], m2o)), sum(c * mono(m) for c, m in zip(cb[2:6], m2e)),
      sum(c * mono(m) for c, m in zip(cb[6:10], m2e))]
ub = [u1[i] + u2[i] for i in range(3)]
ub[2] = ub[2] + 1
chib = z + chi2 + chi3
Bb = grad(chib)
eqs = [lap(chi3)]
eqs += list(coeffs(hom(sum(sp.diff(ub[i], V[i]) for i in range(3)), 1)).values())
br = [a_ - b_ for a_, b_ in zip(adv(ub, Bb), adv(Bb, ub))]
for i in range(3):
    eqs += list(coeffs(hom(br[i], 1)).values())
eqs += list(coeffs(hom(dotv(ub, Bb), 2)).values())
sol = sp.solve([e for e in eqs if e != 0], list(ca) + list(cb), dict=True)[0]
chi3 = sp.expand(chi3.subs(sol))
u2 = [sp.expand(c.subs(sol)) for c in u2]
free3 = sorted(set().union(*[e.free_symbols for e in [chi3] + u2]) - {x, y, z, h, g, s}, key=str)
ub = [u1[0] + u2[0], u1[1] + u2[1], 1 + u1[2] + u2[2]]
chib = z + chi2 + chi3
Bb = grad(chib)
q = 2 * sp.Poly(u2[2], x, y, z).coeff_monomial(x ** 2)
print('background 3-jet: %d free level-3 parameters %s; q = 2[x^2]u_z = %s' % (len(free3), free3, sp.factor(q)), flush=True)
# level <= 3 equations hold
assert sp.expand(lap(chib)) == 0
assert all(sp.expand(hom(e, d)) == 0 for e in [sum(sp.diff(ub[i], V[i]) for i in range(3))] for d in (0, 1))
br = [a_ - b_ for a_, b_ in zip(adv(ub, Bb), adv(Bb, ub))]
assert all(sp.expand(hom(e, d)) == 0 for e in br for d in (0, 1))
assert all(sp.expand(hom(dotv(ub, Bb) - 1, d)) == 0 for d in (0, 1, 2))
print('level <= 3 equations of the background: OK (%.1fs)' % (time.time() - t0), flush=True)

# ---------------------------------------------------------------- kernel elements
zeta = x + sp.I * y


def Re(n):
    return sp.re(sp.expand(zeta ** n))


def Im(n):
    return sp.im(sp.expand(zeta ** n))


def el_s(psi):
    return sp.Integer(0), [sp.diff(psi, y), -sp.diff(psi, x), sp.Integer(0)]


def el_g(f):
    return f, [sp.Integer(0)] * 3


def el_kk(k):
    return z * k, [z * sp.diff(k, x), z * sp.diff(k, y), -k]


def add_el(a, b, cb_=1):
    return sp.expand(a[0] + cb_ * b[0]), [sp.expand(a[1][i] + cb_ * b[1][i]) for i in range(3)]


Re_s = {n: sp.expand(Re(n)) for n in range(1, 10)}
Im_s = {n: sp.expand(Im(n)) for n in range(1, 10)}
assert Re_s[2] == x ** 2 - y ** 2 and Im_s[3] == 3 * x ** 2 * y - y ** 3


def dpsi(dchi, du):
    """D Psi at the background in the direction (dchi, du): Delta(du . grad F + u . grad(2 B . grad dchi))"""
    F = dotv(Bb, Bb)
    dF = 2 * dotv(Bb, grad(dchi))
    return dotv(du, grad(F)) + dotv(ub, grad(dF))


# ---------------------------------------------------------------- first generation (H1), level 9 -> stage 10
def first_gen(el, n):
    dchi, du = el
    return sp.expand(lap(hom(dpsi(dchi, du), n - 1)))


ok = True
for j in range(0, 10, 2):
    psi = x ** (9 - j) * y ** j
    ok &= sp.expand(first_gen(el_s(psi), 9) - 2 * sp.diff(sp.diff(psi, x, 2) + sp.diff(psi, y, 2), y)) == 0
ok &= first_gen(el_g(Im_s[9]), 9) == 0
k8 = Re_s[8]
ok &= sp.expand(first_gen(el_kk(k8), 9) - 8 * (h + s) * sp.diff(k8, x, y)) == 0
print('H1 (first generation, n = 9): T(s(psi)) = 2 d_y Lap_2 psi, T(g(f)) = 0, T(kk(k)) = 8 (h+s) k_xy: %s (%.1fs)'
      % (ok, time.time() - t0), flush=True)

# ---------------------------------------------------------------- level-9 response and second generation
M9 = mons(9)
M8 = mons(8)
M7 = mons(7)
nX, nw = len(M9), len(M8)
unk = [('X', m) for m in M9] + [('w%d' % i, m) for i in range(3) for m in M8]
col = {u_: j for j, u_ in enumerate(unk)}
rows = [('lap', m) for m in M7] + [('div', m) for m in M7] + [('br%d' % i, m) for i in range(3) for m in M7] \
    + [('dot', m) for m in M8]
rix = {r_: i for i, r_ in enumerate(rows)}
A = {}


def addA(r_, c_, v):
    if v:
        A[(rix[r_], col[c_])] = A.get((rix[r_], col[c_]), 0) + v


def dmon(m, k):
    if m[k] == 0:
        return None, 0
    mm = list(m); mm[k] -= 1
    return tuple(mm), m[k]


for m in M9:                       # unknown X = monomial m
    for k in range(3):             # Laplace
        m1, c1 = dmon(m, k)
        if m1:
            m2, c2 = dmon(m1, k)
            if m2:
                addA(('lap', m2), ('X', m), c1 * c2)
    mz, cz = dmon(m, 2)
    if mz:
        addA(('dot', mz), ('X', m), cz)                    # d_z X in the dot equation
        for i in range(3):                                 # d_z d_i X in the bracket
            mi, ci = dmon(mz, i)
            if mi:
                addA(('br%d' % i, mi), ('X', m), cz * ci)
for i in range(3):
    for m in M8:                   # unknown w_i = monomial m
        mi, ci = dmon(m, i)
        if mi:
            addA(('div', mi), ('w%d' % i, m), ci)
        mz, cz = dmon(m, 2)
        if mz:
            addA(('br%d' % i, mz), ('w%d' % i, m), -cz)    # - d_z w_i
        if i == 2:
            addA(('dot', m), ('w2', m), 1)


def response(el8):
    """a solution (X, w) of the linearised level-9 equations for the level-8 element el8, or None if unsolvable"""
    f8, w7 = el8
    dB = grad(f8)
    # known parts: bracket (degree 7) and dot (degree 8) with the 2-jet of the background
    u_bg = [u1[0], u1[1], 1 + u1[2]]
    B_bg = grad(z + chi2)
    brk = [sp.expand(a_ - b_ + c_ - d_) for a_, b_, c_, d_ in
           zip(adv(u_bg, dB), adv(dB, u_bg), adv(w7, B_bg), adv(B_bg, w7))]
    dotk = sp.expand(dotv(w7, B_bg) + dotv(u_bg, dB))
    rhs = {}
    for i in range(3):
        for m, c in coeffs(hom(brk[i], 7)).items():
            rhs[rix[('br%d' % i, m)]] = -c
    for m, c in coeffs(hom(dotk, 8)).items():
        rhs[rix[('dot', m)]] = -c
    # decompose the right-hand side by monomials in (h, g, s)
    pm = {}
    for r_, c in rhs.items():
        for mon, cc in sp.Poly(c, h, g, s).terms():
            pm.setdefault(mon, {})[r_] = cc
    pmons = sorted(pm)
    nr, nc = len(rows), len(unk)
    ent = [[fmpq(0)] * (nc + len(pmons)) for _ in range(nr)]
    for (i_, j_), v in A.items():
        ent[i_][j_] = fmpq(int(v))
    for k_, mon in enumerate(pmons):
        for r_, cc in pm[mon].items():
            cc = sp.Rational(cc)
            ent[r_][nc + k_] = fmpq(int(cc.p), int(cc.q))
    Mx = fmpq_mat(nr, nc + len(pmons), [e for row_ in ent for e in row_])
    R, rk = Mx.rref()
    # pivots
    sols = [[sp.Integer(0)] * nc for _ in pmons]
    r_ = 0
    for i_ in range(rk):
        j_ = next(j for j in range(nc + len(pmons)) if R[i_, j] != 0)
        if j_ >= nc:
            return None                       # inconsistent: the element is not in ker T_9
        for k_ in range(len(pmons)):
            v = R[i_, nc + k_]
            if v != 0:
                sols[k_][j_] = sp.Rational(int(v.p), int(v.q))
    X = sp.Integer(0)
    w = [sp.Integer(0)] * 3
    for k_, mon in enumerate(pmons):
        pf = h ** mon[0] * g ** mon[1] * s ** mon[2]
        for j_, v in enumerate(sols[k_]):
            if v != 0:
                nm, m = unk[j_]
                if nm == 'X':
                    X += pf * v * mono(m)
                else:
                    i = int(nm[1])
                    w[i] = w[i] + pf * v * mono(m)
    # verify the linearised level-9 equations for (f8 + X, w7 + w) directly
    dchi = f8 + X
    du = [w7[i] + w[i] for i in range(3)]
    assert sp.expand(lap(X)) == 0
    assert sp.expand(hom(sum(sp.diff(du[i], V[i]) for i in range(3)), 7)) == 0
    dBt = grad(dchi)
    brt = [sp.expand(a_ - b_ + c_ - d_) for a_, b_, c_, d_ in
           zip(adv(u_bg, dBt), adv(dBt, u_bg), adv(du, B_bg), adv(B_bg, du))]
    assert all(hom(e, 7) == 0 for e in brt)
    assert hom(sp.expand(dotv(du, B_bg) + dotv(u_bg, dBt)), 8) == 0
    return X, w


def second_gen(el8):
    r_ = response(el8)
    if r_ is None:
        return None
    X, w = r_
    f8, w7 = el8
    expr = dpsi(f8 + X, [w7[i] + w[i] for i in range(3)])
    return coeffs(lap(hom(expr, 8)))


ZT = [(5, 0, 1), (3, 2, 1), (1, 4, 1), (3, 1, 2), (1, 3, 2), (3, 0, 3), (1, 2, 3), (1, 1, 4), (1, 0, 5)]
ZF = [(5, 1, 0), (3, 3, 0), (1, 5, 0)]


def report(name, el8, expected):
    c = second_gen(el8)
    if c is None:
        print('%s: the level-9 equations are NOT solvable (not in ker T_9)' % name, flush=True)
        return
    other = [m for m in c if m not in ZT + ZF and sp.simplify(c[m]) != 0]
    good = all(sp.simplify(sp.expand(c.get(m, 0) - expected.get(m, 0))) == 0 for m in ZT)
    print('%s: z-type coefficients equal the formula of NOTES item 5: %s; non-invariant monomials: %s (%.1fs)'
          % (name, good, other, time.time() - t0), flush=True)
    if not good:
        for m in ZT:
            print('    %s: %s  (expected %s)' % (m, sp.factor(c.get(m, 0)), expected.get(m, 0)))


def zpoly(pol, zexp):
    """coefficient dict of pol(x, y) * z^zexp"""
    return {(m[0], m[1], zexp): c for m, c in coeffs(pol).items()}


G_el = el_g(Im_s[8])
SH_el = el_s(Re_s[8])
SB_el = el_s(x ** 8)
K_el = add_el(el_kk(Re_s[7]), el_s(-(h + s) * (x ** 2 + y ** 2) * Re_s[6]))
report('G = g(Im z^8)', G_el, zpoly(2688 * s * Re_s[5], 1))
report('SH = s(Re z^8)', SH_el, zpoly(2688 * (2 * h + s) * Re_s[5], 1))
report('SB = s(x^8)', SB_el, zpoly(-336 * g * x ** 5, 1))
F8_el = add_el((sp.expand((2 * h + s) * G_el[0]), [sp.Integer(0)] * 3), SH_el, -s)
report('F8 = (2h+s) G - s SH', F8_el, {})
alpha = 1344 * h ** 2 - 504 * h * g - 6720 * h * s + 1344 * g * s + 2688 * s ** 2 - 168
expK = zpoly((-1344 * q + alpha) * Re_s[5] - 2688 * h * (h + 2 * s) * x ** 5 + 13440 * h * (h + 2 * s) * x * y ** 4, 1)
expK.update(zpoly(1680 * h * Im_s[4], 2))
report('K = kk(Re z^7) + s(-(h+s) r^2 Re z^6)', K_el, expK)
# a non-free direction as a negative control: the level-9 equations must be unsolvable
report('control s(x^6 y^2) (not in ker T_9)', el_s(x ** 6 * y ** 2), {})
print('done (%.1fs)' % (time.time() - t0))
