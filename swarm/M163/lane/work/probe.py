"""Numerical probe: local dimension of Y_m = {D^k R0 = 0, k=1..m} (and variants) at random constants."""
from base import *
import numpy as np, sys, time

def make_residual(sysm, spec):
    """spec: list of (rowname, list of Taylor indices k). returns function P->vector"""
    names = [n for n, _ in spec]
    def F(P):
        rs = sysm.rows_series(P, names)
        return np.concatenate([[rs[n][k] for k in ks] for n, ks in spec])
    return F

def jac(F, P, h=1e-6):
    f0 = F(P)
    J = np.zeros((len(f0), len(P)), dtype=complex)
    for i in range(len(P)):
        dP = np.zeros(len(P), dtype=complex); dP[i] = h * max(1, abs(P[i]))
        J[:, i] = (F(P + dP) - F(P - dP)) / (2 * dP[i])
    return f0, J

def newton(F, P, iters=60, tol=1e-9, verbose=False):
    for it in range(iters):
        f0, J = jac(F, P)
        nrm = np.linalg.norm(f0)
        if verbose: print(it, nrm)
        if nrm < tol: return P, True
        step = np.linalg.lstsq(J, -f0, rcond=1e-10)[0]
        # damping
        lam = 1.0
        while lam > 1e-4:
            Pn = P + lam * step
            try:
                fn = F(Pn)
                if np.all(np.isfinite(fn)) and np.linalg.norm(fn) < nrm * (1 - 0.3 * lam):
                    break
            except Exception:
                pass
            lam /= 2
        P = P + lam * step
    f0 = F(P)
    return P, np.linalg.norm(f0) < 1e-6

def Dnorm(sysm, P):
    ser = sysm.traj(P, 2)
    return np.linalg.norm(ser[:, 1])

if __name__ == "__main__":
    seed = int(sys.argv[1]); m = int(sys.argv[2])
    c = random_consts(seed)
    sysm = System(c, N=m + 5)
    F = make_residual(sysm, [("R0_Xi", list(range(1, m + 1)))])
    rng = np.random.default_rng(seed + 100)
    for trial in range(int(sys.argv[3]) if len(sys.argv) > 3 else 6):
        P0 = rng.normal(size=7) + 1j * rng.normal(size=7)
        t0 = time.time()
        P, ok = newton(F, P0)
        if not ok:
            print("trial", trial, "no convergence"); continue
        f0, J = jac(F, P, 1e-7)
        sv = np.linalg.svd(J, compute_uv=False)
        print("trial", trial, "ok |D|=%.3g" % Dnorm(sysm, P), "sv:", " ".join("%.2e" % x for x in sv), "time %.1f" % (time.time() - t0))
        print("   P =", np.round(P, 4))
