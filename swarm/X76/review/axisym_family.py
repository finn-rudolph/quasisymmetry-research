"""Referee check of X76 result.md Section 3 (the axisymmetric family (3)) and of the profile identity (5) on it.

Independent of the lane's cylindrical formulas: everything is computed in Cartesian coordinates (X, Y, Z) with
B = grad(phi) x grad(q) + F(q) grad(phi), grad(phi) = (-Y, X, 0)/R^2, R0 = (-Y, X, 0) the rotation field.
h is an undefined function of x = R^2/2; h'' is replaced by h + c + (2 - v)/x (the ODE that the lane's integral
solves; checked separately in Part B by quadrature at 30 digits).

Checks (c a symbol, and c = 0, 1):
  A1 div B = 0;  A2 B x R0 = grad q;  A3 curl B = -p'(q) R0 - F'(q) B;  A4 force balance J x B = grad p;
  A5 the one system of the brief with C = p'(q) F(q), D = F'(q): u := (C B + grad p x B)/|B|^2 equals p'(q) R0,
     curl B = -u - D B, u.grad|B|^2 = 0, div u = 0;
  A6 axis: q, grad q vanish at (R, Z) = (sqrt(2 x0), 0) and the (R, Z)-Hessian of q is diag(2 + 2 c x0, 2);
  A7 d|B|^2/dR on the midplane at the axis = -2 F0^2 / R^3 != 0 (so |B| varies on small tori);
  A8 c = 1: u = -(1+q) R0 is not Killing (symmetric gradient nonzero at a point near the axis);
  A9 identity (5) on the c = 1 family: tau = 1/(1+q), K = tau u = -R0, F5 = B.K, dPsi = tau dp,
     D = dF5/dPsi; and D != dC/dp (so D = C'(p) would be an extra restriction, as the lane says).
Part B (mpmath, 30 digits): h(x) = int_{x0}^x sinh(x-t) (c + (2 - v(t))/t) dt satisfies h'' - h = c + (2 - v)/x,
h(x0) = h'(x0) = 0, at sample points; and the full force residual of the Cartesian field at off-axis points.
Exit 0 iff all pass; 3 otherwise.
"""
import sys
import sympy as sp
import mpmath as mp

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


X, Y, Z = sp.symbols('X Y Z', real=True)
c, x0, F0 = sp.symbols('c x0 F0', positive=True)
xs = sp.symbols('x', positive=True)
hf = sp.Function('h')
R2 = X**2 + Y**2
xx = R2 / 2
v = sp.cosh(xx - x0)
q = hf(xx) + Z**2 * v
coords = (X, Y, Z)


def grad(f):
    return sp.Matrix([sp.diff(f, s) for s in coords])


def div(V):
    return sum(sp.diff(V[i], coords[i]) for i in range(3))


def curl(V):
    return sp.Matrix([sp.diff(V[2], Y) - sp.diff(V[1], Z),
                      sp.diff(V[0], Z) - sp.diff(V[2], X),
                      sp.diff(V[1], X) - sp.diff(V[0], Y)])


h0, h1, h2, h3 = sp.symbols('h0 h1 h2 h3')


def to_syms(e):
    # write h(x), h'(x), h''(x), h'''(x) at x = R^2/2 as symbols h0..h3
    e = sp.sympify(e).doit()
    rep = {}
    for s in e.atoms(sp.Subs):
        expr = s.args[0]
        order = sum(n for _, n in expr.variable_count) if isinstance(expr, sp.Derivative) else 0
        rep[s] = (h0, h1, h2, h3)[order]
    e = e.xreplace(rep)
    e = e.xreplace({hf(xx): h0})
    if e.atoms(sp.Derivative) or e.atoms(sp.Subs) or e.has(hf):
        raise RuntimeError("unreplaced h-terms in %s" % e)
    return e


g_x = c + (2 - sp.cosh(xs - x0)) / xs
H2 = h0 + g_x.subs(xs, xx)
H3 = h1 + sp.diff(g_x, xs).subs(xs, xx)


def reduce_h(e):
    # replace h'' by h + c + (2 - v)/x and h''' by its derivative, then simplify
    e = to_syms(e).subs({h3: H3}).subs({h2: H2})
    return sp.simplify(e)


def is_zero(e):
    r = reduce_h(e)
    if r == 0:
        return True
    r2 = sp.simplify(sp.expand(sp.expand_trig(r.rewrite(sp.exp))))
    return r2 == 0


Fq = lambda t: sp.sqrt(F0**2 - 8 * t)
pq = lambda t: -c * t - t**2 / 2
dp = lambda t: -c - t          # p'(q)
dF = lambda t: -4 / sp.sqrt(F0**2 - 8 * t)   # F'(q)

gphi = sp.Matrix([-Y, X, 0]) / R2
R0 = sp.Matrix([-Y, X, 0])
gq = grad(q)
B = gphi.cross(gq) + Fq(q) * gphi
J = curl(B)
p = pq(q)

check("A1 div B = 0", is_zero(div(B)))
check("A2 B x R0 = grad q", all(is_zero(e) for e in (B.cross(R0) - gq)))
check("A3 curl B = -p'(q) R0 - F'(q) B", all(is_zero(e) for e in (J + dp(q) * R0 + dF(q) * B)))
check("A4 J x B = grad p", all(is_zero(e) for e in (J.cross(B) - grad(p))))

C = dp(q) * Fq(q)
D = dF(q)
B2 = (B.T * B)[0]
u = (C * B + grad(p).cross(B)) / B2
check("A5a u = (C B + grad p x B)/|B|^2 equals p'(q) R0", all(is_zero(e) for e in (u - dp(q) * R0)))
uu = dp(q) * R0
check("A5b curl B = -u - D B", all(is_zero(e) for e in (J + uu + D * B)))
check("A5c u.grad|B|^2 = 0", is_zero((uu.T * grad(B2))[0]))
check("A5d div u = 0", is_zero(div(uu)))

# A6 axis
Rs, Zs = sp.symbols('R Zc', positive=True)
hx = sp.Function('h')
q_RZ = hx(Rs**2 / 2) + Zs**2 * sp.cosh(Rs**2 / 2 - x0)
ax = {Rs: sp.sqrt(2 * x0), Zs: 0}


def at_axis(e):
    e = e.doit()
    rep = {}
    for s in e.atoms(sp.Subs):
        expr, vars_, pts = s.args
        order = sum(n for _, n in expr.variable_count) if expr.has(sp.Derivative) else 0
        rep[s] = {1: 0, 2: c + 1 / x0}.get(order, s)
    e = e.xreplace(rep).subs(ax)
    e = e.subs(hx(x0), 0)
    return sp.simplify(e)


check("A6a q = 0 on the axis (h(x0) = 0)", at_axis(q_RZ) == 0)
check("A6b grad q = 0 on the axis", at_axis(sp.diff(q_RZ, Rs)) == 0 and at_axis(sp.diff(q_RZ, Zs)) == 0)
HRR, HZZ, HRZ = (at_axis(sp.diff(q_RZ, Rs, 2)), at_axis(sp.diff(q_RZ, Zs, 2)), at_axis(sp.diff(q_RZ, Rs, Zs)))
print("     Hessian of q in (R, Z) on the axis:", HRR, HZZ, HRZ)
check("A6c Hessian diag(2 + 2 c x0, 2), positive definite", sp.simplify(HRR - (2 + 2 * c * x0)) == 0 and HZZ == 2 and HRZ == 0)

# A7 |B|^2 on the midplane, R-derivative at the axis: |B|^2 = (F(q)^2 + q_R^2 + q_Z^2)/R^2
B2_RZ = (Fq(q_RZ)**2 + sp.diff(q_RZ, Rs)**2 + sp.diff(q_RZ, Zs)**2) / Rs**2
dB2 = at_axis(sp.diff(B2_RZ, Rs))
print("     d|B|^2/dR at the axis:", dB2)
check("A7 d|B|^2/dR = -2 F0^2/R^3 at the axis", sp.simplify(dB2 + 2 * F0**2 / (2 * x0)**sp.Rational(3, 2)) == 0)
# cross-check the cylindrical |B|^2 against the Cartesian one
check("A7' Cartesian |B|^2 = (F^2 + q_R^2 + q_Z^2)/R^2",
      is_zero(B2 - B2_RZ.subs({Rs: sp.sqrt(R2), Zs: Z}).subs(hx, hf)))

# A8 c = 1: strain of u = -(1+q) R0 at a sample point (symbolic h kept; evaluate the h-free part)
u1 = (-(1 + q)) * R0
Du = sp.Matrix(3, 3, lambda i, j: sp.diff(u1[i], coords[j]))
S = (Du + Du.T) / 2
# S = -(grad q R0^T + R0 grad q^T)/2 (R0 is Killing); at a point with grad q != 0 not parallel... it is nonzero
Sexp = -(gq * R0.T + R0 * gq.T) / 2
check("A8a strain of -(1+q) R0 equals -(grad q R0^T + R0 grad q^T)/2", all(is_zero(e) for e in (S - Sexp)))
pt = {X: sp.sqrt(2 * x0), Y: 0, Z: sp.Rational(1, 10)}
val = Sexp.subs(pt).doit()
# grad q at (R, 0, Z): q_Z = 2 Z v != 0 there, R0 = (0, R, 0): S_{yz} = -(R q_Z)/2 != 0
check("A8b strain nonzero off the axis: S_yz = -R q_Z/2 = -sqrt(2 x0) Z", sp.simplify(val[1, 2] + sp.sqrt(2 * x0) * sp.Rational(1, 10)) == 0)

# A9 identity (5) at c = 1 in the flux variable q: tau = 1/(1+q), Psi' = tau p'(q) = -1, F5 = B.K = -B.R0 = -F(q)
qq = sp.symbols('qq')
cc = {c: 1}
tau = 1 / (1 + qq)
F5 = -Fq(qq)
check("A9a B.R0 = F(q)", is_zero((B.T * R0)[0] - Fq(q)))
dPsi_dq = tau * dp(qq).subs(cc)
D5 = sp.diff(F5, qq) / dPsi_dq
check("A9b D = dF5/dPsi with F5 = tau C, dPsi = tau dp", sp.simplify(D5 - dF(qq)) == 0
      and sp.simplify(tau * (dp(qq) * Fq(qq)).subs(cc) - F5) == 0)
Cp = sp.diff((dp(qq) * Fq(qq)).subs(cc), qq) / dp(qq).subs(cc)
check("A9c D - C'(p) = -F/(1+q) != 0 (D = C'(p) fails here)", sp.simplify(dF(qq) - Cp + Fq(qq) / (1 + qq)) == 0)
check("A9d D = (1/tau) d(tau C)/dp", sp.simplify((sp.diff(tau * (dp(qq) * Fq(qq)).subs(cc), qq) / dp(qq).subs(cc)) / tau - dF(qq)) == 0)

# ---------------------------------------------------------------- Part B: quadrature
mp.mp.dps = 30
for cval in (0, 1):
    x0v = mp.mpf('0.8')
    g = lambda t: cval + (2 - mp.cosh(t - x0v)) / t
    h = lambda xv: mp.quad(lambda t: mp.sinh(xv - t) * g(t), [x0v, xv])
    worst = mp.mpf(0)
    for xv in (mp.mpf('0.7'), mp.mpf('0.85'), mp.mpf('1.1')):
        res = mp.diff(h, xv, 2) - h(xv) - g(xv)
        worst = max(worst, abs(res))
    check("B1 c=%d: h'' - h = c + (2-v)/x at 3 points (max %s)" % (cval, mp.nstr(worst, 3)), worst < mp.mpf(10)**-15)
    check("B2 c=%d: h(x0) = h'(x0) = 0, h''(x0) = c + 1/x0" % cval,
          abs(h(x0v)) < 1e-25 and abs(mp.diff(h, x0v)) < 1e-15 and abs(mp.diff(h, x0v, 2) - (cval + 1 / x0v)) < 1e-12)

    F0v = mp.mpf(2)

    def Bnum(P):
        Xv, Yv, Zv = P
        R2v = Xv**2 + Yv**2
        xv = R2v / 2
        vv = mp.cosh(xv - x0v)
        hp = mp.diff(h, xv)
        qv = h(xv) + Zv**2 * vv
        gqv = [Xv * (hp + Zv**2 * mp.sinh(xv - x0v)), Yv * (hp + Zv**2 * mp.sinh(xv - x0v)), 2 * Zv * vv]
        gph = [-Yv / R2v, Xv / R2v, 0]
        cr = [gph[1] * gqv[2] - gph[2] * gqv[1], gph[2] * gqv[0] - gph[0] * gqv[2], gph[0] * gqv[1] - gph[1] * gqv[0]]
        Fv = mp.sqrt(F0v**2 - 8 * qv)
        return [cr[i] + Fv * gph[i] for i in range(3)], qv

    def pnum(a, b2, cz):
        _, qv = Bnum((a, b2, cz))
        return -cval * qv - qv**2 / 2

    mp.mp.dps = 25
    P = (mp.mpf('1.2'), mp.mpf('0.3'), mp.mpf('0.15'))

    def comp(i):
        return lambda a, b, cz: Bnum((a, b, cz))[0][i]
    dB = [[mp.diff(comp(i), P, tuple(1 if k == j else 0 for k in range(3))) for j in range(3)] for i in range(3)]
    b, _ = Bnum(P)
    curlB = [dB[2][1] - dB[1][2], dB[0][2] - dB[2][0], dB[1][0] - dB[0][1]]
    jxb = [curlB[1] * b[2] - curlB[2] * b[1], curlB[2] * b[0] - curlB[0] * b[2], curlB[0] * b[1] - curlB[1] * b[0]]
    gp = [mp.diff(pnum, P, tuple(1 if k == j else 0 for k in range(3))) for j in range(3)]
    fres = max(abs(jxb[i] - gp[i]) for i in range(3))
    dv = abs(dB[0][0] + dB[1][1] + dB[2][2])
    check("B3 c=%d: numerical force residual %s, div B %s at an off-axis point" % (cval, mp.nstr(fres, 3), mp.nstr(dv, 3)),
          fres < mp.mpf(10)**-8 and dv < mp.mpf(10)**-8)
    mp.mp.dps = 30

print("ALL PASS" if ok else "SOME CHECK FAILED (see FAIL lines); no conclusion")
sys.exit(0 if ok else 3)
