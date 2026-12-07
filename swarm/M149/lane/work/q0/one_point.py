"""one point on the curve of failing helices through helix K of Prop. 9: q = i*QI (two continuation steps), full precision
    python3 work/q0/one_point.py K QI"""
import sys; sys.path.insert(0, 'work/q0')
from fractions import Fraction
import numpy as np, branch2 as B
from scipy.optimize import least_squares
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
pts = [v for v in ({n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)} for r in sols) if v["mu"] > 0 and v["N"] > 0]
K, QI = int(sys.argv[1]), float(sys.argv[2]); v = pts[K - 1]
p = np.array([v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"] ** 0.5]); sc = np.linalg.norm(B.Mmat(p, 0.0)[0], axis=1)
for qI in (QI / 2, QI):
    s = least_squares(B.resid, p, args=(qI, sc), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=80, x_scale='jac'); p = s.x
r, S, w, c, defect, base = B.kernel(p, QI, sc)
print(f"sigma = {S}  (sigma_min/sigma_max = {S[-1] / S[0]:.1e})")
print("args for verify_branch.py:", QI, *[f"{x:.13f}" for x in p])
