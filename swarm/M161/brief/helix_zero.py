"""M161 brief writer: try to solve beta = 0 on the family of degenerate level-4 helices (4 real equations
Re lambda = 0, dR_0 . V = 0 (2), beta/scale = 0 in the 7 helix parameters), by damped min-norm Newton from points
of random walks on the family (helix_walk.py).  Floating point, exploration.
Usage: swarm/sw run M161 swarm/M161/brief/helix_zero.py SEED NWALKS NSTEPS STEP
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import helix_beta as HB
import helix_walk as W


def damped_newton(p, mode, tol=1e-12, it=60):
    p = p.copy()
    r = W.rvec(p, mode); nr = np.linalg.norm(r)
    for _ in range(it):
        if np.abs(r).max() < tol:
            return p, True
        J = W.jac(p, mode, r)
        step = -np.linalg.pinv(J) @ r
        lam = 1.0
        while lam > 1e-3:
            q = p + lam * step
            rq = W.rvec(q, mode)
            if np.linalg.norm(rq) < nr:
                break
            lam /= 2
        else:
            return p, False
        p, r, nr = q, rq, np.linalg.norm(rq)
    return p, np.abs(r).max() < tol


def main():
    seed, nw, ns, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    for w in range(nw):
        p, ok = W.newton(W.STARTS[w % 2], "degen")
        for st in range(ns):
            Tg = W.tangent(p)
            d = Tg @ rng.normal(size=4); d /= np.linalg.norm(d)
            q, okq = W.newton(p + h * d, "degen")
            if okq:
                p = q
        r = HB.analyse(p, need_beta=True)
        print(f"walk {w}: end point beta/scale={r['beta'] / r['scale']:+.4f} hF={r['consts']['hF'].real:+.4f} [{time.time() - t0:.0f}s]", flush=True)
        z, okz = damped_newton(p, "beta")
        rz = HB.analyse(z, need_beta=True)
        if rz is None:
            print("   Newton left the family"); continue
        good = okz and rz["minev"] > 1e-3 and z[0] > 0
        HB.report(f"walk {w}: beta = 0 {'SOLVED' if good else 'not solved'}; distance {np.linalg.norm(z - p):.3f}", z, rz)
    print(f"[done in {time.time() - t0:.0f}s]")


if __name__ == "__main__":
    main()
