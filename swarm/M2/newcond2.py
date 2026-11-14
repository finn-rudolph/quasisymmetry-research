"""At a solution of Z_N0: the stage-N1 conditions on the K0-jet, restricted to the tangent space of pi_K0(Z_N0)
(= T Z_K0 cut by the N0 conditions).  Prints dims, the singular values of the new conditions there and the size
of the new residual: if the new conditions outnumber dim T pi_K0(Z_N0) and have full rank there, the N1 solution set
near this point is empty unless the residual vanishes on a special locus.
Usage: newcond2.py file.npy N0 K0 N1 gauge [sfix] [free] [es=..]"""
import sys, numpy as np
from m2lib import make_chart, transfer, stage_conditions

f, N0, K0, N1, g = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
sfix, free = 'sfix' in sys.argv, 'free' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
z = np.load(f)
if 'startfixed' in sys.argv:      # start file in the fixed-slice layout
    z = transfer(make_chart(N0, gauge=g, free=False, sfix=sfix, es=es), z, So)
noid = "noid" in sys.argv
c0 = stage_conditions(So, z, K0, noid=noid)
S1 = make_chart(N1, gauge=g, free=free, sfix=sfix, es=es)
c1 = stage_conditions(S1, transfer(So, z, S1), K0, noid=noid)
T = c0['T']                                       # T Z_K0 (same low layout in both charts)
A0 = c0['Jr'] @ T
u, s, vt = np.linalg.svd(A0, full_matrices=True)
r0 = c0['genuine']
print(f"N0={N0}: |r_H|={c0['rH']:.1e}, genuine {r0}, sv of N0 conditions on T Z_K0 around the count: "
      + " ".join(f"{v:.1e}" for v in s[max(r0 - 2, 0):r0 + 2]), flush=True)
T0 = T @ vt[r0:].T                                # T pi_K0(Z_N0)
B = c1['Jr'] @ T0
ub, sb, vb = np.linalg.svd(B, full_matrices=False)
print(f"N1={N1}: genuine {c1['genuine']} (new {c1['genuine'] - r0}), dim T pi_K0(Z_N0) = {T0.shape[1]}, |r_H| = {c1['rH']:.2e}; "
      f"sv of the N1 conditions on T pi(Z_N0): " + " ".join(f"{v:.1e}" for v in sb[:T0.shape[1] + 2]), flush=True)
