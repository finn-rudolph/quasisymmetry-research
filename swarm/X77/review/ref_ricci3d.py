"""Referee 3D Ricci checks of X77's sharpness models (independent code, direct Christoffel formula).

Every metric is written in coordinates (I, x1, x2) as g = N^2 dI^2 + q_ab (dx^a + A^a dI)(dx^b + A^b dI), with the
tangential shift A given by the lane's formulas. The flux-normal Ricci components Ric(nu, d_a) are evaluated at
random points with mpmath at 60 digits. Where the lane's claim holds for every choice of a free function (the mean
shift e, the I-dependent amplitude, the free functions l, j), the free function is replaced by an arbitrary one.
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
random.seed(77)


def ricci_at(g, X, pt):
    """Ricci tensor at a point: derivatives of g are taken symbolically, then evaluated numerically."""
    n = 3
    sub = {X[i]: pt[i] for i in range(n)}
    def ev(e):
        if e.is_number:
            return mp.mpf(sp.N(e, 70))
        return mp.mpf(sp.lambdify(X, e, 'mpmath')(*[mp.mpf(sp.N(v, 70)) for v in pt]))
    g0 = mp.matrix(n, n)
    dg = [mp.matrix(n, n) for _ in range(n)]
    ddg = [[mp.matrix(n, n) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            e = g[i, j]
            g0[i, j] = g0[j, i] = ev(e)
            for a in range(n):
                ea = sp.diff(e, X[a])
                dg[a][i, j] = dg[a][j, i] = ev(ea)
                for b in range(a, n):
                    eab = sp.diff(ea, X[b])
                    v = ev(eab)
                    ddg[a][b][i, j] = ddg[a][b][j, i] = v
                    ddg[b][a][i, j] = ddg[b][a][j, i] = v
    gi = mp.inverse(g0)
    # Christoffel of the first kind and its derivative
    def G1(a, b, c):  # Gamma_{a b c} = (d_b g_ac + d_c g_ab - d_a g_bc)/2
        return (dg[b][a, c] + dg[c][a, b] - dg[a][b, c])/2
    def dG1(e, a, b, c):
        return (ddg[e][b][a, c] + ddg[e][c][a, b] - ddg[e][a][b, c])/2
    dgi = [-gi*dg[e]*gi for e in range(n)]
    Gam = [[[sum(gi[k, a]*G1(a, i, j) for a in range(n)) for j in range(n)] for i in range(n)] for k in range(n)]
    dGam = [[[[sum(dgi[e][k, a]*G1(a, i, j) + gi[k, a]*dG1(e, a, i, j) for a in range(n))
               for j in range(n)] for i in range(n)] for k in range(n)] for e in range(n)]
    Ric = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += dGam[k][k][i][j] - dGam[j][k][i][k]
                for m in range(n):
                    s += Gam[k][k][m]*Gam[m][i][j] - Gam[k][j][m]*Gam[m][i][k]
            Ric[i, j] = s
    return g0, Ric


def adm_metric(Nsq, q, A):
    """g in coordinates (I, x1, x2) with lapse^2 Nsq, leaf metric q (2x2) and shift A (2-vector)."""
    g = sp.zeros(3, 3)
    qA = q*A
    g[0, 0] = Nsq + (A.T*q*A)[0, 0]
    for a in range(2):
        g[0, a+1] = g[a+1, 0] = qA[a]
        for b in range(2):
            g[a+1, b+1] = q[a, b]
    return g


def flux_normal(g0, Ric):
    """Ric(nu, d_a) for a = 1, 2 with nu the unit normal to I = const (nu ~ g^{-1} dI)."""
    gi = mp.inverse(g0)
    nu = [gi[i, 0] for i in range(3)]
    nn = mp.sqrt(gi[0, 0])
    return [sum(nu[i]*Ric[i, a] for i in range(3))/nn for a in (1, 2)]


def report(name, vals, keep, drop):
    big = max(abs(v[drop]) for v in vals)
    small = max(abs(v[keep]) for v in vals)
    print(f"{name}: max |retained| = {mp.nstr(small, 5)}, max |omitted| = {mp.nstr(big, 5)}")
    assert small < mp.mpf(10)**-40, name
    assert big > mp.mpf(10)**-3, name


I, u, t = sp.symbols("I u t", real=True)
X = (I, u, t)
e_free = sp.Rational(1, 3)*sp.sin(u)*(1 + I) + I**2*sp.cos(2*u)   # arbitrary mean shift coefficient
amp = 1 + I                                                       # arbitrary I-dependent amplitude


def pts(rng_I, n=4):
    return [(sp.Rational(random.randint(*rng_I), 1000), sp.Rational(random.randint(1, 6283), 1000),
             sp.Rational(random.randint(1, 6283), 1000)) for _ in range(n)]


# flux_tori.md shell 1: retain Ric(nu, d_t)
eps = sp.Rational(1, 2) + I
b = 2 + I/4 + eps*sp.cos(u)
l = 1/sp.sqrt(b)
Nn = l
w = amp*l**2*sp.exp(-sp.I*u)
modev = [sp.re(sp.expand_complex(sp.exp(sp.I*t)*w)), sp.re(sp.expand_complex(-b*sp.exp(sp.I*t)*w))]
for e in (sp.Integer(0), e_free):
    A = sp.Matrix([e/b + modev[0], modev[1]])
    g = adm_metric(Nn**2, sp.diag(1, l**2), A)
    vals = [flux_normal(*ricci_at(g, X, p)) for p in pts((10, 240))]
    report(f"shell 1 (e={'0' if e == 0 else 'free'})", vals, keep=1, drop=0)

# flux_tori.md shell 2: retain Ric(nu, d_u)
Nn = 1 + eps*sp.cos(u)
b = 1/Nn
w = amp*Nn**3*sp.exp(-sp.I*(u + eps*sp.sin(u)))
modev = [sp.re(sp.expand_complex(sp.exp(sp.I*t)*w)), sp.re(sp.expand_complex(-b*sp.exp(sp.I*t)*w))]
for e in (sp.Integer(0), e_free):
    A = sp.Matrix([e/b + modev[0], modev[1]])
    g = adm_metric(Nn**2, sp.diag(1, 1), A)
    vals = [flux_normal(*ricci_at(g, X, p)) for p in pts((10, 240))]
    report(f"shell 2 (e={'0' if e == 0 else 'free'})", vals, keep=0, drop=1)

# smooth_core.md: coordinates (I, theta, t), retain the meridional component Ric(nu, d_theta)
th = u
R = sp.Integer(2)
r = sp.sqrt(2*I)
lt = R + r*sp.cos(th)
F = sp.sqrt(R**2 - 2*I)
bb = r/lt
q = sp.diag(r**2, lt**2)
# phase: (2F/r) sin th - F * int_0^th dsig/(R + r cos sig); closed form for the integral (|th| < pi branch is enough
# for derivatives at interior points: use the antiderivative 2/sqrt(R^2-r^2) atan(sqrt((R-r)/(R+r)) tan(th/2)))
intg = 2/sp.sqrt(R**2 - r**2)*sp.atan(sp.sqrt((R - r)/(R + r))*sp.tan(th/2))
for (Iv, tv) in ((sp.Rational(1, 50), sp.Rational(7, 10)), (sp.Rational(3, 40), sp.Rational(-21, 10))):
    assert abs(sp.N((sp.diff(intg, th) - 1/lt).subs({I: Iv, th: tv}), 50)) < 1e-45
phase = 2*F/r*sp.sin(th) - F*intg
# Re(e^{it} w) with w = amp e^{i phase}/l is amp cos(t + phase)/l
rew = amp*sp.cos(t + phase)/lt
# d_u = (1/r) d_theta in (theta, t) components; mode vector Re(e^{it} w) (d_u - (b/F) d_t)
modev = [rew/r, -(bb/F)*rew]
for e in (sp.Integer(0), e_free):
    A = sp.Matrix([modev[0], e/F + modev[1]])
    g = adm_metric(1/r**2, q, A)
    P = [(sp.Rational(random.randint(20, 300), 1000), sp.Rational(random.randint(-2900, 2900), 1000),
          sp.Rational(random.randint(1, 6283), 1000)) for _ in range(4)]
    vals = [flux_normal(*ricci_at(g, X, p)) for p in P]
    report(f"smooth core (e={'0' if e == 0 else 'free'})", vals, keep=0, drop=1)

# pressure_core.md: retain Ric(nu, K) for arbitrary l(r,theta), j(r,theta) with N = l/r; here l j chosen so that
# xi (d_theta xi = F l j) has closed form. F(I) arbitrary.
Fp = 1 + I/3
lp = 1 + r*sp.cos(th) + r**2/5
jp = 1/(1 + r**2*sp.sin(th)**2/7)  # j is free in the curvature claim; l*j must integrate
# choose instead j = 1 to get closed form xi; keep a second variant with j = (1 + r cos th)^-1 * (1+r^2) etc.
variants = [(lp, sp.Integer(1)), (1 + r*sp.cos(th), (1 + r**2)/(1 + r*sp.cos(th)))]
for (lv, jv) in variants:
    xi = sp.integrate(sp.expand(Fp*lv*jv), th)
    assert sp.simplify(sp.diff(xi, th) - Fp*lv*jv) == 0
    m = r/(Fp*lv**2)
    imw = amp*r**2*lv**2*sp.sin(t - xi)   # Im(e^{it} w), w = amp r^2 l^2 e^{-i xi}
    du = 1/(r*lv*jv)  # d_u = du * d_theta
    modev = [imw*du, -m*imw]
    q = sp.diag(lv**2*r**2*jv**2, lv**2)
    g = adm_metric(lv**2/r**2, q, sp.Matrix(modev))
    P = [(sp.Rational(random.randint(20, 200), 1000), sp.Rational(random.randint(1, 6283), 1000),
          sp.Rational(random.randint(1, 6283), 1000)) for _ in range(4)]
    vals = [flux_normal(*ricci_at(g, X, p)) for p in P]
    report("pressure core (circle component retained)", vals, keep=1, drop=0)

print("ALL REFEREE 3D RICCI CHECKS PASSED")
