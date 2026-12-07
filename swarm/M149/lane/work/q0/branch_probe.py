"""probe: the seven conditions G of work/lincont.py at chart helices with small q next to helix K of Prop. 9"""
import sys; sys.path.insert(0, 'work')
from fractions import Fraction
import numpy as np, linper as LP, lincont as LC
np.set_printoptions(linewidth=220, precision=5, suppress=True)
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
pts = [v for v in ({n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)} for r in sols) if v["mu"] > 0 and v["N"] > 0]
K = int(sys.argv[1]); v = pts[K - 1]; nu = v["N"] ** 0.5
for q in (0.02, 0.005, 0.00125, 0.02j, 0.005j, 0.00125j, 0.005 + 0.005j):
    T = LC.Tracker(7); T.ref_lam = 1j * nu
    z = np.array([v["mu"], complex(q).real, complex(q).imag, v["omF"], 0.0, 0.0, v["lGG"]])
    g = T.G(z); rk, hF, lam, n5 = T.last
    x, tau, ev, lam, vv = T.state(z)
    r5, rk, c5, nb, cons = LP.level5(x, vv)
    print(f"q={q}: lambda={lam:.5f} hF={hF:.5f} G={g}\n      c5(hFFFF, mFFF, mFFG, mFGG, mGGG)={c5.real}  (Prop. 9: mFGG={v['mFGG']:.4f})\n      eig={np.sort_complex(ev)}", flush=True)
