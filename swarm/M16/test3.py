"""test the predictor-corrector tracker on a saved stage-(L-1) solution: track to stage L.
usage: test3.py file_L{L-1}.npy L"""
import sys, time
import numpy as np
from vj import Stage
from cont import embed, fill_top, track, newton, analyse, balance, cosines, strain_norms
f, L = sys.argv[1], int(sys.argv[2])
So, Sn = Stage(L - 1), Stage(L)
X = np.load(f)
t0 = time.time()
Xn = fill_top(Sn, embed(So, X, Sn))
Xn, ok, t, ns = track(Sn, Xn, verbose=True)
Xn, ok2, hist = newton(Sn, Xn, maxit=12)
print(f"track ok={ok} t={t:.4f} steps {ns}; polish |F| {hist[-1]:.2e} [{time.time() - t0:.0f}s]")
if ok and ok2:
    Xn = balance(Sn, Xn)
    a = analyse(Sn, Xn); c = cosines(Sn, Xn); sn = strain_norms(Sn, Xn)
    print(f"dimT {a['dimT']} gap {a['gap'][0]:.1e}|{a['gap'][1]:.1e} proj {a['proj']} cos/sin {np.round(c, 3)} "
          f"strain/deg0 {[f'{v / sn[0]:.1e}' for v in sn]}")
    np.save(f.replace(f"_L{L - 1}.npy", f"_tr_L{L}.npy"), Xn)
