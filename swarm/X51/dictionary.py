# Last updated 2026-11-27 14:52 by X51
"""Compare the raw line coefficients with the first two Cartesian symbol solves."""
from pathlib import Path
import sys

from flint import fmpq_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X45"))
from rows_q import Symbol, accumulate, gradient_component, residual

names = ["h", "g", "s"] + [f"e3_{j}" for j in range(4)] + [f"e4_{j}" for j in range(5)]
ctx = fmpq_mpoly_ctx.get(names, "degrevlex")
h, g, s, a, b, c, d, e40, e41, e42, e43, e44 = ctx.gens()
B = {2: [{(0, 1, 0): h, (0, 0, 1): 1}, {(1, 0, 0): h}, {(1, 0, 0): 1}]}
u = {2: [{(0, 1, 0): h-g/2, (0, 0, 1): 1}, {(1, 0, 0): 2*s-h+g/2}, {(1, 0, 0): -1}]}
for level, variables in [(3, [a, b, c, d]), (4, [e40, e41, e42, e43, e44])]:
    chi, u[level] = Symbol(level).solve(residual(level, B, u), variables)
    B[level] = [gradient_component(chi, j) for j in range(3)]

m2r = u[3][2][2, 0, 0]
m2i = -u[3][1][2, 0, 0]
m3r = u[4][2][3, 0, 0]
m3i = -u[4][1][3, 0, 0]
s1 = u[3][0][1, 1, 0]/2 - m2i + s
expected = [
    s+b-c, -d-2*h*s,
    (-e44+16*d**2+(16*h**2+8*s**2+4*g*s+8*h*s-8*h*g-2)*d)/3
    +(4*s/3+g/6+3*h)*c+(g/6-h)*b
    +g*s/6-4*h*g*s**2/3-2*h*g**2*s/3+4*h**2*s**2/3+4*h**3*s/3,
    -b, -e42,
]
# Stage 5 imposes Delta(d_z(dot residual) + z-bracket residual) = 0.
rows = residual(5, B, u)
tmp = gradient_component(rows[4], 2)
for monomial, value in rows[3].items():
    accumulate(tmp, monomial, value)
condition = sum(gradient_component(gradient_component(tmp, j), j).get((0, 0, 1), 0)
                for j in range(3))
m3r += condition/12

for name, observed, target in zip(("s1v", "nr2", "nr3", "ni2", "ni3"),
                                   (s1, m2r, m3r, m2i, m3i), expected):
    assert observed == target, (name, observed-target)
    print(name, "=", observed)
