#!/usr/bin/env python3
"""Referee of M155: X73's W11 leading equation at a type-(iii) pole, from MY equations (review/fin_III.json).
Substitute the leading relations M0 = -2 X0 (Da[-2]) and omF = 10 W0^2 - 40 X0^2 (Du[-2], X73's T omF = 10 S - 40)
and factor De[-3] (= W11 at its lowest order) and Du[-2]."""
import json, sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import parse_terms

d = json.loads((Path(__file__).resolve().parent / "fin_III.json").read_text())
names = d["vars"]
ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
g = dict(zip(names, ctx.gens()))


def P(s):
    out = ctx.constant(0)
    for co, mono in parse_terms(s):
        t = ctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            t = t * g[v] ** e
        out = out + t
    return out


for n in ("Da[-2]", "Du[-2]", "De[-3]"):
    print(n, ":", d["eqs"][n])
sub = {"l0": -2 * g["x0"], "omF": 10 * g["w0"] ** 2 - 40 * g["x0"] ** 2}
args = [sub.get(v, g[v]) for v in names]
for n in ("Du[-2]", "De[-3]"):
    f = P(d["eqs"][n]).compose(*args)
    c, facs = f.factor()
    print(f"{n} at M0 = -2 X0, omF = 10 W0^2 - 40 X0^2: {f}   factors: {c} * " +
          " * ".join(f"({h})^{m}" for h, m in facs))
