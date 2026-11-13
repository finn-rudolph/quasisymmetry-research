"""Near-axis expansion about a nondegenerate ZERO-FIELD axis, ERGODIC class: field lines wind with
1/iota = nu(r) = nu2 r^2 + nu4 r^4 + ... (nu = 0 is the closed-line class with strong QS).

Coordinates X(r,theta,zeta):  B = lam(r) V,  V = X_theta + nu(r) X_zeta,  u ~ X_zeta,  p = p_a - r^2, 1/lam^2 = Lam(r^2).
Strong quasisymmetry + force balance (NOTES.md, item 5):
   H1: Jac = det(X_r,X_theta,X_zeta) = j(r)
   H2: c := X_zeta.V = c(r)
   H3: b := X_theta.V = b(r,theta)
   H4: Lam[(d_theta + nu d_zeta)(V.X_r) - b_r - nu c_r] + (Lam_r/2)(b + nu c) + 2 r Lam^2 = 0
Frame as in nae.py: n1' = w n2 - k1 t, n2' = -w n1 - k2 t, t' = k1 n1 + k2 n2;  X_1 = (A1 cos, A2 sin, 0).
Run: swarm/sw run C1 swarm/C1/nae_nu.py
"""
import sympy as sp
from nae import r, th, ze, A1, A2, k1, k2, w, D, make_Xn, fourier_fast

a1, a2 = sp.Integer(2), sp.Integer(1)
NUM = {A1: a1, A2: a2}
nu2, nu4, mu1, mu2 = sp.symbols("nu2 nu4 mu1 mu2", real=True)
Lam0 = (a1**2 + a2**2) / sp.Integer(2)
Lam = Lam0 * (1 + mu1 * r**2 + mu2 * r**4)
nu = nu2 * r**2 + nu4 * r**4
X = {1: sp.Matrix([a1 * sp.cos(th), a2 * sp.sin(th), 0])}
dot = lambda u, v: sp.expand((u.T * v)[0])


def coeff_r(expr, n):
    return sp.Poly(sp.expand(expr), r).coeff_monomial(r**n)


def equations(n):
    """Equations in which X_n first enters; returns (eqs, consts, zero-harmonic info)."""
    Xf = sp.zeros(3, 1)
    for m in X:
        Xf += r**m * X[m]
    Xr, Xt = sp.diff(Xf, r), sp.diff(Xf, th)
    Xz = sp.Matrix([0, 0, 1]) + D(Xf)
    V = Xt + nu * Xz
    jac = dot(Xr, Xt.cross(Xz))
    c = dot(Xz, V)
    b = dot(Xt, V)
    VXr = dot(V, Xr)
    h4 = Lam * (sp.diff(VXr, th) + nu * sp.diff(VXr, ze) - sp.diff(b, r) - nu * sp.diff(c, r)) \
        + sp.diff(Lam, r) / 2 * (b + nu * c) + 2 * r * Lam**2
    eqs, consts, labels = [], [], []
    for name, ex, order, kmax in (("H1", jac, n, n + 1), ("H2", c, n, n), ("H3", b, n + 1, n + 1)):
        f = fourier_fast(coeff_r(ex, order), kmax)
        for key, val in f.items():
            if val == 0:
                continue
            if name == "H3" or key[1] == 0:
                cst = sp.Symbol(f"{name}_{order}{key[0]}{key[1]}", real=True)
                consts.append(cst)
                eqs.append(val - cst)
            else:
                eqs.append(val)
            labels.append((name,) + key)
    f = fourier_fast(coeff_r(h4, n), n + 1)
    for key, val in f.items():
        if val != 0:
            eqs.append(val)
            labels.append(("H4",) + key)
    return eqs, consts, labels


if __name__ == "__main__":
    K1, K2, W0 = sp.symbols("K1 K2 W0", real=True)
    # order 1 check: all equations at order 1 must hold identically up to constants
    for n in (2, 3):
        Xn, unk = make_Xn(n, gauge=False)
        X[n] = Xn
        eqs, consts, labels = equations(n)
        A, bvec = sp.linear_eq_to_matrix(eqs, unk)
        rank = A.rank()
        LN = A.T.nullspace()
        conds = [sp.factor(sp.expand((v.T * bvec)[0])) for v in LN]
        conds = [cnd for cnd in conds if cnd != 0]
        print(f"order {n}: unknowns {len(unk)}, eqs {len(eqs)}, rank {rank}, kernel {len(unk) - rank}, conditions {len(conds)}")
        for cnd in conds:
            print("   cond:", cnd)
        if n == 2:
            # conditions say k1, k2, w are constants: impose and solve
            kc = {k1: K1, k2: K2, w: W0}
            eqs2 = [e.subs(kc).doit() for e in eqs]
            cs = [cnd.subs(kc).doit() for cnd in conds]
            sol_c = sp.solve(cs, consts, dict=True)[0]
            print("   constants fixed:", sol_c)
            sol = sp.solve([e.subs(sol_c) for e in eqs2], unk, dict=True)[0]
            free = [u for u in unk if u not in sol]
            print("   free functions at order 2:", free)
            X[2] = Xn.subs(sol)
            # keep k1,k2,w constant from now on
            import nae
            globals()["_kc"] = kc
            X[1] = X[1]
            # substitute constants into the frame derivative by redefining D through substitution later
            def Dc(v, _D=D):
                return _D(v).subs(kc).doit()
            D = Dc
