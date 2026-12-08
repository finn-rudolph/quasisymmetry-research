"""M164 first test, part (a): Jacobian of the eight census polynomials with respect to (u,v,z) on the conic (1),
parametrized by j: r=(j^2+2)/(j^2-2), v=2(j^2+2j+2)/(j^2-2), u=r v, z=(4r^2+2)v-2r(r^2+1).
Rank over Q(j) (exact rank at sample values of j; rank 3 at one value gives rank 3 generically), and the rank of
the three lowest rows H30, W31, W30 alone."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mat
A = fmpq_mpoly_ctx.get(('r', 'u', 'v', 'z'))
R, U, V, Z = A.gens()
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
import re
def parse(p):
    p = re.sub(r"(?<![\^\d])(\d+)", r"Q(\1)", p).replace("^", "**")
    return A.constant(0) + eval(p, {"r": R, "u": U, "v": V, "z": Z, "Q": fmpq})
P = {k: parse(p) for k, p in lines}
def point(j):
    j = fmpq(j)
    r = (j**2+2)/(j**2-2); v = 2*(j**2+2*j+2)/(j**2-2); u = r*v; z = (4*r**2+2)*v-2*r*(r**2+1)
    return [r, u, v, z]
for j in (3, fmpq(5, 7), 11):
    pt = point(j)
    vals = [P[k](*pt) for k in P]
    assert all(x == 0 for x in vals), vals
    J = fmpq_mat([[P[k].derivative(i)(*pt) for i in (1, 2, 3)] for k in P])
    J3 = fmpq_mat([[P[k].derivative(i)(*pt) for i in (1, 2, 3)] for k in ("H30", "W31", "W30")])
    print("j", j, "r", pt[0], "rank of the 8x3 Jacobian", J.rank(), "; rank (H30,W31,W30)", J3.rank())
    for k in P:
        print("   ", k, "gradient zero" if all(P[k].derivative(i)(*pt) == 0 for i in (1, 2, 3)) else "gradient nonzero")
