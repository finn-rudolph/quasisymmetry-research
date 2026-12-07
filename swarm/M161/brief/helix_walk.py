"""M161 brief writer: random walks on the 4-parameter family of real level-4 helices with an unobservable centre
mode (Re lambda = 0, dR_0 . V = 0), starting from M149's two examples (result.md Sec. 4); beta along the walk
(helix_beta.py explains beta); at a sign change, solve beta = 0.  Floating point, exploration.
Usage: swarm/sw run M161 swarm/M161/brief/helix_walk.py SEED NWALKS NSTEPS STEP
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import helix_beta as HB

STARTS = [np.array([1.5868353489, -0.8875782731, -0.2651567685, 1.5190067575, -4.4023198076, -0.1546173502, -0.0691456699]),
          np.array([2.21239473, -0.11080135, 0.10754882, 0.58347135, 1.10861699, 0.50533175, 0.15990120])]


def rvec(p, mode):
    return HB.res(p, mode)


def jac(p, mode, r0, eps=1e-7):
    J = np.zeros((len(r0), 7))
    for k in range(7):
        q = p.copy(); q[k] += eps * max(1.0, abs(p[k]))
        J[:, k] = (rvec(q, mode) - r0) / (q[k] - p[k])
    return J


def newton(p, mode, tol=1e-12, it=20):
    p = p.copy()
    for _ in range(it):
        r = rvec(p, mode)
        if np.abs(r).max() < tol:
            return p, True
        if np.abs(r).max() > 1:
            return p, False
        J = jac(p, mode, r)
        p = p - np.linalg.pinv(J) @ r
    return p, np.abs(rvec(p, mode)).max() < tol


def tangent(p):
    r = rvec(p, "degen")
    J = jac(p, "degen", r)
    _, _, Vt = np.linalg.svd(J)
    return Vt[3:].T          # 7 x 4


def main():
    seed, nw, ns, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    zeros, data = [], []
    for w in range(nw):
        p, ok = newton(STARTS[w % 2], "degen")
        r = HB.analyse(p, need_beta=True)
        brel = r["beta"] / r["scale"]
        print(f"walk {w} start ({ok}): beta/scale={brel:+.4f} hF={r['consts']['hF'].real:+.4f} nu={r['lam'].imag:.4f}", flush=True)
        for st in range(ns):
            Tg = tangent(p)
            d = Tg @ rng.normal(size=4); d /= np.linalg.norm(d)
            q, okq = newton(p + h * d, "degen")
            if not okq:
                print(f"  step {st}: projection failed"); continue
            rq = HB.analyse(q, need_beta=True)
            if rq is None or rq["minev"] < 1e-3 or q[0] <= 0:
                print(f"  step {st}: degenerate J or t<=0"); continue
            bq = rq["beta"] / rq["scale"]
            hF = rq["consts"]["hF"].real
            ncen = int(np.sum(np.abs(rq["ev"].real) < 1e-6))
            mark = "  <-- SIGN CHANGE" if np.sign(bq) != np.sign(brel) else ""
            Lam = rq["g2"] / rq["beta"]
            data.append((hF, bq, Lam, q.copy()))
            print(f"  step {st}: beta/scale={bq:+.4f} beta={rq['beta']:+.3e} Lam={Lam:+.3e} hF={hF:+.4f} nu={rq['lam'].imag:.4f} "
                  f"ncentre={ncen} t={q[0]:.3f} |c|={abs(q[1] + 1j * q[2]):.3f}{mark} [{time.time() - t0:.0f}s]", flush=True)
            if mark:
                z, okz = newton(0.5 * (p + q), "beta", tol=1e-11, it=40)
                rz = HB.analyse(z, need_beta=True)
                good = okz and rz is not None and rz["minev"] > 1e-3 and z[0] > 0
                HB.report(f"beta = 0 {'SOLVED' if good else 'not solved'}", z, rz)
                if good:
                    zeros.append((z.copy(), rz["consts"]["hF"].real))
            p, brel = q, bq
    print("\n== zeros of beta found:")
    for x, hF in zeros:
        print(f"   hF={hF:+.6f} par={np.array2string(x, precision=12, separator=', ')}")
    hs = np.array([d[0] for d in data]); bs = np.array([d[1] for d in data])
    if len(bs):
        print(f"== {len(bs)} points; beta/scale in [{bs.min():+.4f}, {bs.max():+.4f}]; hF in [{hs.min():+.3f}, {hs.max():+.3f}]; "
              f"positive beta: {int((bs > 0).sum())}, negative: {int((bs < 0).sum())}")
    print(f"[done in {time.time() - t0:.0f}s]")


if __name__ == "__main__":
    main()
