"""Fast numeric probing using exact D^k R0 polynomials (python-flint) evaluated with numpy."""
from fl import *
import numpy as np, sys, time

class NumPoly:
    def __init__(self, x, nvar=7):
        num, sh = x
        self.E = np.array(num.monoms(), dtype=float)[:, :nvar]
        self.E[:, 0] -= sh[0]; self.E[:, 1] -= sh[1]; self.E[:, 2] -= sh[2]
        self.c = np.array([float(q) for q in num.coeffs()])
    def val_grad(self, P):
        lp = np.log(P.astype(complex))
        mon = self.c * np.exp(self.E @ lp)
        val = mon.sum()
        grad = (mon[:, None] * self.E).sum(axis=0) / P
        scale = np.abs(mon).sum()
        return val, grad, scale

def system(polys):
    def F(P):
        vals, grads = [], []
        for p in polys:
            v, g, s = p.val_grad(P)
            vals.append(v / s); grads.append(g / s)
        return np.array(vals), np.array(grads)
    return F

def newton(F, P, iters=200, tol=1e-11):
    f0, J = F(P)
    nrm = np.linalg.norm(f0)
    for it in range(iters):
        if nrm < tol: return P, True, it
        step = np.linalg.lstsq(J, -f0, rcond=1e-12)[0]
        lam = 1.0
        while lam > 1e-6:
            Pn = P + lam * step
            fn, Jn = F(Pn)
            if np.all(np.isfinite(fn)) and np.linalg.norm(fn) < nrm * (1 - 0.25 * lam):
                break
            lam /= 2
        else:
            return P, False, it
        P, f0, J, nrm = Pn, fn, Jn, np.linalg.norm(fn)
    return P, nrm < 1e-8, iters

if __name__ == "__main__":
    seed = int(sys.argv[1]); m = int(sys.argv[2]); mmax = int(sys.argv[3]); ntr = int(sys.argv[4])
    c = random_consts(seed)
    S = Sys(c)
    x = S.rows["R0_Xi"]; polys = []
    t0 = time.time()
    for k in range(1, mmax + 1):
        x = S.D(x); polys.append(NumPoly(x))
    fld = [NumPoly(S.field[v]) for v in CHART]
    print("built D^k R0 up to", mmax, "terms", [len(p.c) for p in polys], "time %.1f" % (time.time() - t0))
    F = system(polys[:m]); Fall = system(polys)
    rng = np.random.default_rng(seed + 7)
    nconv = 0
    for trial in range(ntr):
        P0 = rng.normal(size=7) + 1j * rng.normal(size=7)
        P, ok, it = newton(F, P0)
        if not ok: continue
        nconv += 1
        fa, Ja = Fall(P)
        sv = np.linalg.svd(Ja[:m], compute_uv=False)
        Dn = np.linalg.norm([p.val_grad(P)[0] for p in fld])
        print("trial %d it %d |D|=%.2e resid(all)=%s sv(min3)=%s" % (trial, it, Dn, " ".join("%.1e" % abs(z) for z in fa[m:]), " ".join("%.1e" % z for z in sv[-3:])))
    print("converged", nconv, "of", ntr)
