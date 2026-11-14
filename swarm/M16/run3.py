"""R4: many seeds, stage L0 -> Lmax by homotopy (apolar-scaled Newton), compact log per stage:
rank / dimT / projections, non-degeneracy cosines, and the symmetry measure sig0 = |S_u(0)| / |grad u(0)|
(Killing u <=> S_u == 0) plus the first degree at which S_u is not negligible.
usage: run3.py seed0 nseeds L0 Lmax [rho] [tag]"""
import sys, time
import numpy as np
from vj import Stage
from cont import newton, embed, fill_top, homotopy, analyse, strain_norms, balance, cosines

s0, ns, L0, Lmax = (int(a) for a in sys.argv[1:5])
rho = float(sys.argv[5]) if len(sys.argv) > 5 else 0.7
tag = sys.argv[6] if len(sys.argv) > 6 else "c"
stages = {L: Stage(L) for L in range(L0, Lmax + 1)}


def symmeas(S, X):
    sn = strain_norms(S, X)
    gu = np.linalg.norm(X[S.collev == 2])
    rel = np.array(sn) / max(sn)
    return sn[0] / gu, int(np.argmax(rel > 1e-8))


for seed in range(s0, s0 + ns):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    S = stages[L0]
    X = rng.standard_normal(S.nunk) * rho ** (S.collev - 1.0)
    X, ok, hist = newton(S, X, maxit=40)
    if not ok:
        print(f"[{tag}{seed}] stage {L0} newton failed", flush=True); continue
    X = balance(S, X)
    line = []
    for L in range(L0 + 1, Lmax + 1):
        Sn = stages[L]
        Xn = fill_top(Sn, embed(S, X, Sn))
        Xn, ok, t = homotopy(Sn, Xn, h0=0.02, verbose=False)
        Xn, ok2, hist = newton(Sn, Xn, maxit=12)
        if not (ok and ok2):
            line.append(f"L{L}: FAIL t={t:.3f} |F|={hist[-1]:.1e}")
            np.save(f"swarm/M16/runs/{tag}{seed}_fail_L{L}.npy", Xn)
            break
        S, X = Sn, balance(Sn, Xn)
        a = analyse(S, X)
        c1, c2, c3 = cosines(S, X)
        sg, d1 = symmeas(S, X)
        line.append(f"L{L}: dimT {a['dimT']} gap {a['gap'][0]:.0e}|{a['gap'][1]:.0e} proj {a['proj'][2:-1]} "
                    f"cos {c1:+.2f} sin {c2:.2f} {c3:.2f} sig0 {sg:.1e} (S_u from deg {d1})")
        np.save(f"swarm/M16/runs/{tag}{seed}_L{L}.npy", X)
    print(f"[{tag}{seed}] {time.time() - t0:.0f}s\n   " + "\n   ".join(line), flush=True)
