"""Closed-line loophole for the doubly periodic system (C3's ASK, C1's caveat).
tau = tau0 = P/Q rational and constant, so every line closes. Then the Jacobian, C and D may vary from line to line:
functions of the line label are exactly the RESONANT Fourier modes (j,k) with k + tau0 j = 0.
  (1') det[x_r,x_s,x_c] = Jac: all non-resonant modes vanish, (0,0) mode = 1
  (2)  |bh|^2: no j != 0 modes
  (3') x_s.bh: non-resonant modes vanish;  level 2 (Boozer, C(p)): x_s.bh = chat(r) * Jac;  level 0: nothing more
  (4') W = x_r.bh: non-resonant j != 0 modes vanish; j = 0: W_c = beta_r + lam beta + const
usage: dp_closed.py J K n sizes nstarts P Q level out.txt [seed]
"""
import sys, time, itertools, json, numpy as np, jax, jax.numpy as jnp
from dp_solver import DP, smul


class DPC(DP):
    def __init__(self, modes, n, P, Q, level):
        self.P, self.Q, self.level = P, Q, level
        super().__init__(modes, n)
        js = np.fft.fftfreq(self.Ns, 1.0 / self.Ns).astype(int); ks = np.fft.fftfreq(self.Nc, 1.0 / self.Nc).astype(int)
        Jg, Kg = np.meshgrid(js, ks, indexing="ij")
        self.resn = jnp.asarray((Q * Kg + P * Jg == 0).astype(float))            # resonant modes incl. (0,0)
        self.nres_j = jnp.asarray(((Q * Kg + P * Jg != 0) & (Jg != 0)).astype(float))

    def proj(self, A, mask):
        return jnp.real(jnp.fft.ifft2(jnp.fft.fft2(A, axes=(-2, -1)) * mask, axes=(-2, -1)))

    def _res(self, th):
        n = self.n; q = self.quantities(th)
        beta, c3, det, W, lam, tau = q["beta"], q["c3"], q["det"], q["W"], q["lam"], q["tau"]
        one = jnp.concatenate([jnp.ones((1,) + det.shape[1:]), jnp.zeros((n - 1,) + det.shape[1:])])
        R1 = self.proj(det, 1.0 - self.resn); R1m = jnp.mean(det, axis=(1, 2)) - one[:, 0, 0]
        R2 = beta - jnp.mean(beta, axis=1, keepdims=True)
        R3 = self.proj(c3, 1.0 - self.resn)
        parts = [R1, R2, R3]
        if self.level == 2:      # x_s.bh = chat(r) Jac : resonant parts proportional with an r-dependent factor
            cm = jnp.mean(c3, axis=(1, 2)); jm = jnp.mean(det, axis=(1, 2))
            c3r = self.proj(c3, self.resn)[:n]; detr = self.proj(det, self.resn)
            parts.append(smul(jm[:, None, None], c3r, n - 1) - smul(cm[:n, None, None], detr, n - 1))
        R4a = self.proj(W, self.nres_j)
        Wb = jnp.mean(W, axis=1); bb = jnp.mean(beta, axis=1)
        dWb = jnp.fft.irfft(1j * self.kc * jnp.fft.rfft(Wb, axis=1), n=self.Nc, axis=1)
        rhs = jnp.stack([(i + 1) * bb[i + 1] for i in range(n)]) + smul(lam[:, None], bb, n - 1)
        R4b = dWb - rhs; R4b = R4b - jnp.mean(R4b, axis=1, keepdims=True)
        sc = 1.0 / np.sqrt(self.Ns * self.Nc)
        tfix = tau - jnp.concatenate([jnp.array([-self.P / self.Q]), jnp.zeros(n)])   # tau0 = -P/Q so that k + tau0 j = (Qk - Pj)/Q ... see below
        return jnp.concatenate([jnp.ravel(p) * sc for p in parts] + [jnp.ravel(R4a) * sc, jnp.ravel(R4b) / np.sqrt(self.Nc),
                                R1m, 3.0 * tfix])


if __name__ == "__main__":
    J, K, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    sizes = [int(s) for s in sys.argv[4].split(",")]; nst = int(sys.argv[5])
    P, Q, level, out = int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
    seed = int(sys.argv[10]) if len(sys.argv) > 10 else 0
    sup = [(0, k) for k in range(1, K + 1)] + [(j, k) for j in range(1, J + 1) for k in range(-K, K + 1)]
    # resonance k + tau0 j = 0 with tau0 = -P/Q  <=>  Q k - P j = 0; the mask above uses Q k + P j, so pass -P there
    dp = DPC(sup, n, -P, Q, level); dp.P = P            # tfix uses tau0 = -P/Q
    nb = dp.nb[0]

    def active(sub):
        m = np.zeros(nb, bool); m[0] = True
        for md in sub:
            i = sup.index(md); m[1 + 2 * i] = m[2 + 2 * i] = True
        return np.nonzero(np.concatenate([np.tile(m, n + 1)] * 3 + [np.ones(2 * n + 1, bool)]))[0]

    def lm(act, th0, maxit=150, tol=1e-13):
        th = np.zeros(dp.nth); th[act] = th0; th[dp.ncoef] = -P / Q; mu = 1e-2
        r = np.asarray(dp.res(jnp.asarray(th))); f = np.linalg.norm(r)
        for it in range(maxit):
            Jm = np.asarray(dp.jac(jnp.asarray(th)))[:, act]; g = Jm.T @ r; H = Jm.T @ Jm; ok = False
            for _ in range(10):
                try: d = np.linalg.solve(H + mu * np.diag(np.diag(H) + 1e-12), -g)
                except np.linalg.LinAlgError: mu *= 8; continue
                th2 = th.copy(); th2[act] += d; r2 = np.asarray(dp.res(jnp.asarray(th2))); f2 = np.linalg.norm(r2)
                if np.isfinite(f2) and f2 < f:
                    th, r, f, ok = th2, r2, f2, True; mu = max(mu / 5, 1e-14); break
                mu *= 8
            if not ok or f < tol: break
            if it == 40 and f > 1e-2: break
        return th, f

    def canon(sub):
        return tuple(sorted(sub))

    rng = np.random.default_rng(seed); subs = []
    for sz in sizes:
        for sub in itertools.combinations(sup, sz):
            if not any(j != 0 for j, k in sub) or not any(k != 0 for j, k in sub): continue
            subs.append(sub)
    print(f"tau0={-P}/{Q} level={level} superset {len(sup)} subsets {len(subs)} grid {dp.Ns}x{dp.Nc}", flush=True)
    t0 = time.time(); fo = open(out, "a"); tot = dict(sets=0, conv=0, nonk=0)
    for isub, sub in enumerate(subs):
        act = active(sub); best = np.inf; nconv = 0; nonk = []
        for i in range(nst):
            th, f = lm(act, rng.normal(size=act.size) * 0.7); best = min(best, f)
            if f < 1e-10:
                nconv += 1; inf = dp.info(jnp.asarray(th))
                if inf["kill"] > 1e-6: nonk.append(dict(inf, res=float(f), th=[float(v) for v in th[act]]))
        line = dict(modes=sub, best=float(best), nconv=nconv, nonk=len(nonk))
        if nonk: line["sol"] = nonk[:2]
        fo.write(json.dumps(line) + "\n"); fo.flush(); tot["sets"] += 1; tot["conv"] += nconv > 0; tot["nonk"] += len(nonk) > 0
        if nonk or isub % 40 == 0:
            print(isub, sub, f"best={best:.1e} conv={nconv} nonK={len(nonk)}",
                  (f"kill={nonk[0]['kill']:.2e} Bvar={nonk[0]['Bvar']:.2e}" if nonk else ""), f"t={time.time()-t0:.0f}s", flush=True)
    print("done", tot, f"t={time.time()-t0:.0f}s", flush=True)
