"""M164 referee: Jacobian rank in (u,v,z) of {H30,W30,W31,H41} and of M160's seven rows on the conic (1), at sample
points of the parametrization by j (rank at one point bounds the generic rank from below). Rows: census8.txt."""
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mat
import re
A = fmpq_mpoly_ctx.get(('r', 'u', 'v', 'z')); R, U, V, Z = A.gens()
rows = dict(l.split(" ", 1) for l in open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "brief", "census8.txt")).read().splitlines())
def parse(p):
    p = re.sub(r"(?<![\^\d])(\d+)", r"Q(\1)", p).replace("^", "**")
    return A.constant(0) + eval(p, {"r": R, "u": U, "v": V, "z": Z, "Q": fmpq})
P = {k: parse(p) for k, p in rows.items()}
for j in (fmpq(3), fmpq(5, 7)):
    r = (j**2+2)/(j**2-2); v = 2*(j**2+2*j+2)/(j**2-2); u = r*v; z = (4*r**2+2)*v-2*r*(r**2+1); pt = [r, u, v, z]
    for name, ks in (("four", ("H30", "W30", "W31", "H41")), ("seven", ("H30", "W30", "W31", "H41", "H42", "H43", "H44"))):
        assert all(P[k](*pt) == 0 for k in ks)
        J = fmpq_mat([[P[k].derivative(i)(*pt) for i in (1, 2, 3)] for k in ks])
        print("j", j, name, "rank", J.rank())
