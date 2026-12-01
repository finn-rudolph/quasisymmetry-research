"""Referee: is the system covariant under the horizontal translation m -> m + c (an isometry of the half-plane)?

The first equation is: a_F -> a_F + a_G c (and I shifted). Look for new constants with
Phat(m + c; constants) = Phat(m; constants') identically in the jets, u and m.
"""
import sys
import sympy as sp
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import CONSTS, P, Q, aF, aG, dFG, dGG, eta, aFF, aFFF, load_phat, m, u  # noqa: E402

phat = load_phat()
c = sp.symbols("c", real=True)
new = sp.symbols("nF nG nFG nGG neta nFF nFFF", real=True)
lhs = sp.expand(phat.xreplace({m: m + c}))
rhs = sp.expand(phat.xreplace(dict(zip(CONSTS, new))))
gens = list(P) + list(Q) + [u, m]
eqs = sp.Poly(lhs - rhs, *gens).coeffs()
sol = sp.solve(eqs, new, dict=True)
print("solutions:", sol)
# at aF = aG = 0: dependence on m only through dGG
p00 = phat.xreplace({aF: 0, aG: 0})
print("aF = aG = 0: d/dm Phat =", sp.factor(p00.diff(m)))
