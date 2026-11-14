"""Exact vacuum field of a DESC boundary: B = G grad(phi) + grad(chi), chi from point charges (vac.py), with
B.n = 0 at collocation points on the boundary (G fixed: overall scale). Convergence of the jets with the number of
sources, and nu at interior points.  usage: neumann.py NAME OFFSET nt,nz [nt,nz ...]"""
import sys, numpy as np, jax.numpy as jnp
from vac import *
name, off = sys.argv[1], float(sys.argv[2])
grids = [tuple(int(v) for v in g.split(",")) for g in sys.argv[3:]]
D = load(name); NFP = int(D["NFP"])
nu, dnu = make_nu()
G = 1.0
# test points: shells .2 .5 .8, 150 each
sel = np.concatenate([np.where(D["rho"] == r)[0][:150] for r in (0.2, 0.5, 0.8)])
xt = D["X"][sel]; J0 = G * phi_jets(xt)
prev = None
for nt, nz in grids:
    ys = sources(D, nt, nz, off); Ns = ys.shape[0]
    mb_t, mb_z = 3 * nt, 3 * nz                                           # collocation grid, ~9x oversampled
    tb = 2 * np.pi * (np.arange(mb_t) + 0.25) / mb_t; zb = np.pi / NFP * (np.arange(mb_z) + 0.5) / mb_z
    TB, ZB = np.meshgrid(tb, zb, indexing="ij")
    xb, nb = surface_xyz(D, TB.ravel(), ZB.ravel())
    Ab = basis_jets(xb, ys, NFP, order=1)
    Mb = np.einsum('pck,pc->pk', Ab, nb); rb = -G * np.einsum('pc,pc->p', phi_jets(xb)[:, :3], nb)
    sc = np.linalg.norm(Mb, axis=0)
    c, *_ = np.linalg.lstsq(Mb / sc, rb, rcond=1e-14); c /= sc
    # check on an offset (fresh) boundary grid
    TB2, ZB2 = np.meshgrid(tb + np.pi / mb_t, zb + np.pi / NFP / mb_z / 2, indexing="ij")
    xb2, nb2 = surface_xyz(D, TB2.ravel(), ZB2.ravel())
    Bb2 = G * phi_jets(xb2)[:, :3] + np.einsum('pck,k->pc', basis_jets(xb2, ys, NFP, order=1), c)
    bn = np.abs(np.einsum('pc,pc->p', Bb2, nb2)) / np.linalg.norm(Bb2, axis=1)
    J = J0 + basis_jets(xt, ys, NFP) @ c
    Bt = J[:, :3]
    Bd = D["B"][sel] / np.linalg.norm(D["B"][sel], axis=1, keepdims=True) * np.linalg.norm(Bt, axis=1, keepdims=True)
    scale = np.sum(Bt * D["B"][sel]) / np.sum(D["B"][sel] ** 2)
    ed = np.linalg.norm(Bt / scale - D["B"][sel], axis=1) / np.linalg.norm(D["B"][sel], axis=1)
    nv = np.abs(np.array(nu(jnp.array(J))))
    line = f"Ns {Ns:4d} ({nt}x{nz}) colloc {xb.shape[0]} | B.n/|B| fresh max {bn.max():.1e} rms {np.sqrt(np.mean(bn**2)):.1e} | vs DESC (scaled) rms {np.sqrt(np.mean(ed**2)):.1e} max {ed.max():.1e}"
    line += " | rms nu at rho .2/.5/.8: " + " ".join("%.2e" % np.sqrt(np.mean(nv[i*150:(i+1)*150] ** 2)) for i in range(3))
    if prev is not None:
        line += " | jet change orders 1-4: " + " ".join("%.0e" % (np.linalg.norm(J[:, OFF[k]:OFF[k+1]] - prev[:, OFF[k]:OFF[k+1]]) / np.linalg.norm(J[:, OFF[k]:OFF[k+1]])) for k in range(4))
    print(line, flush=True)
    prev = J
    np.savez(f"swarm/L1/neu_{name}_{nt}x{nz}_o{off}.npz", ys=ys, G=G, c=c)
