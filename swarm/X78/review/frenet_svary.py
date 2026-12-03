"""Referee check of X75 regular_position_prime.md, varying-S branch: h=f=0, omF=5/2, S=3X/4 at leading order.
Expected: radial H30 gives lFG=-5g/4, lFF=-37/16, hFFF=0; (W30 - 35/4 W11) has no Y-derivatives, equals
-15X^2 Y/2 + P*(X); the trace constant coefficient forces 15 beta/4 = 0."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flint import fmpq
import frenet_leading as L   # runs its own checks first (cheap)

R, G, zero = L.R, L.G, L.zero
x, b, T = G["x"], G["b"], G["T"]
prof = {p: G[p] for p in L.PARAMS}
prof.update(hF=zero, hFF=zero, omF=R.constant(fmpq(5, 2)))
J = L.J
S = x*fmpq(3, 4)
Y = G["Y0"]
field = {"T": T*(S - x), "x": -x**2 + 2*b*T**2*Y - b**2*T**4}
for j in range(J-1):
    field[f"Y{j}"] = G[f"Y{j+1}"]


def D(f):
    out = zero
    for k, v in field.items():
        df = f.derivative(L.names.index(k))
        if df != 0:
            out += df*v
    return L.trunc(out)


spn = b*T**2 - Y
val = {"K0": (1, L.one), "Kb0": (1, L.one), "u0": (-1, L.one), "ub0": (-1, L.one), "g0": (1, x + b*T**2),
       "gb0": (1, x - b*T**2)}
q, qb = (S + Y)*fmpq(1, 2), (S - Y)*fmpq(1, 2)
for j in range(7):
    val[f"Q{j}"], val[f"Qb{j}"] = (0, q), (0, qb)
    q, qb = D(q) + 2*spn*q, D(qb) - 2*spn*qb
for p in L.PARAMS:
    val[p] = (0, prof[p])
for k in ("C3", "H30", "W11", "W30", "W31"):
    o_, c = L.lead(L.evaluate(val, L.rows, L.RS[k]))
    print("S=3x/4:", k, "lead T^%s" % o_, ":", c, flush=True)
