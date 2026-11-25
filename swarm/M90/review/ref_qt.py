# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee of M90: check_basis with params decides over the FIELD Q(t) (REVIEW.md, verdict 1)."""
from qslib import singular as S
# over Q(t): t is a unit, so (t*x) = (x) although they differ at t = 0
c = S.check_basis(["t*x"], ["x"], char=0, variables=["x"], params=["t"])
print("(t*x) vs (x) over Q(t): holds", c.holds, c.remainders)
# the same with t as a variable (over Q[t, x]): not equal
c = S.check_basis(["t*x"], ["x"], char=0, variables=["x", "t"])
print("(t*x) vs (x) over Q[x,t]: holds", c.holds, c.remainders)
# a basis over Q(t) whose leading coefficient vanishes at t = 1: {(t-1)*x - 1, y} vs F = {(t-1)*x*y - y, (t-1)*x - 1, y}
c = S.check_basis(["t*x-x-1", "y"], ["t*x-x-1", "y"], char=0, variables=["x", "y"], params=["t"])
print("leading coefficient t-1 over Q(t): holds", c.holds)
# a non-GB over Q(t) found: G = {x^2 - t, x*y - 1} (dp, x > y), as in the lane's test
c = S.check_basis(["x^2-t", "x*y-1"], ["x^2-t", "x*y-1"], char=0, variables=["x", "y"], params=["t"])
print("x^2-t, x*y-1 over Q(t): is_gb", c.is_gb, c.remainders)
