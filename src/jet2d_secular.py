"""Secular-in-phi first-order quasisymmetric deformations of an axisymmetric seed:
        delta y = phi * s0(R, Z) + yb(R, Z).
Linearising the two-profile system gives   A s0 = 0,   A yb + A_phi s0 + P (dc, dd) = 0.
The helical (pitch) deformation has s0 = d(seed)/dZ.  At a purely poloidal seed (J.B = 0)
there is one more; this script finds its generator s0 in cylindrical components.

Run:  .venv/bin/python src/jet2d_secular.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from jets2d import Alg2, Pack2

jax.config.update("jax_enable_x64", True)


def residual(pk, y, yp, c, d):
    A = pk.alg
    BR, Bph, BZ, psi = pk.unpack(y)
    BRp, Bphp, BZp, psip = pk.unpack(yp)
    B, Bp = [BR, Bph, BZ], [BRp, Bphp, BZp]
    g = A.grad(psi, psip)
    b2 = A.dot(B, B)
    J = A.curl(B, Bp)
    C, D = A.poly(c, psi), A.poly(d, psi)
    gxB = A.cross(g, B)
    E3 = [A.mul(b2, J[i]) + A.mul(C, B[i]) + gxB[i] + A.mul(A.mul(D, b2), B[i]) for i in range(3)]
    return pk.eq([A.div(B, Bp), A.dot(B, g)] + E3)


def seed(A, c1, c3, c4, I0):
    R2, Z2 = A.mul(A.R, A.R), A.mul(A.Z, A.Z)
    R4 = A.mul(R2, R2)
    Psi = c1 / 8 * R4 + c3 * R2 + c4 * (R4 - 4 * A.mul(R2, Z2))
    psi = -c1 * Psi
    return [A.mul(A.invR, A.d(Psi, 1)), I0 * A.invR, -A.mul(A.invR, A.d(Psi, 0)), psi - A.const(psi[0, 0])], Psi


def kern(M, tol=1e-10):
    dr, dc = np.ones(M.shape[0]), np.ones(M.shape[1])
    for _ in range(8):
        X = M * dr[:, None] * dc[None, :]
        rn = np.linalg.norm(X, axis=1); rn[rn == 0] = 1; dr /= np.sqrt(rn)
        X = M * dr[:, None] * dc[None, :]
        cn = np.linalg.norm(X, axis=0); cn[cn == 0] = 1; dc /= np.sqrt(cn)
    U, s, Vt = np.linalg.svd(M * dr[:, None] * dc[None, :], full_matrices=True)
    r = int(np.sum(s > tol * s[0]))
    return Vt[r:].T, dc


def analyse(N, I0, label, R0=1.1, Z0=0.17, rho=0.35):
    A = Alg2(N, R0, Z0, rho)
    pk = Pack2(A)
    fields, Psi = seed(A, 1.3, -0.45, 0.11, I0)
    y0 = pk.pack(fields)
    zero, n1 = jnp.zeros(pk.ny), N + 1
    c0 = jnp.zeros(n1).at[0].set(-1.3 * I0)                     # C = p'(Psi) I = -c1 I0, D = 0
    d0 = jnp.zeros(n1)
    print(f"\n== {label}: N={N}, seed residual {float(jnp.max(jnp.abs(residual(pk, y0, zero, c0, d0)))):.1e}")
    Am, Ap, Pc, Pd = (np.asarray(m) for m in jax.jacfwd(residual, argnums=(1, 2, 3, 4))(pk, y0, zero, c0, d0))
    ny, ne = pk.ny, Am.shape[0]
    M = np.block([[Am, np.zeros((ne, ny + 2 * n1))], [Ap, Am, Pc, Pd]])
    Z, dc = kern(M)
    low = np.concatenate([pk.degy <= 4, np.zeros(ny + 2 * n1, dtype=bool)])
    sv = np.linalg.svd(Z[low], compute_uv=False)
    k = int(np.sum(sv > 1e-6))
    print(f"   generators s0 of secular deformations (4-jets): dimension {k}   (singular values {np.round(sv[:k + 1], 8)})")
    # physical s0 vectors
    U, _, Vt = np.linalg.svd(Z[low], full_matrices=False)
    S0 = (Z @ Vt[:k].T * dc[:, None])[:ny]
    dZ = pk.pack([A.d(f, 1) for f in fields])                    # helical generator d(seed)/dZ
    coef, *_ = np.linalg.lstsq(S0, np.asarray(dZ), rcond=None)
    print("   d(seed)/dZ is one of them: relative residual %.1e" % (np.linalg.norm(S0 @ coef - dZ) / np.linalg.norm(dZ)))
    # chain of length 3:  delta y = phi^2 s2 + phi s1 + s0
    zb = np.zeros((ne, ny))
    zp = np.zeros((ne, 2 * n1))
    M3 = np.block([[Am, zb, zb, zp], [2 * Ap, Am, zb, zp], [zb, Ap, Am, np.concatenate([Pc, Pd], axis=1)]])
    Z3, dc3 = kern(M3)
    low3 = np.concatenate([pk.degy <= 4, np.zeros(2 * ny + 2 * n1, dtype=bool)])
    sv3 = np.linalg.svd(Z3[low3], compute_uv=False)
    k3 = int(np.sum(sv3 > 1e-6))
    print(f"   phi^2-chains: admissible leading terms s2 (4-jets): dimension {k3}   (singular values {np.round(sv3[:k3 + 1], 8)})")
    S2 = None
    if k3:
        _, _, Vt3 = np.linalg.svd(Z3[low3], full_matrices=False)
        full = Z3 @ Vt3[:k3].T * dc3[:, None]
        S2 = [full[:ny], full[ny:2 * ny], full[2 * ny:3 * ny], full[3 * ny:]]
    return A, pk, S0, np.asarray(dZ), fields, Psi, S2


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    analyse(N, 1.9, "generic seed with toroidal field (I0 = 1.9)")
    A, pk, S0, dZ, fields, Psi, S2 = analyse(N, 0.0, "purely poloidal seed (I0 = 0)")
    if S2 is not None:
        s2, s1, s0v, prof = (v[:, 0] for v in S2)
        names = ["B_R", "B_phi", "B_Z", "psi"]
        for nm, vec in (("s2", s2), ("s1", s1), ("s0", s0v)):
            print(f"   {nm}: norms of (B_R, B_phi, B_Z, psi) parts:", np.round([np.linalg.norm(vec[i * pk.m:(i + 1) * pk.m]) for i in range(4)], 6))
        print("   profile perturbations (dC coefficients, dD coefficients):", np.round(prof[:3], 6), np.round(prof[A.N + 1:A.N + 4], 6))
        # is s2 proportional to the seed itself or to simple fields?
        y0v = np.asarray(pk.pack(fields))
        for nm, cand in (("seed y0", y0v), ("d(seed)/dZ", dZ)):
            cf = float(cand @ s2 / (cand @ cand))
            print(f"   s2 vs {nm}: relative residual of best multiple {np.linalg.norm(s2 - cf * cand) / np.linalg.norm(s2):.2e}")
    if S0.shape[1] >= 2:
        q = dZ / np.linalg.norm(dZ)
        new = S0 - np.outer(q, q @ S0)
        U, s, _ = np.linalg.svd(new, full_matrices=False)
        g = U[:, 0]
        comp = [np.linalg.norm(g[i * pk.m:(i + 1) * pk.m]) for i in range(4)]
        print("   new generator, norm of its (B_R, B_phi, B_Z, psi) parts:", np.round(comp, 6))
        # compare its B_phi part with 1/R (toroidal vacuum field) and with Psi-dependent I(Psi)/R
        bphi = g[pk.m:2 * pk.m]
        invR = np.asarray(pk.pack([A.invR] * 4))[: pk.m]
        PsiR = np.asarray(pk.pack([A.mul(Psi - A.const(Psi[0, 0]), A.invR)] * 4))[: pk.m]
        Psi2R = np.asarray(pk.pack([A.mul(A.mul(Psi - A.const(Psi[0, 0]), Psi - A.const(Psi[0, 0])), A.invR)] * 4))[: pk.m]
        for nm, basis in (("1/R", [invR]), ("1/R, Psi/R", [invR, PsiR]), ("1/R, Psi/R, Psi^2/R", [invR, PsiR, Psi2R])):
            Bm = np.stack(basis, axis=1)
            cf, *_ = np.linalg.lstsq(Bm, bphi, rcond=None)
            print(f"   B_phi part fitted by span({nm}): residual {np.linalg.norm(Bm @ cf - bphi) / np.linalg.norm(bphi):.1e}  coefficients {np.round(cf, 5)}")
