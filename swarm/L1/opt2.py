"""Lead 1, main run: start from the exact vacuum field of the DESC boundary (neumann.py), add K SVD field modes of
the point-charge basis, minimise rms nu at training points with rho <= rho_max, anchored by lam*(B-B_start)/|B|
there; lam is lowered step by step (warm start). Every iterate is an exact vacuum field. Reports rms nu on
training and fresh points, field change, Killing defect.
usage: opt2.py NAME NEUFILE K RHOMAX "lam1,lam2,..." [maxfev per step] [npts per shell, train=fresh]"""
import sys, time, json, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
from vac import *
name, neu, K, rmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
lams = [float(v) for v in sys.argv[5].split(",")]
maxfev = int(sys.argv[6]) if len(sys.argv) > 6 else 40
nps = int(sys.argv[7]) if len(sys.argv) > 7 else 300
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
S0 = np.load(neu); ys, cN, G = S0["ys"], S0["c"], float(S0["G"])
# mode basis from 150 points per shell (all shells)
msel = np.concatenate([np.where(D["rho"] == r)[0][-150:] for r in np.unique(D["rho"])])
V, Ssv, _ = mode_basis(D, ys, K, pts=None) if False else (None, None, None)
w = 1 / np.linalg.norm(D["B"][msel], axis=1)
A1 = basis_jets(D["X"][msel], ys, NFP, order=1) * w[:, None, None]
U, Ssv, Vt = np.linalg.svd(A1.reshape(-1, ys.shape[0]), full_matrices=False)
V = Vt[:K].T / Ssv[:K] * np.sqrt(msel.size)
del A1, U
shells = [r for r in np.unique(D["rho"]) if r <= rmax + 1e-9]
tr = np.concatenate([np.where(D["rho"] == r)[0][:nps] for r in shells])
fr = np.concatenate([np.where(D["rho"] == r)[0][nps:2 * nps] for r in shells])


def jets(ii):
    J = G * phi_jets(D["X"][ii]); Mo = np.zeros((ii.size, 34, K))
    for s in range(0, ii.size, 100):
        A4 = basis_jets(D["X"][ii[s:s + 100]], ys, NFP)
        J[s:s + 100] += A4 @ cN
        Mo[s:s + 100] = np.einsum('pcs,sk->pck', A4, V)
    return J, Mo


J0t, Mt = jets(tr); J0f, Mf = jets(fr)
nu, dnu = make_nu()
J0t_j, Mt_j = jnp.array(J0t), jnp.array(Mt)
wt = 1 / np.linalg.norm(J0t[:, :3], axis=1)
L0 = (Mt[:, :3] * wt[:, None, None]).reshape(-1, K) / np.sqrt(3 * tr.size)   # rms |dB|/|B| over training pts = |L0 a|
nut = lambda a: np.array(nu(J0t_j + Mt_j @ jnp.array(a))) / np.sqrt(tr.size)  # so |nut| = rms nu
dnut = lambda a: np.array(jnp.einsum('pc,pck->pk', dnu(J0t_j + Mt_j @ jnp.array(a)), Mt_j)) / np.sqrt(tr.size)
rms = lambda v: float(np.sqrt(np.mean(v ** 2)))
nuf = lambda a: np.array(nu(jnp.array(J0f + Mf @ a)))
print(f"{name} {neu.split('/')[-1]} K {K} (s_K/s_1 {Ssv[K-1]/Ssv[0]:.1e}) rho_max {rmax}: {tr.size} train / {fr.size} fresh; setup {time.time()-t0:.0f}s", flush=True)
a = np.zeros(K)
f0 = nuf(a)
print(f"  start (exact vacuum field of the DESC boundary): rms nu train {np.linalg.norm(nut(a)):.3e} fresh {rms(f0):.3e}; Killing defect {killing_defect_jets(D['X'][fr], J0f):.3e}", flush=True)
for lam in lams:
    sol = least_squares(lambda a: np.concatenate([nut(a), lam * (L0 @ a)]), a, jac=lambda a: np.concatenate([dnut(a), lam * L0]),
                        method="lm", max_nfev=maxfev, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    a = sol.x
    Jf = J0f + Mf @ a; f1 = nuf(a)
    db = np.linalg.norm(Mf[:, :3] @ a, axis=1) / np.linalg.norm(Jf[:, :3], axis=1)
    rhof = D["rho"][fr]
    out = dict(name=name, neu=neu.split('/')[-1], K=K, rho_max=rmax, lam=lam, train=float(np.linalg.norm(nut(a))), fresh=rms(f1),
               fresh_by_shell=[rms(f1[rhof == r]) for r in shells], dB_rms=rms(db), dB_max=float(db.max()),
               killing=killing_defect_jets(D["X"][fr], Jf), nfev=int(sol.nfev), secs=round(time.time() - t0))
    print("  lam %.0e: rms nu train %.3e fresh %.3e | by shell %s | dB rms %.1e max %.1e | Killing %.3e | nfev %d %ds" % (
        lam, out["train"], out["fresh"], " ".join("%.1e" % v for v in out["fresh_by_shell"]), out["dB_rms"], out["dB_max"], out["killing"], sol.nfev, out["secs"]), flush=True)
    with open(f"swarm/L1/opt2_{name}.jsonl", "a") as fh:
        fh.write(json.dumps(out) + "\n")
    np.savez(f"swarm/L1/opt2_{name}_K{K}_r{rmax}_l{lam:g}.npz", a=a, c=cN + V @ a, ys=ys, G=G)
