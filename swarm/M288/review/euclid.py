"""Referee of M288: the rows (4) from the linearized strain system (1) of X186 proof.md, in concrete
Euclidean geometry (cylindrical coordinates), independent of the chart metric of rows.py/route 1 and
of the frame calculus of route 2.

A nested-torus flux function psi(R, Z) and a flux function A(psi) are chosen explicitly. With the
reference field B_* = (R x grad psi + A R)/rho^2 = b (T + omega R) the strain system for a mode
v = (a_T T + d N + u R) e^{i n phi} is
    (L_v g)(P, .) = -(h/b) dpsi - sigma P^flat,   div v = -sigma,   P = T + omega R,
computed here from the Euclidean covariant derivative in the orthonormal cylindrical frame. It is
solved for (T y, T u, X y, X d) with T d = e - omega D d, X u = s + c B0 D d (D = i n), and compared
with (4) of X186 rotation.md section 1, coefficients evaluated from the explicit geometry
(k = <nabla_T T, N>, q = <nabla_N T, N>, t = T log rho, z = N log rho, b = |grad psi|/rho, ...).
Numerical, 60 digits, at several points and two geometries.
Run: swarm/sw run M288 swarm/M288/review/euclid.py
"""
import sympy as sp

R_, Z_ = sp.symbols("R Z", positive=True)
DIG = 60


def check(psi, Afun, pt):
    s = {R_: pt[0], Z_: pt[1]}
    grad = sp.Matrix([sp.diff(psi, R_), sp.diff(psi, Z_)])
    G = sp.sqrt(grad[0]**2 + grad[1]**2)
    Nv = grad / G                                    # N_perp, unit normal
    Tv = sp.Matrix([grad[1], -grad[0]]) / G          # B_pol = (psi_Z e_R - psi_R e_Z)/rho = b T
    rho = R_
    b = G / rho
    ell = 1 / G
    A = Afun(psi)
    L = A / b
    om = L / rho**2
    eta = L * om
    dvec = lambda V, f: V[0] * sp.diff(f, R_) + V[1] * sp.diff(f, Z_)
    Top = lambda f: dvec(Tv, f)
    Nop = lambda f: dvec(Nv, f)
    Xop = lambda f: dvec(Nv, f) / G                   # X = grad psi/|grad psi|^2 = N/|grad psi|
    # geometry coefficients
    k = (Nv.T * sp.Matrix([dvec(Tv, Tv[0]), dvec(Tv, Tv[1])]))[0]
    q = (Nv.T * sp.Matrix([dvec(Nv, Tv[0]), dvec(Nv, Tv[1])]))[0]
    t = Top(rho) / rho
    z = Nop(rho) / rho
    g = Top(b) / b
    ev = lambda ex: sp.N(ex.subs(s), DIG)
    # consistency of rows.py's rules with this geometry: T log b = -q - t, T log ell = q, X rho = z rho ell, T A = 0
    for name, ex in (("T log b + q + t", g + q + t), ("T log ell - q", Top(ell) / ell - q),
                     ("X rho - z rho ell", Xop(rho) - z * rho * ell), ("T A", Top(A))):
        assert abs(ev(ex)) < sp.Float(10)**(-DIG + 8), (name, ev(ex))
    # coefficients of (4), rotation.md section 1
    c = -ell
    B0 = -1 / rho**2
    de = c * rho
    f = c * (1 + eta)
    Q = -(1 + eta) / 2
    al = -eta * t
    be = k - eta * z
    pu = 2 * eta * t
    chi = (eta * t - g) / b
    H = chi / c
    kap = ell * k
    ms = Xop(om) - ell * k * om
    pvec = (-2 * om * t, -2 * om * z, pu)
    jvec = (-ell * k, ell * q, Xop(L) + ell * k * L)
    jst = (ell * -(q + (1 + eta) * t), ell * -(1 + eta) * z, ell * (q + (1 + eta) * t) * L)
    C = {name: ev(ex) for name, ex in dict(c=c, B0=B0, de=de, f=f, Q=Q, al=al, be=be, pu=pu, chi=chi, H=H,
                                           A=A, L=L, om=om, rho=rho, ell=ell).items()}
    P3 = [ev(x) for x in pvec]
    J3 = [ev(x) for x in jvec]
    S3 = [ev(x) for x in jst]
    # the mode: a_T, d, u with values and first partials; D = i n acts as d/dphi
    D, y0, d0, u0, e, s_, h, sig = sp.symbols("D y d u e s h sigma")
    Ty, Tu, Xy, Xd = sp.symbols("Ty Tu Xy Xd")
    TLv, XLv = ev(Top(L)), ev(Xop(L))
    Lv = C["L"]
    aT0 = y0 - Lv * u0
    Td = e - C["om"] * D * d0
    Xu = s_ + C["c"] * C["B0"] * D * d0
    TaT = Ty - TLv * u0 - Lv * Tu
    XaT = Xy - XLv * u0 - Lv * Xu
    # partials (F_R, F_Z) from (T F, X F): [T^R T^Z; X^R X^Z] (F_R, F_Z)^t = (TF, XF)^t
    Mtx = sp.Matrix([[ev(Tv[0]), ev(Tv[1])], [ev(Nv[0] / G), ev(Nv[1] / G)]]).inv()
    part = lambda TF, XF: (Mtx[0, 0] * TF + Mtx[0, 1] * XF, Mtx[1, 0] * TF + Mtx[1, 1] * XF)
    FR = {"aT": part(TaT, XaT), "d": part(Td, Xd), "u": part(Tu, Xu)}
    val = {"aT": aT0, "d": d0, "u": u0}
    # orthonormal cylindrical components of v: v^R, v^phi, v^Z (each times e^{i n phi})
    TvN = [ev(x) for x in Tv]
    NvN = [ev(x) for x in Nv]
    dT = {wrt: [ev(sp.diff(x, wrt)) for x in Tv] for wrt in (R_, Z_)}
    dN = {wrt: [ev(sp.diff(x, wrt)) for x in Nv] for wrt in (R_, Z_)}
    rv = C["rho"]
    comp = {"R": val["aT"] * TvN[0] + val["d"] * NvN[0], "phi": rv * val["u"],
            "Z": val["aT"] * TvN[1] + val["d"] * NvN[1]}
    dcomp = {}
    for ia, wrt in enumerate((R_, Z_)):
        dcomp[("R", wrt)] = FR["aT"][ia] * TvN[0] + val["aT"] * dT[wrt][0] + FR["d"][ia] * NvN[0] + val["d"] * dN[wrt][0]
        dcomp[("Z", wrt)] = FR["aT"][ia] * TvN[1] + val["aT"] * dT[wrt][1] + FR["d"][ia] * NvN[1] + val["d"] * dN[wrt][1]
    dcomp[("phi", R_)] = val["u"] + rv * FR["u"][0]           # d/dR (rho u)
    dcomp[("phi", Z_)] = rv * FR["u"][1]
    # nabla_{e_i} v in the orthonormal frame (e_R, e_phi, e_Z); rows i = direction, columns = component
    nab = sp.zeros(3, 3)
    keys = ("R", "phi", "Z")
    for j, kk in enumerate(keys):
        nab[0, j] = dcomp[(kk, R_)]
        nab[2, j] = dcomp[(kk, Z_)]
    nab[1, 0] = (D * comp["R"] - comp["phi"]) / rv
    nab[1, 1] = (D * comp["phi"] + comp["R"]) / rv
    nab[1, 2] = D * comp["Z"] / rv
    Sm = nab + nab.T
    Pv = sp.Matrix([TvN[0], C["om"] * rv, TvN[1]])          # P = T + omega R, R = rho e_phi
    Tvec = sp.Matrix([TvN[0], 0, TvN[1]])
    Nvec = sp.Matrix([NvN[0], 0, NvN[1]])
    Ev = sp.Matrix([0, 1, 0])
    bN, ellN = ev(b), C["ell"]
    # (L_v g)(P, W) = -(h/b) dpsi(W) - sigma <P, W>;  dpsi(N) = |grad psi| = 1/ell, dpsi(T) = dpsi(e_phi) = 0
    eqs = [(Pv.T * Sm * Tvec)[0] + sig * (Pv.T * Tvec)[0],
           (Pv.T * Sm * Nvec)[0] + h / bN / ellN,
           (Pv.T * Sm * Ev)[0] + sig * (Pv.T * Ev)[0],
           nab.trace() + sig]
    eqs = [sp.expand(q_) for q_ in eqs]
    unk = [Ty, Tu, Xy, Xd]
    chop = lambda x: 0 if abs(x) < sp.Float(10)**(-DIG + 10) else x   # numerical zeros (sympy LU pivots on any nonzero)
    Mlin = sp.Matrix(4, 4, lambda i, j: chop(eqs[i].coeff(unk[j])))
    rhs = sp.Matrix([-eqs[i].subs({v: 0 for v in unk}) for i in range(4)])
    assert all(not (set(unk) & x.free_symbols) for x in list(Mlin) + list(rhs))
    solv = Mlin.LUsolve(rhs)
    sol = {unk[i]: sp.expand(solv[i]) for i in range(4)}
    # (4): P y = al y + be d + A chi u + Q sigma, P u = B0 D y + p.Y3 - om sigma, X y = c e + de h + j.Y3,
    #      X d = f D u + j*.Y3 + f sigma/2, with P = T + om D on the mode
    Y3 = (y0, d0, u0)
    target = {
        Ty: C["al"] * y0 + C["be"] * d0 + C["A"] * C["chi"] * u0 + C["Q"] * sig - C["om"] * D * y0,
        Tu: C["B0"] * D * y0 + sum(P3[i] * Y3[i] for i in range(3)) - C["om"] * sig - C["om"] * D * u0,
        Xy: C["c"] * e + C["de"] * h + sum(J3[i] * Y3[i] for i in range(3)),
        Xd: C["f"] * D * u0 + sum(S3[i] * Y3[i] for i in range(3)) + C["f"] * sig / 2,
    }
    worst = 0
    for v in (Ty, Tu, Xy, Xd):
        diff = sp.expand(sol[v] - target[v])
        for term in sp.Add.make_args(diff):
            cf = term.as_coeff_Mul()[0]
            worst = max(worst, abs(cf))
    return worst, {n: sp.N(C[n], 6) for n in ("be", "H", "om")}, sp.N(ev(k), 6), sp.N(ev(q), 6)


geoms = [
    ("psi = ((R-2)^2 + 1.3 Z^2)/2 + 0.3 (R-2) Z^2 + 0.2 Z^3, A = 0.7 + 0.4 psi",
     sp.Rational(1, 2) * ((R_ - 2)**2 + sp.Rational(13, 10) * Z_**2) + sp.Rational(3, 10) * (R_ - 2) * Z_**2
     + sp.Rational(1, 5) * Z_**3, lambda p: sp.Rational(7, 10) + sp.Rational(2, 5) * p),
    ("psi = R^2 Z^2/2 + (R^2-4)^2/8 (Solov'ev-type), A = -1.1 + 0.3 psi^2",
     R_**2 * Z_**2 / 2 + (R_**2 - 4)**2 / 8, lambda p: -sp.Rational(11, 10) + sp.Rational(3, 10) * p**2),
]
pts = [(sp.Rational(23, 10), sp.Rational(2, 5)), (sp.Rational(17, 10), -sp.Rational(3, 10)), (sp.Rational(5, 2), sp.Rational(7, 10))]
worst_all = 0
for name, psi, Af in geoms:
    for pt in pts:
        wv, info, kv, qv = check(psi, Af, pt)
        worst_all = max(worst_all, wv)
        print("%s at (R,Z)=(%s,%s): max |coefficient of (solved - (4))| = %.2e   [beta=%s, H=%s, omega=%s, k=%s, q=%s]"
              % (name.split(",")[0], pt[0], pt[1], float(wv), info["be"], info["H"], info["om"], kv, qv))
assert worst_all < 1e-45, worst_all
print("(4) of rotation.md section 1 follows from the Euclidean strain system (1) at all %d points (residual < 1e-45)"
      % (len(geoms) * len(pts)))
