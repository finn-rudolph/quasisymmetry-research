"""M37 a2: look at M36's samples: which are genuinely on Y' (W0 != 0, S != 0, not of symmetric type)?"""
import sys
import numpy as np
dat = np.load(sys.argv[1])
Q = dat['Q'].real; src = dat['SRC']
P, T, u11, u12, u21 = Q.T
s1 = u11; s2 = (u12 + u21) / 2; tau = -u12
x = P + s1; y = T - tau
detQ = -(T - tau) * (T + tau + 2 * s2) - (P + s1) ** 2
S2 = s1**2 + s2**2
good = (np.abs(y) > 1e-2) & (S2 > 1e-4) & (np.abs(P) + np.abs(u11) > 1e-2)
print('good (|y|>1e-2, S^2>1e-4, |P|+|u11|>1e-2): %d of %d' % (good.sum(), len(Q)))
print('  elliptic among good: %d, hyperbolic: %d' % ((detQ[good] > 0).sum(), (detQ[good] < 0).sum()))
for s in np.unique(src):
    m = src == s
    print('start %d: n=%d good=%d | y [%.3g, %.3g] | S2 [%.3g, %.3g] | detQ [%.3g, %.3g] | |P| min %.2g |u11| min %.2g' % (s, m.sum(), (good & m).sum(), y[m].min(), y[m].max(), S2[m].min(), S2[m].max(), detQ[m].min(), detQ[m].max(), np.abs(P[m]).min(), np.abs(u11[m]).min()))
print('elliptic good points:')
for i in np.nonzero(good & (detQ > 0))[0][:40]:
    print('  src %d  P %+.4f T %+.4f u11 %+.4f u12 %+.4f u21 %+.4f | x %+.4f y %+.4f detQ %+.5f s1 %+.4f s2 %+.4f' % (src[i], P[i], T[i], u11[i], u12[i], u21[i], x[i], y[i], detQ[i], s1[i], s2[i]))
