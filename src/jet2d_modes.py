"""Linearised quasisymmetric MHS about an axisymmetric seed, per toroidal dependence exp(nu*phi).

For a perturbation y1(R,Z) exp(nu phi) the linearised prolonged system is
J(nu) y1 = 0 with J(nu) = A + nu A_phi (tall for N >= 10).  Non-trivial formal
solutions exist only for special nu; sigma_min(J(nu)) = 0 detects them.
nu = +-i are the rigid tilts/shifts of the symmetry axis (integer n = 1).

Run:  .venv/bin/python src/jet2d_modes.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from jets2d import Alg2, Pack2, residual_qs, residual_mhs, seed_solovev


def build(N, R0, Z0, rho, params):
    A = Alg2(N, R0, Z0, rho)
    pk = Pack2(A)
    y0 = pk.pack(seed_solovev(A, *params))
    zero = jnp.zeros(pk.ny)
    Jc = np.asarray(jax.jacfwd(lambda c: residual_qs(pk, y0, zero, c))(jnp.zeros(N + 1)))
    c, *_ = np.linalg.lstsq(Jc, -np.asarray(residual_qs(pk, y0, zero, jnp.zeros(N + 1))), rcond=None)
    c = jnp.asarray(c)
    res = float(jnp.max(jnp.abs(residual_qs(pk, y0, zero, c))))
    Aq = np.asarray(jax.jacfwd(lambda y: residual_qs(pk, y, zero, c))(y0))
    Ap = np.asarray(jax.jacfwd(lambda yp: residual_qs(pk, y0, yp, c))(zero))
    Am = np.asarray(jax.jacfwd(lambda y: residual_mhs(pk, y, zero))(y0))
    Amp = np.asarray(jax.jacfwd(lambda yp: residual_mhs(pk, y0, yp))(zero))
    return dict(pk=pk, y0=y0, c=c, res=res, Aq=Aq, Ap=Ap, Am=Am, Amp=Amp, Jc=Jc)


def scales(M):
    dr, dc = np.ones(M.shape[0]), np.ones(M.shape[1])
    for _ in range(8):
        X = np.abs(M) * dr[:, None] * dc[None, :]
        rn = np.linalg.norm(X, axis=1); rn[rn == 0] = 1; dr /= np.sqrt(rn)
        X = np.abs(M) * dr[:, None] * dc[None, :]
        cn = np.linalg.norm(X, axis=0); cn[cn == 0] = 1; dc /= np.sqrt(cn)
    return dr, dc


def kernel_dims(b, nu, Ks, tol=1e-9, which="q"):
    """Complex dimension of K-jets of formal solutions with dependence exp(nu phi)."""
    pk = b["pk"]
    A, Ap = (b["Aq"], b["Ap"]) if which == "q" else (b["Am"], b["Amp"])
    J = A + nu * Ap
    dr, dc = scales(np.abs(A) + np.abs(Ap))
    U, s, Vh = np.linalg.svd(J * dr[:, None] * dc[None, :], full_matrices=True)
    r = int(np.sum(s > tol * s[0]))
    Z = Vh[r:].conj().T
    out = []
    for K in Ks:
        if Z.shape[1] == 0:
            out.append(0)
            continue
        # Z has orthonormal columns: an ABSOLUTE threshold separates true solutions from
        # top-degree truncation junk (kernel vectors whose low-order jets vanish)
        sv = np.linalg.svd(Z[pk.degy <= K], compute_uv=False)
        out.append(int(np.sum(sv > 1e-6)))
    return out, (s[r - 1] / s[0] if r else 0.0, s[r] / s[0] if r < len(s) else 0.0), Z * dc[:, None]


def indicator(b, nu, sc, K=1):
    """Continuous detector of formal solutions with non-zero K-jet: smallest singular value of the
    low-order columns of J(nu) after projecting out the column space of the remaining columns."""
    dr, dc = sc
    J = (b["Aq"] + nu * b["Ap"]) * dr[:, None] * dc[None, :]
    low = b["pk"].degy <= K
    Q, R = np.linalg.qr(J[:, ~low])
    d = np.abs(np.diag(R))
    Q = Q[:, d > 1e-11 * d.max()]
    Jl = J[:, low]
    Jl = Jl - Q @ (Q.conj().T @ Jl)
    return np.linalg.svd(Jl, compute_uv=False)[-1] / np.linalg.norm(J[:, low], 2)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    b = build(N, 1.1, 0.17, 0.35, (1.3, 0.7, -0.45, 0.11, 1.9))
    pk = b["pk"]
    print(f"N={N}: seed residual {b['res']:.1e}; unknowns {pk.ny}, equations {b['Aq'].shape[0]}")
    Ks = [0, 1, 2, 3, 4, 5]
    print("nu          : complex dim of K-jets, K=0..5      [MHS for comparison]   (sv gap)")
    for nu in [1j, 2j, 3j, 0.5j, 1.0, 0.3 + 0.7j]:
        dq, gap, _ = kernel_dims(b, nu, Ks)
        dm, _, _ = kernel_dims(b, nu, Ks, which="m")
        print(f"{nu!s:11s} : {dq}   {dm}   ({gap[0]:.1e}/{gap[1]:.1e})")
    # search the complex nu plane for further special values
    sc = scales(np.abs(b["Aq"]) + np.abs(b["Ap"]))
    re = np.linspace(-3, 3, 61)
    im = np.linspace(0, 5, 51)
    G = np.array([[indicator(b, x + 1j * y, sc) for x in re] for y in im])
    print("indicator over grid: median %.2e, min %.2e" % (np.median(G), G.min()))
    cand = sorted((G[i, j], re[j], im[i]) for i in range(len(im)) for j in range(len(re)))
    print("smallest grid values (indicator, Re nu, Im nu):")
    for row in cand[:8]:
        print("   %.3e  %+.2f %+.2f" % row)
    # local minima of the indicator on the grid
    print("strict local minima of the grid:")
    for i in range(len(im)):
        for j in range(len(re)):
            nb = [G[a, c] for a in range(max(i - 1, 0), min(i + 2, len(im)))
                  for c in range(max(j - 1, 0), min(j + 2, len(re))) if (a, c) != (i, j)]
            if G[i, j] < min(nb):
                print("   nu = %+.2f %+.2fi   indicator %.3e" % (re[j], im[i], G[i, j]))
