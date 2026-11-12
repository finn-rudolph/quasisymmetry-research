"""Enumerate Fourier mode subsets of a superset for the doubly periodic QS system (dp_solver.py).
usage: dp_enum.py J K n sizes nstarts out.txt [seed] [stride offset]
Every subset (up to chi -> -chi) of the half-plane modes with |j|<=J, |k|<=K of the given sizes that contains
some j != 0 and some k != 0 is tried from nstarts random starts. Lines: modes | best res | #conv | non-Killing #."""
import sys, time, itertools, json, numpy as np, jax.numpy as jnp
from dp_solver import DP

J, K, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
sizes = [int(s) for s in sys.argv[4].split(",")]; nst = int(sys.argv[5]); out = sys.argv[6]
seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
stride, offset = (int(sys.argv[8]), int(sys.argv[9])) if len(sys.argv) > 9 else (1, 0)
sup = [(0, k) for k in range(1, K + 1)] + [(j, k) for j in range(1, J + 1) for k in range(-K, K + 1)]
dp = DP(sup, n)
nb = dp.nb[0]


def active(sub):
    m = np.zeros(nb, bool); m[0] = True
    for md in sub:
        i = sup.index(md); m[1 + 2 * i] = m[2 + 2 * i] = True
    a = np.concatenate([np.tile(m, n + 1)] * 3 + [np.ones(2 * n + 1, bool)])
    return np.nonzero(a)[0]


def lm(act, th0, maxit=150, tol=1e-13):
    th = np.zeros(dp.nth); th[act] = th0; mu = 1e-2
    r = np.asarray(dp.res(jnp.asarray(th))); f = np.linalg.norm(r)
    for it in range(maxit):
        Jm = np.asarray(dp.jac(jnp.asarray(th)))[:, act]; g = Jm.T @ r; H = Jm.T @ Jm; ok = False
        for _ in range(10):
            try:
                d = np.linalg.solve(H + mu * np.diag(np.diag(H) + 1e-12), -g)
            except np.linalg.LinAlgError:
                mu *= 8; continue
            th2 = th.copy(); th2[act] += d; r2 = np.asarray(dp.res(jnp.asarray(th2))); f2 = np.linalg.norm(r2)
            if np.isfinite(f2) and f2 < f:
                th, r, f, ok = th2, r2, f2, True; mu = max(mu / 5, 1e-14); break
            mu *= 8
        if not ok or f < tol: break
        if it == 40 and f > 1e-2: break
    return th, f


def canon(sub):
    flip = tuple(sorted((j, -k) if j != 0 else (j, k) for j, k in sub))
    return min(tuple(sorted(sub)), flip)


if __name__ == "__main__":
    rng = np.random.default_rng(seed); subs = []
    for sz in sizes:
        for sub in itertools.combinations(sup, sz):
            if canon(sub) != tuple(sorted(sub)): continue
            if not any(j != 0 for j, k in sub) or not any(k != 0 for j, k in sub): continue
            subs.append(sub)
    subs = subs[offset::stride]
    print("superset", len(sup), "subsets", len(subs), "grid", dp.Ns, dp.Nc, "unknowns(full)", dp.nth, flush=True)
    t0 = time.time(); fo = open(out, "a")
    for isub, sub in enumerate(subs):
        act = active(sub); best = np.inf; nconv = 0; nonk = []
        for i in range(nst):
            th, f = lm(act, rng.normal(size=act.size) * 0.7)
            best = min(best, f)
            if f < 1e-10:
                nconv += 1; inf = dp.info(jnp.asarray(th))
                if inf["kill"] > 1e-6:
                    nonk.append(dict(inf, res=float(f), th=[float(v) for v in th[act]]))
        line = dict(modes=sub, best=float(best), nconv=nconv, nonk=len(nonk))
        if nonk: line["sol"] = nonk[:2]
        fo.write(json.dumps(line) + "\n"); fo.flush()
        if nonk or isub % 20 == 0:
            print(isub, sub, f"best={best:.1e} conv={nconv} nonK={len(nonk)}",
                  (f"kill={nonk[0]['kill']:.2e} Bvar={nonk[0]['Bvar']:.2e} tau={nonk[0]['tau']:.4f}" if nonk else ""),
                  f"t={time.time()-t0:.0f}s", flush=True)
