"""Fit the exact vacuum representation of vac.py to DESC's field (volume least squares) and solve the Neumann
problem B.n = 0 on the DESC boundary (G fixed by the volume fit). Report errors on fitting and fresh points,
nu on the fitted field, and the Killing defect.
usage: fit_desc.py NAME OFFSET nt,nz [nt,nz ...]"""
import sys, numpy as np, jax.numpy as jnp
from vac import *
name, off = sys.argv[1], float(sys.argv[2])
grids = [tuple(int(v) for v in g.split(",")) for g in sys.argv[3:]]
D = load(name); NFP = int(D["NFP"])
X, B = D["X"], D["B"]; P = X.shape[0]
tr = np.arange(P) % 2 == 0; fr = ~tr
w = 1 / np.linalg.norm(B, axis=1)
gphi = phi_jets(X)[:, :3]
# boundary collocation points (half period, both theta halves)
rng = np.random.default_rng(5)
tb, zb = 2 * np.pi * rng.random(1500), np.pi / NFP * rng.random(1500)
xb, nb = surface_xyz(D, tb, zb)
gphib = phi_jets(xb)[:, :3]
nu, dnu = make_nu()
sel = np.where(fr)[0][::4]          # 500 fresh points for nu
print(f"{name}: NFP {NFP}, offset {off}, {tr.sum()} fit / {fr.sum()} fresh points; columns: Ns, cond-ish, volume fit rel err (rms, max) fit/fresh,"
      " Neumann: max |B.n|/|B| on fresh boundary pts, rel diff to DESC (rms, max), G")
for nt, nz in grids:
    ys = sources(D, nt, nz, off); Ns = ys.shape[0]
    A1 = basis_jets(X, ys, NFP, order=1)                 # [P,3,Ns]
    M = np.concatenate([gphi[:, :, None], A1], 2) * w[:, None, None]
    sol, *_ = np.linalg.lstsq(M[tr].reshape(-1, Ns + 1), (B * w[:, None])[tr].ravel(), rcond=1e-13)
    E = (np.einsum('pck,k->pc', M, sol) - B * w[:, None])
    e = np.linalg.norm(E, axis=1)
    G = sol[0]
    # Neumann: B.n = 0 on boundary with G fixed
    Ab = basis_jets(xb, ys, NFP, order=1)
    Mb = np.einsum('pck,pc->pk', Ab, nb); rb = -G * np.einsum('pc,pc->p', gphib, nb)
    bt = np.arange(xb.shape[0]) % 2 == 0
    cN, *_ = np.linalg.lstsq(Mb[bt], rb[bt], rcond=1e-13)
    BN = G * gphi + np.einsum('pck,k->pc', A1, cN)
    BbN = G * gphib + np.einsum('pck,k->pc', Ab, cN)
    bn = np.abs(np.einsum('pc,pc->p', BbN, nb))[~bt] / np.linalg.norm(BbN[~bt], axis=1)
    eN = np.linalg.norm(BN - B, axis=1) * w
    # nu on both fields at fresh points
    A4 = basis_jets(X[sel], ys, NFP)
    J0 = phi_jets(X[sel])
    nuF = np.array(nu(jnp.array(G * J0 + A4 @ sol[1:])))
    nuN = np.array(nu(jnp.array(G * J0 + A4 @ cN)))
    print(f"Ns {Ns:4d} ({nt}x{nz}) vol fit {np.sqrt(np.mean(e[tr]**2)):.1e} {e[tr].max():.1e} / {np.sqrt(np.mean(e[fr]**2)):.1e} {e[fr].max():.1e} |"
          f" Neumann B.n {bn.max():.1e}, vs DESC {np.sqrt(np.mean(eN**2)):.1e} {eN.max():.1e} | G {G:.6f} |c| {np.linalg.norm(sol[1:]):.1e} {np.linalg.norm(cN):.1e}"
          f" | rms nu fit {np.sqrt(np.mean(nuF**2)):.2e} Neumann {np.sqrt(np.mean(nuN**2)):.2e}", flush=True)
    print("    fresh rms err by shell rho=.2,.4,.6,.8,1: fit " + " ".join("%.1e" % np.sqrt(np.mean(e[fr & (D['rho'] == r)] ** 2)) for r in (.2, .4, .6, .8, 1.)) +
          " | Neumann vs DESC " + " ".join("%.1e" % np.sqrt(np.mean(eN[fr & (D['rho'] == r)] ** 2)) for r in (.2, .4, .6, .8, 1.)), flush=True)
    np.savez(f"swarm/L1/sol_{name}_{nt}x{nz}_o{off}.npz", ys=ys, G=G, c_fit=sol[1:], c_neu=cN)
