"""Exploration of the branch sigma_t = 0 of Theorem C (constant t): u, B/F, N_t commute; chart (x,Y,z) with
u = d_x, B/F = d_x + d_Y, N_t = d_z:   g = dx^2/F + (1/(nF))(dx-dY)^2 + (2t/sqrt F)(dx-dY)dz + T n dz^2,  n = 1/m.
Prints, for each coordinate Ricci component, the homogeneity degrees in the jets of n."""
from lp import *
import sys
declare("p", (False, True, True)); declare("n", (True, True, True))
EXPOF["P"] = ("p", Fraction(1))
P = J("P"); n = J("n"); t = LP.var(("t", ())); T = 1 + t * t
DEPENDS["t"] = (False, False, False)
one, zero = LP.const(1), LP()
g = [[P**-2 * (1 + n**-1), -P**-2 * n**-1, t * P**-1],
     [-P**-2 * n**-1, P**-2 * n**-1, -t * P**-1],
     [t * P**-1, -t * P**-1, T * n]]
ginv = [[P * P, P * P, zero], [P * P, P * P * (1 + T * n), t * P], [zero, t * P, n**-1]]
assert all(sum((g[i][l] * ginv[l][j] for l in range(3)), LP()) == LP.const(1 if i == j else 0) for i in range(3) for j in range(3))
G, Riem, Ric = riemann(g, ginv)
def ndeg(mono):
    return sum(e for (nm, idx), e in mono if nm == "n")
names = "xYz"
import pickle
pickle.dump(Ric, open("sigt0.pkl", "wb"))
for i in range(3):
    for j in range(i, 3):
        pol = Ric[i][j]
        degs = sorted(set(ndeg(mm) for mm in pol.d))
        print("Ric_%s%s: %4d terms, degrees in n-jets: %s" % (names[i], names[j], len(pol.d), degs))
