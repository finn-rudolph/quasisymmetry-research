"""Minimise the surface-free QS measure nu over exact vacuum fields B = G grad(phi) + sum_j a_j b_j, b_j the K
leading SVD modes of the point-charge basis (vac.py), in the region rho <= rho_max of the DESC configuration.
Start: least-squares fit of DESC's B in the same K-dim space (G fixed by it). Report rms nu on training and
fresh points, distance moved, Killing defect.  usage: opt_nu.py NAME OFFSET nt nz K RHOMAX [maxfev] [tag]"""
import sys, time, json, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
from vac import *
name, off, nt, nz, K, rmax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
maxfev = int(sys.argv[7]) if len(sys.argv) > 7 else 60
tag = sys.argv[8] if len(sys.argv) > 8 else ""
lam = float(sys.argv[9]) if len(sys.argv) > 9 else 0.0
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
ys = sources(D, nt, nz, off)
V, S, A1 = mode_basis(D, ys, K)
w = 1 / np.linalg.norm(D["B"], axis=1)
gphi = phi_jets(D["X"])[:, :3] * w[:, None]
M1 = np.concatenate([gphi[:, :, None], np.einsum('pcs,sk->pck', A1, V)], 2).reshape(-1, K + 1)
sol, *_ = np.linalg.lstsq(M1, (D["B"] * w[:, None]).ravel(), rcond=None)
G, a0 = sol[0], sol[1:]
fiterr = np.linalg.norm((M1 @ sol).reshape(-1, 3) - D["B"] * w[:, None], axis=1)
inreg = D["rho"] <= rmax + 1e-9
idx = np.arange(D["rho"].size)
tr, fr = idx[inreg & (idx % 2 == 0)], idx[inreg & (idx % 2 == 1)]


def jets(ii):
    Mo = np.zeros((ii.size, 34, K))
    for s in range(0, ii.size, 200):
        Mo[s:s + 200] = np.einsum('pcs,sk->pck', basis_jets(D["X"][ii[s:s + 200]], ys, NFP), V)
    return G * phi_jets(D["X"][ii]), Mo


J0t, Mt = jets(tr); J0f, Mf = jets(fr)
nu, dnu = make_nu()
Mt_j = jnp.array(Mt)
wt = 1 / np.linalg.norm(J0t[:, :3] + Mt[:, :3] @ a0, axis=1)
Lt = (Mt[:, :3] * wt[:, None, None]).reshape(-1, K) * lam / np.sqrt(3)     # anchor rows: lam * (B(a)-B(a0))/|B|
nut = lambda a: np.array(nu(jnp.array(J0t) + Mt_j @ jnp.array(a)))
res = lambda a: np.concatenate([nut(a), Lt @ (a - a0)]) if lam > 0 else nut(a)
jac = lambda a: (lambda Jn: np.concatenate([Jn, Lt]) if lam > 0 else Jn)(np.array(jnp.einsum('pc,pck->pk', dnu(jnp.array(J0t) + Mt_j @ jnp.array(a)), Mt_j)))
nuf = lambda a: np.array(nu(jnp.array(J0f + Mf @ a)))
rms = lambda v: float(np.sqrt(np.mean(v ** 2)))
print(f"{name} off {off} sources {nt}x{nz} K {K} rho_max {rmax}: {tr.size} train / {fr.size} fresh pts; sing. values s_K/s_1 {S[K-1]/S[0]:.1e};"
      f" DESC fit rms err {rms(fiterr[inreg]):.1e} (all rho {rms(fiterr):.1e}); setup {time.time()-t0:.0f}s", flush=True)
r0, f0 = nut(a0), nuf(a0)
kd0 = killing_defect_jets(D["X"][fr], J0f + Mf @ a0)
sol = least_squares(res, a0, jac=jac, method="lm", max_nfev=maxfev, xtol=1e-15, ftol=1e-15, gtol=1e-15)
a = sol.x
r1, f1 = nut(a), nuf(a)
Jf = J0f + Mf @ a
kd1 = killing_defect_jets(D["X"][fr], Jf)
db = np.linalg.norm(np.einsum('pck,k->pc', Mf[:, :3], a - a0), axis=1) / np.linalg.norm(Jf[:, :3], axis=1)
Bm = np.linalg.norm(Jf[:, :3], axis=1)
out = dict(name=name, lam=lam, off=off, nt=nt, nz=nz, K=K, rho_max=rmax, train_before=rms(r0), fresh_before=rms(f0), train_after=rms(r1), fresh_after=rms(f1),
           fresh_median_after=float(np.median(np.abs(f1))), dB_rms=rms(db), dB_max=float(db.max()), killing_before=kd0, killing_after=kd1,
           Bmax_over_Bmin=float(Bm.max() / Bm.min()), nfev=int(sol.nfev), status=int(sol.status), secs=time.time() - t0)
print(json.dumps(out), flush=True)
np.savez(f"swarm/L1/opt_{name}_{nt}x{nz}_K{K}_r{rmax}_l{lam}{tag}.npz", a=a, a0=a0, G=G, V=V, ys=ys)
with open(f"swarm/L1/opt_{name}.jsonl", "a") as fh:
    fh.write(json.dumps(out) + "\n")
