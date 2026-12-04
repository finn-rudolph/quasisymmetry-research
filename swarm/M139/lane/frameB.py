"""Question B chart (zero shift), exponential variables: F = exp(2p), f = exp(s), m = exp(2r).
Orthonormal frame E1 = e^p (d_x + e^-s d_y) = B/|B|, E2 = -e^(p-r-s) d_y, E3 = e^r d_z = grad psi/|grad psi|.
Prints the frame components of Ricci as Laurent polynomials."""
from lp import *
import pickle
DEPENDS.clear(); EXPOF.clear()
declare("p", (0, 1, 1)); declare("s", (0, 1, 1)); declare("r", (1, 1, 1))
EXPOF["P"] = ("p", Fraction(1)); EXPOF["S"] = ("s", Fraction(1)); EXPOF["R"] = ("r", Fraction(1))
P, S, R = J("P"), J("S"), J("R")
one = LP.const(1); z = LP()
F = P * P; f = S; m = R * R
g = [[(one + m) * F**-1, -m * f * F**-1, z], [-m * f * F**-1, m * f * f * F**-1, z], [z, z, m**-1]]
ginv = [[F, F * f**-1, z], [F * f**-1, (one + m) * F * m**-1 * f**-2, z], [z, z, m]]
for i in range(3):
    for j in range(3):
        assert sum((g[i][k] * ginv[k][j] for k in range(3)), LP()) == (1 if i == j else 0)
G, Rm, Ric = riemann(g, ginv)
E = [[P, P * S**-1, z], [z, -P * R**-1 * S**-1, z], [z, z, R]]
# orthonormality check
for a in range(3):
    for b in range(3):
        assert sum((E[a][i] * E[b][j] * g[i][j] for i in range(3) for j in range(3)), LP()) == (1 if a == b else 0)
RicF = [[sum((E[a][i] * E[b][j] * Ric[i][j] for i in range(3) for j in range(3)), LP()) for b in range(3)] for a in range(3)]
pickle.dump((RicF, dict(DEPENDS), dict(EXPOF)), open("frameB.pkl", "wb"))
for a in range(3):
    for b in range(a, 3):
        print("Ric(E%d,E%d) =" % (a + 1, b + 1), RicF[a][b]); print()
