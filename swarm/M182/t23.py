"""T2 (selection at matched budget) and T3 (one constrained step at matched budget), PROTOCOL.md section 5.

Perturbation model (labelled: new perturbations of fresh public families, not equilibrium-consistent):
off-line wave (m,n) multiplied by (1 + x_mn) at every radius.
Usage: t23.py t2|t3 OUT.json CONFIG [grid] [pools]
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data  # noqa: E402
import direct  # noqa: E402
import metrics  # noqa: E402

ORDER = ["NCSX", "LSP53", "QAasym", "HSX", "QHb5", "LS54"]   # PROTOCOL.md table order (seed index)


class Config:
    def __init__(self, name):
        self.name = name
        self.ci = ORDER.index(name)
        st = data.surfaces(name, data.S_T)
        sh = data.surfaces(name, data.S_H)
        self.train = st
        self.held = [r for r in sh if all(abs(r["s"] - q["s"]) > 1e-9 for q in st)]
        self.keys = [(int(m), int(n)) for m, n, c, s in st[0]["rows"]]
        for r in st + sh:
            assert [(int(m), int(n)) for m, n, c, s in r["rows"]] == self.keys
        N = st[0]["N"]
        self.N, self.nfp = N, st[0]["nfp"]
        self.off = np.array([m * N - n != 0 for m, n in self.keys])
        # budget weights d_mn = sum_T 0.5 (C^2+S^2)/B00^2
        self.d = np.zeros(len(self.keys))
        for r in st:
            R = np.asarray(r["rows"])
            self.d += 0.5 * (R[:, 2] ** 2 + R[:, 3] ** 2) / R[0, 2] ** 2 * self.off
        assert self.keys[0] == (0, 0)
        self.boff2 = float(self.d.sum())
        self.scores = [metrics.Score(r["rows"], r["iota"], r["N"]) for r in st]
        self.applicable = all(s.ok for s in self.scores)

    def budget(self, x):
        return float(np.sqrt(np.sum(self.d * x ** 2) / self.boff2))

    def metrics_T(self, x):
        R2, Q2, E2, guards = [], [], [], []
        for r, sc in zip(self.train, self.scores):
            v, g = sc.value(x)
            R2.append(v)
            guards.append(g)
            q = metrics.qs_norms(r["rows"], r["N"], r["nfp"], x=x)
            Q2.append(q["Q1"] ** 2)
            E2.append(q["E"] ** 2)
        return dict(R=float(np.sqrt(np.mean(R2))), Q1=float(np.sqrt(np.mean(Q2))), E=float(np.sqrt(np.mean(E2))),
                    guards=guards)

    def evaluate(self, x, grid="base"):
        """Direct D_b on S_T and held-out surfaces, three pieces."""
        res = []
        for role, surfs in (("T", self.train), ("H", self.held)):
            for r in surfs:
                rows = np.asarray(r["rows"], dtype=float).copy()
                rows[:, 2:] *= np.where(self.off, 1 + x, 1.0)[:, None]
                d = direct.direct(rows, r["iota"], r["N"], r["nfp"], grid=grid)
                res.append(dict(role=role, s=r["s"], pieces=[dict(D2=p["D2"], P=p["P"], nonsimple=p["nonsimple"],
                                                                     fft_rel=p["fft_rel"]) for p in d["pieces"]]))
        return res


def summarize(ev):
    """RMS of D_b over a role set, for design band, wide band and excluded pieces; None if any non-simple."""
    out = {}
    for role in ("T", "H"):
        items = [e for e in ev if e["role"] == role]
        if not items:
            continue
        for lab, idx in (("design", [1]), ("wide", [0, 1, 2]), ("excl", [0, 2])):
            ns = sum(e["pieces"][i]["nonsimple"] for e in items for i in idx)
            val = np.sqrt(np.mean([sum(e["pieces"][i]["D2"] for i in idx) for e in items]))
            out[f"{role}_{lab}"] = None if ns else float(val)
            out[f"{role}_{lab}_ns"] = int(ns)
    return out


def t2(cfg, out, grid="base", pools=4, K=12, rho=0.5):
    res = json.loads(out.read_text()) if out.exists() else dict(config=cfg.name, pools=[])
    have = {p["pool"] for p in res["pools"]}
    for pool in range(pools):
        if pool in have:
            continue
        rng = np.random.default_rng(182000 + 10 * cfg.ci + pool)
        cands = []
        for c in range(K):
            x = rng.standard_normal(len(cfg.keys)) * cfg.off
            x *= rho / cfg.budget(x)
            tic = time.time()
            m = cfg.metrics_T(x)
            t_metric = time.time() - tic
            ev = cfg.evaluate(x, grid)
            cands.append(dict(c=c, budget=cfg.budget(x), metrics=m, direct=summarize(ev), raw=ev,
                              t_metric=t_metric, t_direct=time.time() - tic - t_metric))
            print(cfg.name, "pool", pool, "cand", c, json.dumps(cands[-1]["direct"]), json.dumps(m), flush=True)
        res["pools"].append(dict(pool=pool, seed=182000 + 10 * cfg.ci + pool, rho=rho, grid=grid, cands=cands))
        out.write_text(json.dumps(res, indent=1))
    return res


def tr_solve(a, A, Bm, delta):
    """min |a + A y|^2 s.t. y^T Bm y <= delta^2 (exact, via Cholesky and eigen-decomposition)."""
    L = np.linalg.cholesky(Bm)
    At = np.linalg.solve(L, A.T).T          # A L^{-T}
    H = At.T @ At
    g = At.T @ a
    lam, Q = np.linalg.eigh(H)
    gq = Q.T @ g
    def z_of(mu):
        return -Q @ (gq / (lam + mu))
    if lam.min() > 1e-14 * lam.max():
        z = z_of(0.0)
        if np.linalg.norm(z) <= delta:
            return np.linalg.solve(L.T, z), 0.0
    f = lambda mu: np.linalg.norm(z_of(mu)) - delta
    lo = max(0.0, -lam.min()) + 1e-300
    hi = lo + 1.0
    while f(hi) > 0:
        hi *= 10
    mu = brentq(f, lo if f(lo) > 0 else lo, hi, xtol=1e-14 * hi, rtol=1e-14)
    z = z_of(mu)
    return np.linalg.solve(L.T, z), mu


def t3(cfg, out, grid="base", dim=24, rhos=(0.25, 0.5)):
    rng = np.random.default_rng(183000 + cfg.ci)
    V = rng.standard_normal((len(cfg.keys), dim)) * cfg.off[:, None]
    Bm = V.T @ (cfg.d[:, None] * V) / cfg.boff2
    nT = len(cfg.train)
    # least-squares forms on S_T (each surface weight 1/nT)
    # Q1: residual sqrt(d)(1 + V y)
    sq = np.sqrt(cfg.d / nT)
    lsq = {"Q1": (sq * cfg.off, sq[:, None] * V)}
    # score: a_s + M_s V y
    aR, AR = [], []
    for sc in cfg.scores:
        a, M = sc.quad()
        aR.append(a / np.sqrt(nT))
        AR.append(M @ V / np.sqrt(nT))
    lsq["R"] = (np.concatenate(aR), np.vstack(AR))
    # E with denominators frozen at the base field: residual sqrt(wgt) (Kb0 + sum y_i Kb_i)
    aE, AE = [], []
    for r in cfg.train:
        R = np.asarray(r["rows"], dtype=float)
        m, n, C, S = R.T
        b00 = C[0]
        k = m * cfg.N - n
        mmax, nmax = int(m.max()), int(np.abs(n).max()) // cfg.nfp
        nth, nph = max(64, 4 * mmax + 8), max(64, 4 * nmax + 8)
        th = 2 * np.pi * np.arange(nth) / nth
        ph = 2 * np.pi * np.arange(nph) / (nph * cfg.nfp)
        mu, mi = np.unique(m.astype(int), return_inverse=True)
        nu, ni = np.unique(n.astype(int), return_inverse=True)
        Lm = np.exp(1j * np.outer(th, mu))
        Rn = np.exp(-1j * np.outer(nu, ph))
        def grid_of(amp):
            M_ = np.zeros((len(mu), len(nu)), complex)
            np.add.at(M_, (mi, ni), amp)
            return (Lm @ M_ @ Rn).real.ravel()
        A0 = (C - 1j * S) / b00
        b = grid_of(A0)
        wgt = b ** -4 / (b.size * np.mean(b ** -2))
        sw = np.sqrt(wgt / nT)
        aE.append(sw * grid_of(1j * k * A0))
        AE.append(np.stack([sw * grid_of(1j * k * A0 * V[:, i]) for i in range(dim)], axis=1))
    lsq["E"] = (np.concatenate(aE), np.vstack(AE))
    R0 = np.linalg.norm(lsq["R"][0])
    E0 = np.linalg.norm(lsq["E"][0])
    lsq["joint"] = (np.concatenate([lsq["R"][0] / R0, lsq["E"][0] / E0]), np.vstack([lsq["R"][1] / R0, lsq["E"][1] / E0]))
    res = dict(config=cfg.name, seed=183000 + cfg.ci, dim=dim, grid=grid, start=None, steps=[])
    base_ev = cfg.evaluate(np.zeros(len(cfg.keys)), grid)
    res["start"] = dict(direct=summarize(base_ev), metrics=cfg.metrics_T(np.zeros(len(cfg.keys))), raw=base_ev)
    print(cfg.name, "start", json.dumps(res["start"]["direct"]), flush=True)
    for rho in rhos:
        for obj in ("Q1", "E", "R", "joint"):
            a, A = lsq[obj]
            y, mu = tr_solve(a, A, Bm, rho)
            x = V @ y
            pred = float(np.linalg.norm(a + A @ y) / np.linalg.norm(a))
            ev = cfg.evaluate(x, grid)
            step = dict(rho=rho, objective=obj, budget=cfg.budget(x), mu=mu, predicted_ratio=pred,
                        metrics=cfg.metrics_T(x), direct=summarize(ev), raw=ev, y=y.tolist())
            res["steps"].append(step)
            print(cfg.name, rho, obj, f"budget={step['budget']:.4f} pred={pred:.4f}", json.dumps(step["direct"]),
                  json.dumps(step["metrics"]), flush=True)
            out.write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    task, outname, name = sys.argv[1:4]
    grid = sys.argv[4] if len(sys.argv) > 4 else "base"
    cfg = Config(name)
    print(name, "train s", [round(r["s"], 4) for r in cfg.train], "held s", [round(r["s"], 4) for r in cfg.held],
          "score applicable", cfg.applicable, [s.error for s in cfg.scores], flush=True)
    if not cfg.applicable:
        print("score inapplicable at a training surface: excluded (PROTOCOL section 0)")
        sys.exit(0)
    out = HERE / outname
    if task == "t2":
        pools = int(sys.argv[5]) if len(sys.argv) > 5 else 4
        t2(cfg, out, grid, pools=pools)
    else:
        t3(cfg, out, grid)
