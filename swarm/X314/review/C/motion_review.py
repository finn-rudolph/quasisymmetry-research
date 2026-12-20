"""Sub-referee C, X314: independent checks for axial-scale (Theorem F), commuting (G),
conformal, affine, tangent, lines (E).  Exact (sympy) unless marked NUMERIC.

Each block re-derives an identity from the definitions, not from the lane's formulas.
"""
import sys
import random
import sympy as sp
import mpmath as mp


def zero(expr, what):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    for e in entries:
        r = sp.simplify(sp.expand(e))
        if r != 0:
            raise ValueError(f"{what}: nonzero {r}")


# ---------------------------------------------------------------- F (2)
def f_eq2():
    # I(phi_t x) = T * int |L_t B|^2 = I(x) (e^{2ct}(1-Y)+e^{2dt}Y) (derived by hand from
    # B o phi_t = L_t B / f_t; the f_t cancels).  Y(phi_t x) = e^{2dt}Y/(...)
    t, c, d, Y = sp.symbols("t c d Y", real=True)
    fac = sp.exp(2*c*t)*(1-Y)+sp.exp(2*d*t)*Y
    KlogI = sp.diff(sp.log(fac), t).subs(t, 0)
    zero(KlogI-2*(c+(d-c)*Y), "K log I")
    Yt = sp.exp(2*d*t)*Y/fac
    zero(sp.diff(Yt, t).subs(t, 0)-2*(d-c)*Y*(1-Y), "K Y")
    # group law for Y: Y_{t+s} = Y_t o Y_s, exponentials as symbols a=e^{2ct}, b=e^{2dt}
    a1, b1, a2, b2 = sp.symbols("a1 b1 a2 b2", positive=True)
    Yf = lambda a, b, Y0: b*Y0/(a*(1-Y0)+b*Y0)
    zero(sp.cancel(Yf(a1, b1, Yf(a2, b2, Y))-Yf(a1*a2, b1*b2, Y)), "Y group law")
    # tangency: c+dY... c(1-Y)+dY=0 with 0<=Y<1, c!=d  -> d != 0, and c=0 or cd<0
    print("ok  F(2): K log I = 2(c+delta Y), K Y = 2 delta Y(1-Y), group law")


# ---------------------------------------------------------------- F (3),(4)
def f_eq34():
    t, delta, y, s = sp.symbols("t delta y s", real=True)
    lam = sp.exp(2*delta*t)-1
    # From  lam L_B eta = DF (1+lam y) A_t  and  2 delta L_B eta = DF du :
    A_t = lam/(2*delta*(1+lam*y))           # coefficient of du
    # d(u o phi_t) = d/dt A_t (since d/dt log f_t = u o phi_t)
    rate = sp.diff(A_t, t)
    zero(sp.simplify(rate-(1+lam)/(1+lam*y)**2), "(3) second formula")
    # (4): y o phi_t = D(w^2) o phi_t / DF o phi_t
    #   D(w^2) o phi = f^3 e^{2dt} D(w^2),  DF o phi = f^3 e^{2ct}(DF + lam D(w^2))
    yt = (1+lam)*y/(1+lam*y)
    zero(sp.diff(yt, t).subs(t, 0)-2*delta*y*(1-y), "(4) K y")
    # consistency of (3) with the flow of y: u = U(y), d(u o phi) = U'(y o phi) d(y o phi)
    # d(y o phi)/dy = (1+lam)/(1+lam y)^2 -> U'(y o phi_t) = U'(y)
    zero(sp.diff(yt, y)-(1+lam)/(1+lam*y)**2, "(3)-(4) U' invariant")
    # group law of the coefficient of (3): a cocycle in t (L = e^{2 delta t} as a symbol)
    L1, L2 = sp.symbols("L1 L2", positive=True)
    coef = lambda L, yy: L/(1+(L-1)*yy)**2
    yflow = lambda L, yy: L*yy/(1+(L-1)*yy)
    zero(sp.cancel(coef(L1, yflow(L2, y))*coef(L2, y)-coef(L1*L2, y)), "(3) cocycle")
    print("ok  F(3),(4): A_t, d(u o phi_t), y o phi_t, U' invariance, cocycle")


# ---------------------------------------------------------------- F (5),(6)
def f_eq56():
    u, rho, c, delta, al, be, k, rp = sp.symbols("u rho c delta alpha beta k rp")
    d = c+delta
    # (6): differentiate c+delta Y = rho(s) u along K, KY = 2 delta Y(1-Y), Ks = -u/(log T)'
    # 2 delta^2 Y(1-Y) with delta Y = rho u - c :
    Y = (rho*u-c)/delta
    lhs = delta*2*delta*Y*(1-Y)
    zero(sp.expand(lhs-2*(rho*u-c)*(d-rho*u)), "(6) lhs")
    # case y = 1: Ku = -2 delta u + k
    eq = sp.expand(2*(rho*u-c)*(d-rho*u)-(rho*(-2*delta*u+k)-rp*u**2))
    lin = sp.solve(eq.coeff(u, 1), c)   # rho != 0
    assert lin == [-delta] or sp.simplify(lin[0]+delta) == 0  # c=-delta -> d=0
    # case (5): Ku = (2 delta/beta)(u-alpha)(alpha+beta-u)
    Ku = 2*delta/be*(u-al)*(al+be-u)
    eq = sp.expand(2*(rho*u-c)*(d-rho*u)-(rho*Ku-rp*u**2))
    c_sol = sp.solve(eq.coeff(u, 1), c)
    assert len(c_sol) == 1 and sp.simplify(c_sol[0]-delta*al/be) == 0
    const = sp.factor(eq.coeff(u, 0).subs(c, delta*al/be))
    rho_sol = sp.solve(const, rho)
    assert sp.simplify(rho_sol[0]-delta/be) == 0, rho_sol
    # then c + delta Y = rho u gives Y = y
    yv = sp.symbols("yv")
    zero(sp.expand((delta/be)*(al+be*yv)-(delta*al/be)-delta*yv), "Y=y")
    print("ok  F(5),(6): y=1 forces d=0; (5) forces c=delta alpha/beta, rho=delta/beta, Y=y")


# ---------------------------------------------------------------- F (7)
def f_eq7():
    # 1-forms as coefficient vectors in R^3; wedge as antisymmetric matrix
    lam, delta, y, g = sp.symbols("lambda delta y g")
    du = sp.Matrix(sp.symbols("du0:3"))
    dQ = sp.Matrix(sp.symbols("dQ0:3"))
    dg = sp.Matrix(sp.symbols("dg0:3"))
    dz = sp.Matrix([0, 0, 1])
    W = lambda a, b: a*b.T-b*a.T
    A = lam/(2*delta*(1+lam*y))*du
    # d( f^2 (dQ + lam g dz) ) = 0  <=>  2 A^(dQ+lam g dz) + lam dg^dz = 0
    expr = 2*W(A, dQ+lam*g*dz)+lam*W(dg, dz)
    expr = sp.simplify(expr*delta*(1+lam*y)/lam)
    target = W(du, dQ)+lam*g*W(du, dz)+delta*(1+lam*y)*W(dg, dz)
    zero(expr-target, "(7) cleared")
    lin = target.applyfunc(lambda e: sp.expand(e).coeff(lam, 1))
    zero(lin-(g*W(du, dz)+delta*y*W(dg, dz)), "(7)")
    print("ok  F(7): linear coefficient (g du + delta y dg)^dz")


# ---------------------------------------------------------------- F §4 (8),(9)
def f_sec4():
    t, w0, E, c, d, l, C, Cs = sp.symbols("t omega E c d l C Cs", positive=True)
    # vertical oscillator: z = sqrt(2E)/w cos(wt), w = Dz
    z = sp.sqrt(2*E)/w0*sp.cos(w0*t)
    wz = sp.diff(z, t)
    P = 2*sp.pi/w0
    Cbar = sp.integrate(wz**2, (t, 0, P))/P
    zero(Cbar-E, "C = mean w^2")
    zero(sp.simplify((wz**2+w0**2*z**2)/2-E), "C = (w^2+w^2z^2)/2")
    # (9): l F' - 2cF = 2 delta w^2, periodic solution only harmonics {0, 2w}
    delta = d-c
    al, be, ga = sp.symbols("al be ga")
    Fp = al+be*sp.cos(2*w0*t)+ga*sp.sin(2*w0*t)
    res = sp.expand(sp.expand_trig(l*sp.diff(Fp, t)-2*c*Fp-2*delta*wz**2))
    # three sample times determine al, be, ga; then the residual vanishes identically
    sol = sp.solve([res.subs(t, tv) for tv in (0, sp.pi/(4*w0), sp.pi/(8*w0))], [al, be, ga], dict=True)
    assert len(sol) == 1
    zero(sp.simplify((l*sp.diff(Fp, t)-2*c*Fp-2*delta*wz**2).subs(sol[0])), "(9) particular solution")
    # homogeneous solution exp(2ct/l) is not periodic for c != 0: unique periodic solution
    print("ok  F§4: C = mean w^2 = vertical energy; (9) periodic solution has only {0,2 omega}")


# ---------------------------------------------------------------- F (11)
def f_eq11():
    r = sp.symbols("r", positive=True)
    hr, hi, zr, zi = sp.symbols("hr hi zr zi", real=True)
    # F/m = 1 + Re((r H + (1-r) Z) e^{2iwt}) with A = r m, C = (1-r) m; |Z| = 1
    amp_r = r*hr+(1-r)*zr
    amp_i = r*hi+(1-r)*zi
    q = sp.expand(amp_r**2+amp_i**2)
    # |1 + r(H/Z - 1)|^2 = |Z + r(H - Z)|^2 / |Z|^2 = |(1-r)Z + rH|^2 when |Z|=1
    t_r = zr+r*(hr-zr)
    t_i = zi+r*(hi-zi)
    zero(q-sp.expand(t_r**2+t_i**2), "(11)")
    # in terms of x = Re(H/Z) = hr zr + hi zi, f2 = |H|^2 (|Z|=1)
    x = hr*zr+hi*zi
    f2 = hr**2+hi**2
    zero(sp.expand(q-((1-r)**2*(zr**2+zi**2)+2*x*r*(1-r)+f2*r**2)), "(11) in x,f2")
    # as a quadratic in r: q = 1 + 2 beta r + alpha r^2 ; with x=Re(H/Z), f2=|H|^2
    x, f2 = sp.symbols("x f2", real=True)
    qq = sp.expand((1-r)**2+2*x*r*(1-r)+f2*r**2)
    a2, a1 = qq.coeff(r, 2), qq.coeff(r, 1)
    # leading coefficient = |H/Z-1|^2 = f2 - 2x + 1
    zero(a2-(f2-2*x+1), "leading coeff")
    # sum of the two roots of q(r)=const is -a1/a2; equals 1 iff f2 = 1
    s = sp.solve(sp.Eq(-a1/a2, 1), f2)
    assert s == [1], s
    print("ok  F(11): relative amplitude |1+r(H/Z-1)|^2, leading coeff |H/Z-1|^2, root sum 1 <=> |H|=1")


# ---------------------------------------------------------------- F §5 midpoint lemma
def midpoint_lemma():
    # phi(r) = p log r + q log(1-r), p=|d|, q=|c|.  Two distinct level pairs with a common
    # midpoint s0 force p = q and s0 = 1/2.
    X, a, b = sp.symbols("X a b", positive=True)
    ratio = (a/b)*(b**2-X)/(a**2-X)          # f1'/f2' as a function of X = x^2
    dr = sp.factor(sp.diff(ratio, X))
    zero(dr-a*(b**2-a**2)/(b*(a**2-X)**2), "ratio derivative")
    # symmetric case: equal-level condition reduces to (p-q) atanh(2x) = 0
    x, p, qv = sp.symbols("x p q", positive=True)
    s0 = sp.Rational(1, 2)
    h = p*sp.log((s0+x)/(s0-x))+qv*sp.log((1-s0-x)/(1-s0+x))
    hh = (p-qv)*sp.log((1+2*x)/(1-2*x))
    zero(sp.cancel(sp.diff(h, x)-sp.diff(hh, x)), "s0=1/2 derivative")
    assert h.subs(x, 0) == 0 and hh.subs(x, 0) == 0
    print("ok  midpoint lemma: f1'/f2' strictly monotone in x^2 unless s0=1/2 (exact)")

    # NUMERIC (mpmath, 40 digits): midpoint of the level pair as a function of the level is
    # strictly monotone whenever p != q, for random rates.
    mp.mp.dps = 40
    rnd = random.Random(314)
    worst = mp.mpf(1)
    for trial in range(200):
        pp = mp.mpf(rnd.uniform(0.05, 5))
        qq = mp.mpf(rnd.uniform(0.05, 5))
        if abs(pp-qq) < 1e-3:
            continue
        phi = lambda r: pp*mp.log(r)+qq*mp.log(1-r)
        rs = pp/(pp+qq)
        top = phi(rs)
        mids = []
        # lower root r = exp(-v), upper root r = 1 - exp(-u)
        vs, us = -mp.log(rs), -mp.log(1-rs)
        for j in range(1, 40):
            L = top-mp.mpf(j)/8
            gl = lambda v: -pp*v+qq*mp.log(1-mp.exp(-v))-L
            gu = lambda u: pp*mp.log(1-mp.exp(-u))-qq*u-L
            V = vs+(abs(L)+10)/pp+10
            Uu = us+(abs(L)+10)/qq+10
            v = mp.findroot(gl, (vs, V), solver="anderson")
            u = mp.findroot(gu, (us, Uu), solver="anderson")
            lo, hi = mp.exp(-v), 1-mp.exp(-u)
            assert lo < rs < hi and abs(gl(v)) < 1e-25 and abs(gu(u)) < 1e-25
            mids.append((lo+hi)/2)
        diffs = [mids[i+1]-mids[i] for i in range(len(mids)-1)]
        sgn = [1 if dd > 0 else -1 for dd in diffs]
        assert len(set(sgn)) == 1, (pp, qq)
        # direction: midpoint moves away from 1/2 as the level drops
        assert (mids[-1]-mp.mpf(1)/2)*(rs-mp.mpf(1)/2) > 0 or abs(rs-0.5) < 1e-6
        worst = min(worst, min(abs(dd) for dd in diffs))
    print(f"ok  NUMERIC midpoint strictly monotone in the level, 200 random (|d|,|c|); min step {mp.nstr(worst,3)}")


# ---------------------------------------------------------------- F §6 alternative ending
def f_sec6():
    # eikonal |grad P|^2 = 2 w^2 P with P homogeneous of degree 2 about the K-centre:
    # P = r^2 Th(theta) -> 4 Th^2 + Th'^2 = 2 w^2 Th; analytic solutions Th = w^2/2 or
    # Th = (w^2/2) sin^2(theta - theta0)
    th, th0, w = sp.symbols("theta theta0 omega", positive=True)
    for Th in [w**2/2, w**2/2*sp.sin(th-th0)**2]:
        zero(sp.simplify(4*Th**2+sp.diff(Th, th)**2-2*w**2*Th), "eikonal angular eq")
    # Newton from rest along a straight gradient line: sigma'' = -dP/dsigma with
    # P = (w^2/2)(sigma0 - sigma)^2 ... gives sigma = sigma0(1-cos w t)
    t, s0 = sp.symbols("t sigma0", positive=True)
    sig = s0*(1-sp.cos(w*t))
    Pd = sp.diff(w**2/2*(s0-sp.Symbol("S"))**2, sp.Symbol("S")).subs(sp.Symbol("S"), sig)
    zero(sp.diff(sig, t, 2)+Pd, "1D motion")
    # stop identity (13): F_h = A(1 - cos 2w t) -> D^2 F_h(0) = 4 w^2 A = 2|grad Q_h|^2
    A = sp.symbols("A", positive=True)
    zero(sp.diff(A*(1-sp.cos(2*w*t)), t, 2).subs(t, 0)-4*w**2*A, "(13)")
    print("ok  F§6: (13); eikonal+homogeneity -> Q_h quadratic (isotropic or rank one) [alt. ending]")


# ---------------------------------------------------------------- G §2
def g_sec2():
    sg, ta = sp.symbols("sigma tau")
    w1, w2, w3 = sp.symbols("w1 w2 w3")
    S = sp.diag(sg, sg, ta)
    W = sp.Matrix([[0, -w3, w2], [w3, 0, -w1], [-w2, w1, 0]])
    Cm = S*W-W*S
    v = sp.Matrix([W[0, 2], W[1, 2], 0])
    e3 = sp.Matrix([0, 0, 1])
    zero(Cm-(sg-ta)*(v*e3.T+e3*v.T), "[S,W] mixed block")
    n11, n12, n22, n33 = sp.symbols("n11 n12 n22 n33")
    N = sp.Matrix([[n11, n12, 0], [n12, n22, 0], [0, 0, n33]])
    comm = N*Cm-Cm*N
    # commutation <=> N_plane v = n33 v
    Np = N[:2, :2]
    vp = v[:2, :]
    cond = (Np*vp-n33*vp)
    sol = sp.solve(list(comm), [n11, n12], dict=True)
    for so in sol:
        zero(cond.subs(so), "N v = n33 v")
    # H_t'' at 0
    M = S+W
    t = sp.symbols("t")
    zero((M.T)**2+2*M.T*M+M**2-4*S**2-2*Cm, "H''(0)")
    print("ok  G§2: [S,W] = (sigma-tau)(v e3^T + e3 v^T); commuting N has N v = n33 v; H''(0)")


# ---------------------------------------------------------------- G §4, §5
def g_sec45():
    n, t = sp.symbols("n t", positive=True)
    P4 = sp.pi/(2*n)
    vals = {}
    for j in range(1, 7):
        f = 1-sp.cos(2*j*n*t)
        vals[j] = (sp.simplify(f.subs(t, P4)), sp.simplify(sp.diff(f, t, 2).subs(t, P4)))
    for j in range(1, 7):
        for k in range(j+1, 7):
            if j % 2 == 0 and k % 2 == 0:
                continue
            M = sp.Matrix([vals[j], vals[k]])
            assert sp.simplify(M.det()) != 0, (j, k)
    # G §5: v = 2(s - c0 - alpha z)/beta, K v = d v, K z = d z  ->  K s = d (s - c0)
    s, z, c0, al, be, d, Ks = sp.symbols("s z c0 alpha beta d Ks")
    v = 2*(s-c0-al*z)/be
    Kv = 2*(Ks-al*d*z)/be
    sol = sp.solve(sp.Eq(Kv, d*v), Ks)
    zero(sol[0]-d*(s-c0), "Ks")
    print("ok  G§4 basis pairs independent at P/4 (not both even); G§5 Ks = d(s-c0)")


# ---------------------------------------------------------------- conformal §2
def conformal():
    # NUMERIC + exact pieces: linear system generates K, preserves PW - Z.Z, null row.
    a = sp.Matrix(sp.symbols("a0:3"))
    b = sp.Matrix(sp.symbols("b0:3"))
    k = sp.symbols("k")
    m1, m2, m3 = sp.symbols("m1 m2 m3")
    M0 = sp.Matrix([[0, -m3, m2], [m3, 0, -m1], [-m2, m1, 0]])
    x = sp.Matrix(sp.symbols("x0:3"))
    # generator on (P, Z, W)
    L = sp.zeros(5, 5)
    L[0, 0] = -k
    L[0, 1:4] = -2*b.T
    L[1:4, 0] = a
    L[1:4, 1:4] = M0
    L[1:4, 4] = -b
    L[4, 1:4] = 2*a.T
    L[4, 4] = k
    eta = sp.zeros(5, 5)
    eta[0, 4] = eta[4, 0] = sp.Rational(1, 2)
    eta[1:4, 1:4] = -sp.eye(3)
    zero(L.T*eta+eta*L, "form preserved")
    X0 = sp.Matrix([1, x[0], x[1], x[2], x.dot(x)])
    dX = L*X0
    Kx = dX[1:4, 0]-x*dX[0]
    K = a+M0*x+k*x+2*(b.dot(x))*x-(x.dot(x))*b
    zero(Kx-K, "Z/P generates K")
    # row of exp(tL) is null for eta^{-1}: (exp(tL) eta^{-1} exp(tL)^T)_{00} = eta^{-1}_{00} = 0
    ei = eta.inv()
    assert ei[0, 0] == 0
    zero(L*ei+ei*L.T, "inverse form preserved")
    # null row -> grad P . grad P = 4 A P for P = A|x|^2 + c.x + D with c.c = 4AD
    A_, D_ = sp.symbols("A D")
    cvec = sp.Matrix(sp.symbols("c0:3"))
    Pp = A_*x.dot(x)+cvec.dot(x)+D_
    gP = sp.Matrix([sp.diff(Pp, xi) for xi in x])
    zero(sp.expand(gP.dot(gP)-4*A_*Pp-(cvec.dot(cvec)-4*A_*D_)), "(1)")
    # NUMERIC: phi_t^* g = P^{-2} g for random data
    import numpy as np
    from scipy.linalg import expm
    rng = np.random.default_rng(1)
    sub = {s: rng.normal() for s in list(a)+list(b)+[k, m1, m2, m3]}
    Ln = np.array(L.subs(sub).evalf(), dtype=float)
    x0 = rng.normal(size=3)*0.3
    tt = 0.2
    E = expm(tt*Ln)

    def phi(xx):
        X = E@np.concatenate([[1.0], xx, [xx@xx]])
        return X[1:4]/X[0], X[0]
    h = 1e-6
    J = np.zeros((3, 3))
    for i in range(3):
        e = np.zeros(3); e[i] = h
        J[:, i] = (phi(x0+e)[0]-phi(x0-e)[0])/(2*h)
    Pv = phi(x0)[1]
    err = np.abs(J.T@J-np.eye(3)/Pv**2).max()
    assert err < 1e-7, err
    print(f"ok  conformal §2: generator, invariant form, null row, (1); NUMERIC phi^*g=P^-2 g err {err:.1e}")


# ---------------------------------------------------------------- affine §3, tangent §2
def affine_tangent():
    x, y, z = sp.symbols("x y z")
    X = [x, y, z]
    u1, u2, w = [sp.Function(n)(x, y, z) for n in ("u1", "u2", "w")]
    B = [u1, u2, w]
    D = lambda f: sum(B[i]*sp.diff(f, X[i]) for i in range(3))

    def iBd(form):  # form: list of 3 coefficients; returns i_B d(form)
        out = []
        for j in range(3):
            out.append(sum(B[i]*(sp.diff(form[j], X[i])-sp.diff(form[i], X[j])) for i in range(3)))
        return out
    # mixed term, i=1: alpha = w dx + u1 dz
    lhs = iBd([w, 0, u1])
    rhs = [D(w)-sp.diff(w*u1, x), -sp.diff(w*u1, y), D(u1)-sp.diff(w*u1, z)]
    zero(sp.Matrix(lhs)-sp.Matrix(rhs), "mixed term form")
    # Dw = -2 w dz w given Dw = d1(w u1) = d2(w u2) and divergence
    div = sp.diff(u1, x)+sp.diff(u2, y)+sp.diff(w, z)
    expr = sp.diff(w*u1, x)+sp.diff(w*u2, y)-(D(w)-w*sp.diff(w, z)+w*(div-sp.diff(w, z)))
    zero(expr, "sum identity")   # => 2Dw = Dw - 2 w w_z when div=0
    # anisotropy: alpha = U (dx + i dy), U = u1 + i u2
    U = u1+sp.I*u2
    lhs = iBd([U, sp.I*U, 0])
    rhs = [D(U)-U*sp.diff(U, x), sp.I*D(U)-U*sp.diff(U, y), -U*sp.diff(U, z)]
    zero(sp.Matrix(lhs)-sp.Matrix(rhs), "anisotropy form")
    # force-free horizontal relation when u_h independent of z
    u1h, u2h = sp.Function("a")(x, y), sp.Function("b")(x, y)
    wz = sp.Function("w0")(x, y)+z*sp.Function("w1")(x, y)
    Bv = sp.Matrix([u1h, u2h, wz])
    curl = sp.Matrix([sp.diff(Bv[2], y)-sp.diff(Bv[1], z), sp.diff(Bv[0], z)-sp.diff(Bv[2], x),
                      sp.diff(Bv[1], x)-sp.diff(Bv[0], y)])
    jxb = curl.cross(Bv)
    zeta = sp.diff(u2h, x)-sp.diff(u1h, y)
    zero(jxb[0]+(wz*sp.diff(wz, x)+zeta*u2h), "JxB_x")
    zero(jxb[1]+(wz*sp.diff(wz, y)-zeta*u1h), "JxB_y")
    # tangent §2: closedness on S of (u_r + i u_phi) e^{i phi} d(r e^{i phi}) and of
    # w d(r e^{i phi}) + (u_r + i u_phi) e^{i phi} dz, coefficients functions of s
    s, ph = sp.symbols("s phi", real=True)
    r, zf, Uf, wf = [sp.Function(n)(s) for n in ("r", "zz", "U", "ww")]
    R = r*sp.exp(sp.I*ph)

    def dform(As, Aph):  # d(As ds + Aph dphi) coefficient of ds^dphi
        return sp.diff(Aph, s)-sp.diff(As, ph)
    c2 = dform(Uf*sp.exp(sp.I*ph)*sp.diff(R, s), Uf*sp.exp(sp.I*ph)*sp.diff(R, ph))
    zero(sp.simplify(c2*sp.exp(-2*sp.I*ph)-sp.I*r**2*sp.diff(Uf/r, s)), "second harmonic (U/r)'")
    c1 = dform(wf*sp.diff(R, s)+Uf*sp.exp(sp.I*ph)*sp.diff(zf, s), wf*sp.diff(R, ph))
    zero(sp.simplify(c1*sp.exp(-sp.I*ph)-sp.I*(r*sp.diff(wf, s)-Uf*sp.diff(zf, s))), "first harmonic")
    print("ok  affine §3 mixed/anisotropy forms, force-free relation; tangent §2 closedness identities")


# ---------------------------------------------------------------- G §1 / F §1 action identity
def action_identity():
    # NUMERIC: Solov'ev poloidal field, B = grad psi x grad phi, psi = a r^2 z^2 + b (r^2-R^2)^2,
    # p' = -(2a+8b).  Closed poloidal lines; check dS/dpsi = -T dp/dpsi.
    import numpy as np
    from scipy.integrate import solve_ivp
    a, b, R0 = 1.0, 0.7, 1.0
    pprime = -(2*a+8*b)

    def Bfield(rz):
        r, z = rz
        pr = 2*a*r*z*z+4*b*r*(r*r-R0*R0)
        pz = 2*a*r*r*z
        # B = grad psi x grad phi = (1/r)(grad psi x e_phi): (B_r, B_z) = (-pz/r, pr/r)
        return np.array([-pz/r, pr/r])

    def ST(r_start):
        z0 = 0.0
        def rhs(t, y):
            br, bz = Bfield(y[:2])
            F = br*br+bz*bz
            return [br, bz, F]
        def ev(t, y):
            return y[1]-z0
        ev.direction = 1
        sol = solve_ivp(rhs, [0, 50], [r_start, z0, 0.0], events=ev, rtol=1e-12, atol=1e-14,
                        dense_output=True)
        # first upward crossing after leaving
        ts = [t for t in sol.t_events[0] if t > 1e-6]
        T = ts[0]
        S = sol.sol(T)[2]
        return S, T

    def psi(r, z=0.0):
        return a*r*r*z*z+b*(r*r-R0*R0)**2
    rs = 1.25
    h = 1e-4
    S1, _ = ST(rs+h)
    S0, _ = ST(rs-h)
    _, T = ST(rs)
    dS = (S1-S0)/(psi(rs+h)-psi(rs-h))
    err = abs(dS-(-T*pprime))/abs(T*pprime)
    assert err < 1e-6, (dS, -T*pprime)
    print(f"ok  NUMERIC dS = -T dp on Solov'ev closed lines: rel err {err:.1e}")


if __name__ == "__main__":
    try:
        import time
        for fn in (f_eq2, f_eq34, f_eq56, f_eq7, f_sec4, f_eq11, midpoint_lemma, f_sec6,
                   g_sec2, g_sec45, conformal, affine_tangent, action_identity):
            t0 = time.time()
            fn()
            print(f"    [{fn.__name__} {time.time()-t0:.1f}s]", flush=True)
        print("all review C checks passed")
    except Exception as exc:
        print(f"stopped before completion: {exc!r}", flush=True)
        sys.exit(3)
