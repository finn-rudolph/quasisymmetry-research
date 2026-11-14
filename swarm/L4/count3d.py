"""Formal linearised surface-free test in 3D at a point of an axisymmetric vacuum seed, exact mod p.

Seed chi0 = a*phi + f(R,z) (f = sum c_l r^l P_l), base point x0 = (R0, 0, z0).  Unknown: harmonic polynomial h of
degree <= N in (X,Y,Z) = x - x0 (free monomials: Z-exponent <= 1).  Equations: Taylor coefficients of
dT(h) = d/de det(grad F, grad G, grad H)[chi0 + e h] up to degree N-4.  Columns ordered by DESCENDING degree, so
the free columns of degree <= d give the dimension of the projection of the solution space onto d-jets.
Expected (rigidity): axisymmetric perturbations (2d+1 on d-jets of f(R,z), plus phi) + 4 rigid motions + 1 helical.
usage: count3d.py N a c1 c2 c3 c4 R0 z0"""
import sys, time, numpy as np, sympy as sp
from fractions import Fraction
from modp import P, Series, mm, rref, res, inv, nullspace, rank

x, y, z = sp.symbols('x y z')
R2 = x**2 + y**2
PL = [None, z, z**2 - R2 / 2, z**3 - sp.Rational(3, 2) * z * R2, z**4 - 3 * z**2 * R2 + sp.Rational(3, 8) * R2**2]


def harmonic_basis(S, N):
    """columns: harmonic polynomials with exactly one free monomial (Z-exponent <= 1) set to 1."""
    free = [m for m in S.mons if m[2] <= 1]
    Hm = np.zeros((S.n, len(free)), dtype=np.int64)
    for col, m in enumerate(free):
        Hm[S.idx[m], col] = 1
    for c in range(2, N + 1):
        for i, m in enumerate(S.mons):
            if m[2] != c:
                continue
            a_, b_ = m[0], m[1]
            row = np.zeros(len(free), dtype=np.int64)
            for (aa, bb, fac) in ((a_ + 2, b_, (a_ + 2) * (a_ + 1)), (a_, b_ + 2, (b_ + 2) * (b_ + 1))):
                j = S.idx.get((aa, bb, c - 2))
                if j is not None:
                    row = (row - fac * Hm[j]) % P
            Hm[i] = row * inv(c * (c - 1)) % P
    return Hm, np.array([sum(m) for m in free])


def main(N, a, cs, R0, z0):
    t0 = time.time()
    S = Series(3, N)
    shift = (sp.Rational(R0), 0, sp.Rational(z0))
    f = sum(sp.Rational(c) * PL[l] for l, c in enumerate(cs, start=1))
    # B0 = a(-y, x, 0)/(x^2+y^2) + grad f
    rho2 = S.from_poly(R2, (x, y, z), shift)
    irho2 = S.inv_series(rho2)
    B0 = []
    for k, comp in enumerate([-y, x, sp.Integer(0)]):
        v = S.mul(S.from_poly(comp, (x, y, z), shift), irho2) * res(a) % P
        B0.append((v + S.from_poly(sp.diff(f, (x, y, z)[k]), (x, y, z), shift)) % P)
    grad = lambda u: [S.d_(u, k) for k in range(3)]
    dot = lambda U, V: sum(S.mul(p_, q_) for p_, q_ in zip(U, V)) % P
    F0 = dot(B0, B0); G0 = dot(B0, grad(F0)); H0 = dot(B0, grad(G0))
    gF, gG, gH = grad(F0), grad(G0), grad(H0)
    cross = lambda U, V: [(S.mul(U[1], V[2]) - S.mul(U[2], V[1])) % P, (S.mul(U[2], V[0]) - S.mul(U[0], V[2])) % P,
                          (S.mul(U[0], V[1]) - S.mul(U[1], V[0])) % P]
    P1, P2, P3 = cross(gG, gH), cross(gH, gF), cross(gF, gG)
    T0 = dot(gF, P1)
    print(f"N={N} a={a} c={[str(c) for c in cs]} x0=({R0},0,{z0}); seed T0 jet zero: {not T0[S.deg <= N - 4].any()};"
          f" G0(x0)={G0[0]} |e|^2(x0)={dot(P3, P3)[0]} (residues); monomials {S.n}", flush=True)
    Hm, cdeg = harmonic_basis(S, N)
    Dm = [S.dmat(k) for k in range(3)]
    Mt = S.mulmat
    MB = [Mt(b) for b in B0]
    Bgrad = lambda X: sum(mm(MB[k], mm(Dm[k], X)) for k in range(3)) % P
    gradX = lambda X: [mm(Dm[k], X) for k in range(3)]
    gh = gradX(Hm)
    dF = 2 * Bgrad(Hm) % P
    dG = (sum(mm(Mt(gF[k]), gh[k]) for k in range(3)) + Bgrad(dF)) % P
    dH = (sum(mm(Mt(gG[k]), gh[k]) for k in range(3)) + Bgrad(dG)) % P
    dT = np.zeros_like(Hm)
    for Pv, dX in ((P1, dF), (P2, dG), (P3, dH)):
        g_ = gradX(dX)
        for k in range(3):
            dT = (dT + mm(Mt(Pv[k]), g_[k])) % P
    rows = dT[S.deg <= N - 4]
    order = np.argsort(-cdeg, kind='stable')
    A = rows[:, order]; degs = cdeg[order]
    print(f"  matrix {A.shape} built in {time.time() - t0:.0f}s", flush=True)
    r, piv = rref(A)
    free = sorted(set(range(A.shape[1])) - set(piv))
    fd = [int(degs[c]) for c in free]
    hist = {d: fd.count(d) for d in sorted(set(fd))}
    proj = [sum(1 for d_ in fd if d_ <= d) for d in range(N + 1)]
    print(f"  rank {r}, kernel {A.shape[1] - r}; free columns by degree {hist}", flush=True)
    print(f"  dim of projection onto d-jets, d=0..{N}: {proj}")
    print(f"  expected for rigidity (2d+1 axisym f + phi + 4 rigid + 1 helical, for d large enough): "
          f"{[2 * d + 1 + 6 for d in range(N + 1)]}  [time {time.time() - t0:.0f}s]", flush=True)
    # ---- certificate: the symmetric directions lie in the kernel and span its projection onto d-jets
    free_m = [m for m in S.mons if m[2] <= 1]
    fidx = [S.idx[m] for m in free_m]                       # full jet -> free coordinates (unsorted order)
    Kv = nullspace(A)                                        # in sorted (descending) column order
    Kfree = np.zeros_like(Kv); Kfree[order] = Kv             # back to free-monomial order
    sym = []
    X, Y, Z = (S.var(k) for k in range(3))
    xx = (S.const(Fraction(R0)) + X) % P; yy = Y; zz = (S.const(Fraction(z0)) + Z) % P
    # phi jet: d_Y phi = x/(x^2+y^2), phi = 0 on Y = 0
    dyphi = S.mul(xx, irho2); phi = S.zero()
    for i, m in enumerate(S.mons):
        if m[1] >= 1:
            phi[i] = dyphi[S.idx[(m[0], m[1] - 1, m[2])]] * inv(m[1]) % P
    sym += [phi, B0[0], B0[1], (S.mul(yy, B0[2]) - S.mul(zz, B0[1])) % P, (S.mul(zz, B0[0]) - S.mul(xx, B0[2])) % P,
            S.mul(phi, B0[2])]
    names = ['phi', 'transl x', 'transl y', 'rot x', 'rot y', 'helical']
    # residual of dT on these (should vanish to degree N-4 up to truncation of the products)
    # axisymmetric harmonic jets: harmonic h with d_phi h = 0 to degree N-1
    dphi = (mm(Mt(xx), Dm[1]) - mm(Mt(yy), Dm[0])) % P
    Ax = nullspace(mm(dphi, Hm)[S.deg <= N - 1])             # free-coordinate vectors (unsorted order)
    Sfree = np.array([[v[i] for i in fidx] for v in sym], dtype=np.int64).T
    Sym = np.hstack([Ax, Sfree]) % P
    cdeg_u = np.array([sum(m) for m in free_m])
    out = []
    for d in range(2, N - 2):
        sel = cdeg_u <= d
        rk, rs, ru = rank(Kfree[sel]), rank(Sym[sel]), rank(np.hstack([Kfree, Sym])[sel])
        out.append(f"d={d}: ker {rk}, sym {rs}, union {ru}")
    print("  d-jets (kernel / symmetric directions / union):", "; ".join(out), flush=True)
    print(f"  symmetric directions used: {Ax.shape[1]} axisymmetric + {names}", flush=True)


if __name__ == "__main__":
    N = int(sys.argv[1]); a = Fraction(sys.argv[2]); cs = [Fraction(c) for c in sys.argv[3:7]]
    main(N, a, cs, Fraction(sys.argv[7]), Fraction(sys.argv[8]))
