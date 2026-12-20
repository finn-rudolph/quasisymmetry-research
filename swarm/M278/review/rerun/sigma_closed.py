"""M278. A closed axis on Sigma (quadratic-first transport WITH shear, literal P5 rows), numerical.

Unknowns (A, v); y = W^2 from F_q = 0 (sheet +). Equations: z = 0 (the two extremal principal-normal lines meet)
and angle between them = TARGET*pi. Newton with finite differences, RK4 frames. Then the full closed curve
(m periods), closure defect, frame return, and the minimal distance between non-neighbouring points (embeddedness).
usage: sigma_closed.py A0 v0 TARGET_NUM TARGET_DEN
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun")
import numpy as np
from closure_scan import frames

A0, v0, pnum, pden = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
SHEET = +1 if len(sys.argv) < 6 else int(sys.argv[5])
target = pnum/pden


def ycoef(A, v):
    c2 = (A*A - 1)*4*v*v*(3*A*v*v + A - 2*v)
    c1 = (A*A - 1)*2*(4*v*v - 1)
    c0 = -3*A + 8*v
    return c2, c1, c0


def yroot(A, v):
    c2, c1, c0 = ycoef(A, v)
    return (-c1 + SHEET*np.sqrt(c1*c1 - 4*c2*c0))/(2*c2)


def resid(X, steps=20000):
    A, v = X
    W = np.sqrt(yroot(A, v))
    z, cs, nY = frames(A, v, W, steps)
    return np.array([z[0], np.arccos(np.clip(cs[0], -1, 1))/np.pi - target])


X = np.array([A0, v0])
for it in range(30):
    r = resid(X)
    J = np.empty((2, 2))
    for j in range(2):
        e = np.zeros(2); e[j] = 1e-6
        J[:, j] = (resid(X + e) - resid(X - e))/2e-6
    dX = np.linalg.solve(J, r)
    X = X - dX
    print(f"   Newton {it}: A={X[0]:.14f} v={X[1]:.14f} |r|={np.linalg.norm(r):.3e}", flush=True)
    if np.linalg.norm(dX) < 1e-13: break
A, v = X
y = yroot(A, v); W = np.sqrt(y)
r = resid(X, steps=80000)
print(f"solution: A={A:.15f} v={v:.15f} W={W:.15f}  (z, angle/pi - target) = ({r[0]:.2e}, {r[1]:.2e}) at 80000 steps")
# j2, V, pp on Sigma (formulas of sigma_scan.txt)
num = (72*A**5*W**6*v**6 - 72*A**4*W**6*v**5 + 36*A**4*W**4*v**4 + 48*A**4*W**4*v**2 - 144*A**3*W**6*v**6 - 70*A**3*W**2*v**2
       - 24*A**3*W**2 + 144*A**2*W**6*v**5 - 60*A**2*W**4*v**4 - 6*A**2*W**4*v**2 + 144*A**2*W**2*v**3 + 114*A**2*W**2*v + 17*A**2
       + 72*A*W**6*v**6 - 72*A*W**4*v**3 + 10*A*W**2*v**2 - 21*A*W**2 - 56*A*v - 72*W**6*v**5 + 72*W**4*v**4 - 18*W**4*v**2 - 72*W**2*v**3)
j2 = -W*num/(48*A**2*(3*A*W**2*v**2 - 1))
V = W*(1 - 2*A*W*W*v*v)/4 - j2
pp = W**2*(2*A**2*W**2*v**2 - A - 2*W**2*v**2 + 4*v)/2
print(f"j2={j2:.12f}  pair V={V:.12f}  p_psi(0)=pp={pp:.12f}  n=W={W:.12f}  I2=W v={W*v:.12f}")
# full closed curve: m intrinsic periods, t = W s in [0, m pi]
m = pden
a, b = np.sqrt((A + 1)/2), np.sqrt((A - 1)/2)
c, d = (a + b)/W, (a - b)/W
per = 20000
h = np.pi/per
F = np.eye(4, 3)
def rhs(t, F):
    T, U, Vv, Y = F
    return np.array([c*np.cos(t)*U - d*np.sin(t)*Vv, -c*np.cos(t)*T + v*Vv, d*np.sin(t)*T - v*U, T])
pos = [F[3].copy()]
t = 0.0
for i in range(m*per):
    k1 = rhs(t, F); k2 = rhs(t + h/2, F + h/2*k1); k3 = rhs(t + h/2, F + h/2*k2); k4 = rhs(t + h, F + h*k3)
    F = F + h/6*(k1 + 2*k2 + 2*k3 + k4); t += h
    if (i + 1) % 20 == 0: pos.append(F[3].copy())
pos = np.array(pos)/W          # positions in the normalized length unit (s = t/W)
L = m*np.pi/W
print(f"closure after m={m} periods: |gamma(L)-gamma(0)| = {np.linalg.norm(pos[-1]-pos[0]):.3e}, frame defect = {np.linalg.norm(F[:3]-np.eye(3)):.3e}, length L = {L:.9f}")
print(f"w_0 = n L/(2 pi) = {W*L/(2*np.pi):.6f}; curvature range k in [{np.sqrt(A-np.sqrt(A*A-1)):.5f}, {np.sqrt(A+np.sqrt(A*A-1)):.5f}]")
# embeddedness: minimal distance between points at arclength separation > L/40 (cyclic)
P = pos[:-1]; npt = len(P)
ds = L/npt
sep = int(npt/40)
dmin = np.inf; arg = None
for i in range(0, npt, 4):
    dd = np.linalg.norm(P - P[i], axis=1)
    idx = np.arange(npt)
    cyc = np.minimum((idx - i) % npt, (i - idx) % npt)
    dd[cyc < sep] = np.inf
    j = int(np.argmin(dd))
    if dd[j] < dmin: dmin, arg = dd[j], (i, j)
print(f"min distance between points with arclength separation > L/40 = {L/40:.4f}: {dmin:.6f}  (at s = {arg[0]*ds:.4f}, {arg[1]*ds:.4f}); min radius of curvature {1/np.sqrt(A+np.sqrt(A*A-1)):.5f}")
print(f"diameter of the curve: {max(np.linalg.norm(P - P[i], axis=1).max() for i in range(0, npt, 50)):.5f}")
json.dump(dict(A=A, v=v, W=W, j2=j2, V=V, pp=pp, m=m, target=[pnum, pden], closure_defect=float(np.linalg.norm(pos[-1]-pos[0])),
               min_distance=float(dmin), length=float(L)), open(f"swarm/M278/review/rerun/sigma_closed_{pnum}_{pden}.json", "w"), indent=1)
np.savetxt(f"swarm/M278/review/rerun/sigma_closed_{pnum}_{pden}_curve.txt", pos[::25], fmt="%.9f")
