"""Near-axis expansion about a ZERO-FIELD magnetic axis with closed poloidal field lines, weak quasisymmetry built in.

Adapted coordinates X(r,theta,zeta):  B = lam(r) X_theta, p = p_a - r^2, 1/lam^2 = Lam(r^2),
theta = field-line time angle (2 pi periodic), QS gauge: E = |X_theta|^2 independent of zeta.
Frame (n1,n2,t) along the axis r0(zeta) (arclength zeta), rotating with the leading-order ellipse:
   n1' = w n2 - k1 t,  n2' = -w n1 - k2 t,  t' = k1 n1 + k2 n2      (k1,k2: curvature components, w: twist rate)
   X = r0 + sum_n r^n X_n(theta,zeta),  X_1 = (A1 cos th, A2 sin th, 0)   (A1,A2 constants)
Equations, order by order (see NOTES.md):
   Q1: d_zeta E = 0          Q2: d_theta g_{theta zeta} = 0        Q3: d_theta Jac = 0
   Q4: Lam (d_theta g_{r theta} - d_r E) + (Lam_r/2) E + 2 r Lam^2 = 0
Gauge: theta-average of X_n . t = 0 (fixes zeta -> zeta + r^2 f(zeta) + ...).
At order n the system is linear algebraic in the coefficients of X_n with a constant matrix; the left null
space gives solvability conditions on lower-order data.
"""
import sympy as sp

r, th, ze = sp.symbols("r theta zeta", real=True)
A1, A2 = sp.symbols("A1 A2", positive=True)
k1, k2, w = [sp.Function(n)(ze) for n in ("k1", "k2", "w")]


def D(v):
    """zeta-derivative of a vector given by frame components (n1,n2,t)."""
    return sp.Matrix([sp.diff(v[0], ze) - w * v[1] + k1 * v[2],
                      sp.diff(v[1], ze) + w * v[0] + k2 * v[2],
                      sp.diff(v[2], ze) - k1 * v[0] - k2 * v[1]])


def harmonics(n):
    return [k for k in range(n, -1, -2)]


def make_Xn(n, gauge=True):
    """Generic X_n with unknown functions; returns (vector, list of unknown functions)."""
    v, unk = [], []
    for i, lab in enumerate("xyz"):
        e = 0
        for k in harmonics(n):
            if k == 0:
                if lab == "z" and gauge:
                    continue
                c = sp.Function(f"{lab}{n}c0")(ze)
                e += c
                unk.append(c)
            else:
                c = sp.Function(f"{lab}{n}c{k}")(ze)
                s = sp.Function(f"{lab}{n}s{k}")(ze)
                e += c * sp.expand_trig(sp.cos(k * th)) + s * sp.expand_trig(sp.sin(k * th))
                unk += [c, s]
        v.append(e)
    return sp.Matrix(v), unk


def fourier(expr, kmax):
    """Fourier coefficients in theta of a trig polynomial: dict {('c',k):..., ('s',k):...}."""
    expr = sp.expand(expr)
    out = {}
    for k in range(0, kmax + 1):
        if k == 0:
            out[("c", 0)] = sp.integrate(expr, (th, 0, 2 * sp.pi)) / (2 * sp.pi)
        else:
            out[("c", k)] = sp.integrate(expr * sp.cos(k * th), (th, 0, 2 * sp.pi)) / sp.pi
            out[("s", k)] = sp.integrate(expr * sp.sin(k * th), (th, 0, 2 * sp.pi)) / sp.pi
    return {key: sp.expand(val) for key, val in out.items()}


def fourier_fast(expr, kmax):
    """Fourier coefficients in theta of a trig polynomial: dict {('c',k):..., ('s',k):...}."""
    q = sp.Symbol("q")
    q = sp.Symbol("q", positive=True)
    e = sp.sympify(expr).rewrite(sp.exp).subs(th, -sp.I * sp.log(q))
    assert not e.has(th), "theta left after substitution"
    K = kmax + 2
    P = sp.Poly(sp.expand(e * q**K), q)
    co = {}
    for (m,), val in P.terms():
        co[m - K] = val
    out = {}
    for k in range(0, kmax + 1):
        if k == 0:
            out[("c", 0)] = sp.expand(co.get(0, 0))
        else:
            cp, cm = co.get(k, 0), co.get(-k, 0)
            out[("c", k)] = sp.expand(cp + cm)
            out[("s", k)] = sp.expand(sp.I * (cp - cm))
    extra = [m for m in co if abs(m) > kmax and sp.expand(co[m]) != 0]
    assert not extra, f"harmonics beyond kmax: {extra}"
    return out


class NAE:
    def __init__(self, N, Xs=None):
        """N: highest order. Xs: dict n -> vector (frame components) for known orders."""
        self.N = N
        self.X = {1: sp.Matrix([A1 * sp.cos(th), A2 * sp.sin(th), 0])}
        if Xs:
            self.X.update(Xs)
        self.mu = sp.symbols(f"mu1:{N + 2}")          # Lam = Lam0 (1 + mu1 r^2 + ...)
        self.Lam0 = (A1**2 + A2**2) / 2

    def series(self, n):
        """Return coefficient functions at the orders where X_n first enters:
        E_{n+1}, gtz_n, Jac_n, Q4_n, all as expressions in theta, zeta."""
        X = self.X
        Xt = {i: sp.diff(X[i], th) for i in X}
        Z = {0: sp.Matrix([0, 0, 1])}
        Z.update({i: D(X[i]) for i in X})
        dot = lambda a, b: (a.T * b)[0]
        det = lambda a, b, c: sp.Matrix.hstack(a, b, c).det()
        idx = sorted(X)
        # E coefficient of r^m
        Ecoef = lambda m: sum(dot(Xt[i], Xt[m - i]) for i in idx if (m - i) in X)
        gtz = sum(dot(Xt[i], Z[n - i]) for i in idx if (n - i) in Z)
        jac = sum(i * det(X[i], Xt[j], Z[n + 1 - i - j]) for i in idx for j in idx if (n + 1 - i - j) in Z)
        grt = lambda m: sum(i * dot(X[i], Xt[m + 1 - i]) for i in idx if (m + 1 - i) in X)   # coeff of r^m
        # Q4 at r^n:  Lam (d_th g_rt - d_r E) + (Lam_r/2) E + 2 r Lam^2,  Lam = Lam0 (1 + mu1 r^2 + ...)
        Lam = [1] + [0] * (n + 2)
        for j, m in enumerate(self.mu):
            if 2 * (j + 1) < len(Lam):
                Lam[2 * (j + 1)] = m
        q4 = 0
        for a in range(0, n + 1):
            if Lam[a] == 0:
                continue
            m = n - a
            if m >= 1:
                q4 += Lam[a] * (sp.diff(grt(m), th) - (m + 1) * Ecoef(m + 1))
        # (Lam_r/2) E : Lam_r = sum a Lam[a] r^(a-1); E = sum_m r^m Ecoef(m), need a-1+m = n
        for a in range(1, n + 2):
            if a < len(Lam) and Lam[a] != 0 and (n - a + 1) >= 2:
                q4 += sp.Rational(a, 2) * Lam[a] * Ecoef(n - a + 1)
        # 2 r Lam^2 * Lam0 : coefficient of r^n of 2 r Lam^2 (relative), times Lam0
        L2 = [sum(Lam[i] * Lam[m - i] for i in range(m + 1)) for m in range(n + 1)]
        if n - 1 >= 0:
            q4 += 2 * L2[n - 1] * self.Lam0
        return Ecoef(n + 1), gtz, jac, q4


def order_system(nae, n, gauge=True):
    """Linear system for X_n. Returns dict with unknowns, A, rhs (A x = rhs), constants, equation labels."""
    Xn, unk = make_Xn(n, gauge)
    nae.X[n] = Xn
    E, gtz, jac, q4 = nae.series(n)
    eqs, labels, consts = [], [], []
    fE = fourier_fast(E, n + 1)
    for key, val in fE.items():
        if val == 0:
            continue
        c = sp.Symbol(f"E{n + 1}{key[0]}{key[1]}", real=True)
        consts.append(c)
        eqs.append(val - c)
        labels.append(("Q1",) + key)
    for name, ex, kmax, skip0 in (("Q2", gtz, n, True), ("Q3", jac, n + 1, True), ("Q4", q4, n + 1, False)):
        f = fourier_fast(ex, kmax)
        for key, val in f.items():
            if key[1] == 0 and skip0:
                continue
            if val == 0:
                continue
            eqs.append(val)
            labels.append((name,) + key)
    A, b = sp.linear_eq_to_matrix(eqs, unk)
    means = dict(gtz0=fourier_fast(gtz, n)[("c", 0)], jac0=fourier_fast(jac, n + 1)[("c", 0)])
    return dict(unk=unk, A=A, rhs=b, consts=consts, labels=labels, Xn=Xn, means=means)


def analyse(sysd, verbose=True):
    A, b = sysd["A"], sysd["rhs"]
    A = A.applyfunc(sp.simplify)
    rank = A.rank()
    LN = A.T.nullspace()
    conds = [sp.simplify(sp.expand((v.T * b)[0])) for v in LN]
    conds = [c for c in conds if c != 0]
    if verbose:
        print(f"unknowns {A.shape[1]}, equations {A.shape[0]}, rank {rank}, kernel {A.shape[1] - rank}, "
              f"left-null {len(LN)}, nontrivial solvability conditions {len(conds)}")
    return rank, LN, conds
