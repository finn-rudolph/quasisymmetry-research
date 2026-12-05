"""Fork A (REVIEW_3): the tau-column of the lane's transverse matrices (critical_actual.calculate, F = 0, o = 4,
K0 = 0: d/dtau of the weight-3 nonradial coefficients at tau = 0, i.e. the AT coefficients; d/dtau of the radial
weight-2 coefficient, i.e. H_T) against the second-order forms of critical_graph_review.txt, whose AT parts the own
chart reproduced at eight rates with a general profile (A_cmp_lower_m13*.txt). Symbolic identity in r, c, d.
"""
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from A_cmp_lower import lane_second, ROWS  # noqa: E402
from critical_actual import calculate  # noqa: E402

with redirect_stdout(StringIO()):
    _, mixed = calculate("review", 3, False, True)


def conv(y):
    loc = {k: s.Symbol(k) for k in y.n.context().names()}
    return s.sympify(str(y.n).replace("^", "**"), locals=loc) / s.sympify(str(y.d).replace("^", "**"), locals=loc)


r, c, d, x, tau = s.symbols("r c d x tau")
V = (1 + r) / (16 * r)
graph = lane_second()
for k in ROWS:
    at_actual = s.diff(conv(mixed[3][k]), tau).subs(tau, 0)
    at_graph = s.diff(graph[k], x) / (c * V)
    print(k, "AT: actual / graph =", s.factor(s.cancel(at_actual / at_graph)), "| free symbols of actual:",
          sorted(map(str, at_actual.free_symbols)), flush=True)
HT = s.diff(conv(mixed[2]["H30"]), tau).subs(tau, 0)
print("H30 T coefficient / (-(r+1)^4/(16 r (r^2+4r+1))):",
      s.factor(s.cancel(HT / (-(r + 1)**4 / (16 * r * (r**2 + 4 * r + 1))))), flush=True)
print("complete", flush=True)
