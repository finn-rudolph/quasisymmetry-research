"""Orchestrator: gcd of the targets D1(k3v0), D2(k3v0) of two verified Q(k3v0) parameter certificates of X34 for M22's
B(9) slice (1,1,1,1,-1) (different variable orders). Both lie in the ideal I, hence so does g = gcd(D1, D2). If g is a
constant times a power of H = 4 k3v0 - 13, then every solution has H = 0, which X34 excluded exactly over Q, so the
B(9) statement at this slice holds over Q (indeed over C) for every k3v0.
Usage (repo root, conda env qs): python swarm/ORCH/cluster/x34_gcd.py <cert1.json> <cert2.json>
"""
import json
import sys
from pathlib import Path

from flint import fmpq_mpoly, fmpq_mpoly_ctx

c1, c2 = (json.loads(Path(a).read_text()) for a in sys.argv[1:3])
assert c1["parameter"] == c2["parameter"] and c1["verified"] and c2["verified"]
ctx = fmpq_mpoly_ctx.get([c1["parameter"]], ordering="lex")
d1, d2 = fmpq_mpoly(c1["target"], ctx), fmpq_mpoly(c2["target"], ctx)
g = d1.gcd(d2)
H = fmpq_mpoly("4*" + c1["parameter"] + " - 13", ctx)
m = 0
r = g
while r.degrees()[0] > 0:
    q, rem = divmod(r, H)
    if rem != 0:
        break
    r, m = q, m + 1
print(f"deg D1 = {d1.degrees()[0]}, deg D2 = {d2.degrees()[0]}, deg gcd = {g.degrees()[0]}, H-power in gcd = {m}, "
      f"cofactor degree = {r.degrees()[0]}", flush=True)
print("GCD_IS_H_POWER" if r.degrees()[0] == 0 else "GCD_HAS_OTHER_FACTORS", flush=True)
