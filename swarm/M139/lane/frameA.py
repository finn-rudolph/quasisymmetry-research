"""General shell chart (x,y,z) = (chi,tau,psi) in log variables: F = exp(2p), m = F*lam - 1 = exp(2r), shift c = b/m.
g = dx^2/F + (m/F)(dx - F dy + F c dz)^2 + dz^2/m.
Frame E1 = B/|B| = P d_x + P^-1 d_y,  E2 = -(P R)^-1 d_y,  E3 = grad psi/|grad psi| = R (c d_y + d_z).
Prints frame Ricci components."""
from lp import *
import pickle
DEPENDS.clear(); EXPOF.clear()
declare("p", (0, 1, 1)); declare("r", (1, 1, 1)); declare("c", (1, 1, 1))
EXPOF["P"] = ("p", Fraction(1)); EXPOF["R"] = ("r", Fraction(1))
P, R, c = J("P"), J("R"), J("c")
one = LP.const(1); z = LP()
F = P * P; m = R * R
ginv = [[F, one, z], [one, (one + m) * F**-1 * m**-1 + m * c * c, m * c], [z, m * c, m]]
g = [[(one + m) * F**-1, -m, m * c], [-m, F * m, -F * m * c], [m * c, -F * m * c, m**-1 + F * m * c * c]]
for i in range(3):
    for j in range(3):
        assert sum((g[i][k] * ginv[k][j] for k in range(3)), LP()) == (1 if i == j else 0)
G, Rm, Ric = riemann(g, ginv)
E = [[P, P**-1, z], [z, -P**-1 * R**-1, z], [z, R * c, R]]
for a in range(3):
    for b in range(3):
        assert sum((E[a][i] * E[b][j] * g[i][j] for i in range(3) for j in range(3)), LP()) == (1 if a == b else 0)
RicF = [[sum((E[a][i] * E[b][j] * Ric[i][j] for i in range(3) for j in range(3)), LP()) for b in range(3)] for a in range(3)]
pickle.dump((RicF, dict(DEPENDS), dict(EXPOF)), open("frameA.pkl", "wb"))
if __name__ == "__main__":
    for a in range(3):
        for b in range(a, 3):
            print("Ric(E%d,E%d): %d terms" % (a + 1, b + 1, len(RicF[a][b].d)))
            print("   ", RicF[a][b]); print()
