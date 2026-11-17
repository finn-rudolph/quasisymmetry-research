"""M37 a1: invariants of the second jet at an axis-type point on M36's real stage-9 samples.
Second jet (P, T, u11, u12, u21), kappa = 1, B0 = 1:  s1 = u11, s2 = (u12+u21)/2, tau = -u12.
  z   = (P + s1) + i (T - tau)            (conformal structure of the normal plane in the invariant chart (F, G))
  W0  = -4 (T - tau),   detQ = -(T - tau)(T + tau + 2 s2) - (P + s1)^2  = omega^2  (constant along an axis)
usage: a1_invariants.py samples.npz"""
import sys
import numpy as np
dat = np.load(sys.argv[1])
Q = dat['Q'].real
P, T, u11, u12, u21 = Q.T
s1 = u11; s2 = (u12 + u21) / 2; tau = -u12
x = P + s1; y = T - tau
detQ = -(T - tau) * (T + tau + 2 * s2) - (P + s1) ** 2
trQ = -2 * (tau + s2)
print('%d samples' % len(Q))
print('detQ: min %.4g max %.4g  #(>0) %d  #(<0) %d' % (detQ.min(), detQ.max(), (detQ > 0).sum(), (detQ < 0).sum()))
# dilation-invariant quantities (weights: second-jet numbers 1, detQ 2, W0 (kappa=1) 1)
inv = detQ / (x ** 2 + y ** 2)
print('detQ/|z|^2: min %.4g max %.4g' % (inv.min(), inv.max()))
print('S^2 = s1^2+s2^2: min %.3g max %.3g;  |P| min %.3g; |u11| min %.3g' % ((s1**2+s2**2).min(), (s1**2+s2**2).max(), np.abs(P).min(), np.abs(u11).min()))
for i in range(min(12, len(Q))):
    print('  P %+.4f T %+.4f u11 %+.4f u12 %+.4f u21 %+.4f | x %+.4f y %+.4f detQ %+.5f trQ %+.4f s1 %+.4f s2 %+.4f' % (P[i], T[i], u11[i], u12[i], u21[i], x[i], y[i], detQ[i], trQ[i], s1[i], s2[i]))
if 'SRC' in dat:
    src = dat['SRC']
    for s in np.unique(src):
        m = src == s
        print('start %d: %d pts, detQ in [%.4g, %.4g]' % (s, m.sum(), detQ[m].min(), detQ[m].max()))
