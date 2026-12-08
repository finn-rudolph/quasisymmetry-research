"""Local dimension probe with row-normalized Jacobians. Saves converged points."""
from probe2 import *
import pickle
if __name__ == "__main__":
    seed = int(sys.argv[1]); m = int(sys.argv[2]); mmax = int(sys.argv[3]); ntr = int(sys.argv[4])
    c = random_consts(seed)
    S = Sys(c)
    x = S.rows["R0_Xi"]; polys = []
    for k in range(1, mmax + 1):
        x = S.D(x); polys.append(NumPoly(x))
    fld = [NumPoly(S.field[v]) for v in CHART]
    F = system(polys[:m]); Fall = system(polys)
    rng = np.random.default_rng(seed + 7)
    pts = []
    for trial in range(ntr):
        P0 = rng.normal(size=7) + 1j * rng.normal(size=7)
        P, ok, it = newton(F, P0, tol=1e-13)
        if not ok: continue
        fa, Ja = Fall(P)
        # distance-to-zero-set estimate for each equation: |f| / (|grad| * |P|)
        gn = np.linalg.norm(Ja * P[None, :], axis=1)
        rel = np.abs(fa) / gn
        Jn = (Ja * P[None, :]) / gn[:, None]
        sv = np.linalg.svd(Jn[:m], compute_uv=False)
        svall = np.linalg.svd(Jn, compute_uv=False)
        Dv = np.array([p.val_grad(P)[0] for p in fld])
        print("trial %d it %d |D/P|=%.2e rel.resid: %s | sv(m): %s | sv(all): %s" % (trial, it, np.linalg.norm(Dv / P), " ".join("%.0e" % z for z in rel), " ".join("%.1e" % z for z in sv), " ".join("%.1e" % z for z in svall)))
        print("    P=", np.round(P, 3))
        pts.append(P)
    pickle.dump((c, pts), open("pts_%d_%d.pkl" % (seed, m), "wb"))
