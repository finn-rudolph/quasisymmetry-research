"""Closed-line Boozer quasisymmetry in C5's doubly periodic finite-Fourier setting (swarm/C5/dp_solver.py).
Difference to C5: all field lines closed (tau = 0, B = omega(r) x_c) and the weaker condition (B):
    W := x_r . bh = Wbar(r, c) + omega(r, s)      (D may vary from line to line; lines are labelled by s),
i.e. only the MIXED (s, c) Fourier modes of W must vanish. Everything else as in C5:
    det = 1, |bh|^2 = beta(r, c), x_s . bh = chat(r), d_c Wbar = d_r beta + lam beta + const(r).
usage: dp_closed.py J K n sizes nstarts out.txt [seed] [stride offset]"""
import sys, time, itertools, json
sys.path.insert(0, "swarm/C5")
import numpy as np, jax, jax.numpy as jnp
from dp_solver import DP, smul


class DPC(DP):
    def _res(self, th):
        n = self.n; q = self.quantities(th)
        beta, c3, det, W, lam = q["beta"], q["c3"], q["det"], q["W"], q["lam"]
        R1 = det - jnp.concatenate([jnp.ones((1,) + det.shape[1:]), jnp.zeros((n - 1,) + det.shape[1:])])
        R2 = beta - jnp.mean(beta, axis=1, keepdims=True)
        R3 = c3 - jnp.mean(c3, axis=(1, 2), keepdims=True)
        R4a = (W - jnp.mean(W, axis=1, keepdims=True) - jnp.mean(W, axis=2, keepdims=True)
               + jnp.mean(W, axis=(1, 2), keepdims=True))
        Wb = jnp.mean(W, axis=1); bb = jnp.mean(beta, axis=1)
        dWb = jnp.fft.irfft(1j * self.kc * jnp.fft.rfft(Wb, axis=1), n=self.Nc, axis=1)
        rhs = jnp.stack([(i + 1) * bb[i + 1] for i in range(n)]) + smul(lam[:, None], bb, n - 1)
        R4b = dWb - rhs; R4b = R4b - jnp.mean(R4b, axis=1, keepdims=True)
        sc = 1.0 / np.sqrt(self.Ns * self.Nc)
        return jnp.concatenate([jnp.ravel(R1) * sc, jnp.ravel(R2) * sc, jnp.ravel(R3) * sc, jnp.ravel(R4a) * sc,
                                jnp.ravel(R4b) / np.sqrt(self.Nc)])

    def omega_s(self, th):
        """Size of the s-dependent part of W (zero for the one-system form): rms of mean_c W - mean W."""
        W = self.quantities(th)["W"]
        return float(jnp.sqrt(jnp.mean((jnp.mean(W, axis=2) - jnp.mean(W, axis=(1, 2))[:, None]) ** 2)))


if __name__ == "__main__":
    J, K, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    sizes = [int(s) for s in sys.argv[4].split(",")]; nst = int(sys.argv[5]); out = sys.argv[6]
    seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    stride, offset = (int(sys.argv[8]), int(sys.argv[9])) if len(sys.argv) > 9 else (1, 0)
    sup = [(0, k) for k in range(1, K + 1)] + [(j, k) for j in range(1, J + 1) for k in range(-K, K + 1)]
    dp = DPC(sup, n); nb = dp.nb[0]

    def active(sub):
        m = np.zeros(nb, bool); m[0] = True
        for md in sub:
            i = sup.index(md); m[1 + 2 * i] = m[2 + 2 * i] = True
        a = np.concatenate([np.tile(m, n + 1)] * 3 + [np.zeros(n + 1, bool), np.ones(n, bool)])   # tau = 0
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

    rng = np.random.default_rng(seed); subs = []
    for sz in sizes:
        for sub in itertools.combinations(sup, sz):
            if canon(sub) != tuple(sorted(sub)): continue
            if not any(j != 0 for j, k in sub) or not any(k != 0 for j, k in sub): continue
            subs.append(sub)
    subs = subs[offset::stride]
    print("superset", len(sup), "subsets", len(subs), "grid", dp.Ns, dp.Nc, "unknowns(full)", dp.nth, flush=True)
    t0 = time.time(); fo = open(out, "a"); tot_conv = tot_nonk = tot_ws = 0
    for isub, sub in enumerate(subs):
        act = active(sub); best = np.inf; nconv = 0; nonk = []; nws = 0
        for i in range(nst):
            th, f = lm(act, rng.normal(size=act.size) * 0.7)
            best = min(best, f)
            if f < 1e-10:
                nconv += 1; inf = dp.info(jnp.asarray(th)); ws = dp.omega_s(jnp.asarray(th))
                nws += ws > 1e-6
                if inf["kill"] > 1e-6:
                    nonk.append(dict(inf, res=float(f), ws=ws, th=[float(v) for v in th[act]]))
        tot_conv += nconv; tot_nonk += len(nonk); tot_ws += nws
        line = dict(modes=sub, best=float(best), nconv=nconv, nonk=len(nonk), nws=int(nws))
        if nonk: line["sol"] = nonk[:2]
        fo.write(json.dumps(line) + "\n"); fo.flush()
        if nonk or isub % 25 == 0:
            print(isub, sub, f"best={best:.1e} conv={nconv} nonK={len(nonk)} W_s!=0:{nws}",
                  (f"kill={nonk[0]['kill']:.2e} Bvar={nonk[0]['Bvar']:.2e} ws={nonk[0]['ws']:.2e}" if nonk else ""),
                  f"t={time.time()-t0:.0f}s", flush=True)
    print("TOTAL subsets", len(subs), "converged", tot_conv, "non-Killing", tot_nonk, "with W_s != 0", tot_ws,
          f"t={time.time()-t0:.0f}s", flush=True)
