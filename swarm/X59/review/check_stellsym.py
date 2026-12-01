"""Referee: behaviour of Phat under stellarator symmetry (kappa, tau even about s = 0).

Then p(-s) = -conj p(s), so the j-th jets map as p_j -> (-1)^(j+1) q_j, q_j -> (-1)^(j+1) p_j; u is even and
m(-s) = 2 m0 - m(s) with m0 = m(0). Phat = 0 is invariant under the symmetry iff Phat(sigma jets) = conj Phat.
We list the part of Phat(sigma) - conj(Phat) by constant group.
"""
import sys
import sympy as sp
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import CONSTS, P, Q, aF, aG, dFG, dGG, eta, aFF, aFFF, conj_pq, load_phat, m, u  # noqa: E402

phat = load_phat()
m0 = sp.symbols("m0", real=True)
sig = {**{P[j]: (-1) ** (j + 1) * Q[j] for j in range(5)}, **{Q[j]: (-1) ** (j + 1) * P[j] for j in range(5)},
       m: 2 * m0 - m}
d = sp.expand(phat.xreplace(sig) - conj_pq(phat))

def show(expr):
    poly = sp.Poly(expr, *CONSTS)
    for mon, cf in poly.terms():
        name = "*".join(f"{c}^{k}" if k > 1 else str(c) for c, k in zip(CONSTS, mon) if k) or "1"
        cf = sp.expand(cf)
        n = len(sp.Add.make_args(cf))
        txt = str(cf) if n <= 6 else f"<{n} terms>"
        print(f"  {name}: {txt}")


print("Phat(sigma) - conj(Phat), by constant monomial (m0 = m(0) free):")
show(d)
print("the same with m0 = 0 (m odd about the symmetry point):")
show(sp.expand(d.subs(m0, 0)))

# covariance: the stellarator involution together with (aG, dFG) -> (-aG, -dFG) (the orientation reversal B -> -B,
# G -> -G) maps Phat to conj(Phat) when m is odd (m0 = 0)
flip = {**sig, m: -m, aG: -aG, dFG: -dFG}
cov = sp.expand(phat.xreplace(flip) - conj_pq(phat))
print("Phat(sigma; aG -> -aG, dFG -> -dFG) - conj(Phat) with m odd:", cov)
assert cov == 0
