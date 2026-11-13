"""Toroidal (doubly periodic) STRONG quasisymmetry WITHOUT force balance: Burby et al.'s admissibility
problem on a toroidal shell, by brute force.  Uses C5's solver (snapshot dp_solver_c5.py) with the
force-balance residual R4b removed:

  map x(r,s,c), 2pi-periodic in s (u = x_s, a circle action) and c;  bh = x_c + tau(r) x_s ~ B
  (1) det[x_r,x_s,x_c] = 1   (2) |bh|^2 = beta(r,c)   (3) x_s.bh = chat(r)  [variant "free": chat(r,c)]
  (4a) x_r.bh has no s-dependence.
These are exactly: div u = div B = 0, [u,B] = 0, S_u B = 0 (L_u B^flat = 0), u = x_s.

usage: dp_strong.py J K n sizes nstarts out.txt [seed] [variant: flux|free] [stride offset]
"""
import sys, time, itertools, json, numpy as np, jax, jax.numpy as jnp
from dp_solver_c5 import DP

jax.config.update("jax_enable_x64", True)


class DPS(DP):
    variant = "flux"

    def _res(self, th):
        n = self.n; q = self.quantities(th)
        beta, c3, det, W = q["beta"], q["c3"], q["det"], q["W"]
        R1 = det - jnp.concatenate([jnp.ones((1,) + det.shape[1:]), jnp.zeros((n - 1,) + det.shape[1:])])
        R2 = beta - jnp.mean(beta, axis=1, keepdims=True)
        if self.variant == "flux":
            R3 = c3 - jnp.mean(c3, axis=(1, 2), keepdims=True)
        else:
            R3 = c3 - jnp.mean(c3, axis=1, keepdims=True)
        R4a = W - jnp.mean(W, axis=1, keepdims=True)
        sc = 1.0 / np.sqrt(self.Ns * self.Nc)
        return jnp.concatenate([jnp.ravel(R1) * sc, jnp.ravel(R2) * sc, jnp.ravel(R3) * sc, jnp.ravel(R4a) * sc])


def make(sup, n, variant):
    DPS.variant = variant
    return DPS(sup, n)


def active(dp, sup, sub, n):
    nb = dp.nb[0]
    m = np.zeros(nb, bool); m[0] = True
    for md in sub:
        i = sup.index(md); m[1 + 2 * i] = m[2 + 2 * i] = True
    # tau active, lam inactive (unused without force balance)
    a = np.concatenate([np.tile(m, n + 1)] * 3 + [np.ones(n + 1, bool), np.zeros(n, bool)])
    return np.nonzero(a)[0]


def lm(dp, act, th0, maxit=150, tol=1e-13):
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
    J, K, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    sizes = [int(s) for s in sys.argv[4].split(",")]; nst = int(sys.argv[5]); out = sys.argv[6]
    seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    variant = sys.argv[8] if len(sys.argv) > 8 else "flux"
    stride, offset = (int(sys.argv[9]), int(sys.argv[10])) if len(sys.argv) > 10 else (1, 0)
    sup = [(0, k) for k in range(1, K + 1)] + [(j, k) for j in range(1, J + 1) for k in range(-K, K + 1)]
    dp = make(sup, n, variant)
    rng = np.random.default_rng(seed); subs = []
    for sz in sizes:
        for sub in itertools.combinations(sup, sz):
            if canon(sub) != tuple(sorted(sub)): continue
            if not any(j != 0 for j, k in sub) or not any(k != 0 for j, k in sub): continue
            subs.append(sub)
    subs = subs[offset::stride]
    print("variant", variant, "superset", len(sup), "subsets", len(subs), "grid", dp.Ns, dp.Nc, flush=True)
    t0 = time.time(); fo = open(out, "a"); tot_conv = tot_nonk = tot_nonk_var = 0
    for isub, sub in enumerate(subs):
        act = active(dp, sup, sub, n); best = np.inf; nconv = 0; nonk = []
        for i in range(nst):
            th, f = lm(dp, act, rng.normal(size=act.size) * 0.7)
            best = min(best, f)
            if f < 1e-10:
                nconv += 1; inf = dp.info(jnp.asarray(th))
                if inf["kill"] > 1e-6:
                    nonk.append(dict(inf, res=float(f), th=[float(v) for v in th[act]]))
        tot_conv += nconv; tot_nonk += len(nonk); tot_nonk_var += sum(1 for s in nonk if s["Bvar"] > 1e-6)
        line = dict(modes=sub, best=float(best), nconv=nconv, nonk=len(nonk))
        if nonk: line["sol"] = nonk[:2]
        fo.write(json.dumps(line) + "\n"); fo.flush()
        if nonk or isub % 20 == 0:
            print(isub, sub, f"best={best:.1e} conv={nconv} nonK={len(nonk)}",
                  (f"kill={nonk[0]['kill']:.2e} Bvar={nonk[0]['Bvar']:.2e} tau={nonk[0]['tau']:.4f}" if nonk else ""),
                  f"t={time.time()-t0:.0f}s", flush=True)
    print(f"TOTAL subsets {len(subs)} converged starts {tot_conv} non-Killing {tot_nonk} non-Killing with Bvar>1e-6 {tot_nonk_var}", flush=True)
