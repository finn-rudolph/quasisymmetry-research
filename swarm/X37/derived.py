# Last updated 2026-11-18 22:23 by X37
"""Construct matched controls from an existing strictly parsed input."""
import argparse
import json
from pathlib import Path

from flint import nmod_mpoly_ctx, Ordering
from qslib.msolve import parse_input, write_input

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("input", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("kind", choices=["append","r2only","r2s1","ni2","drop","sat","fullsat","joinrab","match"])
args = parser.parse_args()
source = parse_input(args.input.read_text())
assert source.report.ok, source.report.summary()
p = source.char
ctx = nmod_mpoly_ctx.get(source.variables, p, Ordering.degrevlex)
gens = dict(zip(source.variables, ctx.gens()))
rows = [ctx.from_dict(f) for f in source.polys]
if args.kind == "r2s1":
    assert args.input.stem.startswith("g6_m27_") and args.input.stem.endswith("_L10_s1v")
    i = source.variables.index("tt")
    assert rows[-1].derivative(i) == gens["s1v"] and rows[-1].subs({i:0}) == ctx.constant(p-1)
    info = write_input(args.output,rows[:-1]+[gens["nr2"],rows[-1]],p,source.variables)
elif args.kind == "match":
    assert args.input.stem == "g6_chart_h" and p == 65521
    ref = parse_input((args.input.parent / "g6_m27_65521_L10_nr2.ms").read_text())
    assert ref.report.ok and ref.char == p and ref.variables[-2:] == ("gd","tt")
    ref_ctx = nmod_mpoly_ctx.get(ref.variables, p, Ordering.degrevlex)
    guard_rows = [ref_ctx.from_dict(d) for d in ref.polys[-2:]]
    variables = source.variables[:-1] + ("gd","tt")
    info = write_input(args.output, rows[:-1]+guard_rows, p, variables)
elif args.kind in ("fullsat", "joinrab"):
    assert "_m27_" in args.input.name and args.input.stem.endswith("_L10_nr2")
    guard_eq, target_eq = rows[-2:]
    ig, it = source.variables.index("gd"), source.variables.index("tt")
    assert guard_eq.degrees()[ig] == target_eq.degrees()[it] == 1
    assert guard_eq.subs({ig:0}) == target_eq.subs({it:0}) == ctx.constant(p-1)
    assert all(f.degrees()[ig] == f.degrees()[it] == 0 for f in rows[:-2])
    assert guard_eq.degrees()[it] == target_eq.degrees()[ig] == 0
    product = guard_eq.derivative(ig)*target_eq.derivative(it)
    tail = product if args.kind == "fullsat" else product*gens["tt"]-1
    info = write_input(args.output, rows[:-2]+[tail], p, source.variables)
elif args.kind in ("append", "r2only", "ni2"):
    assert args.input.name.startswith("diag_m27") and args.input.stem.endswith("_base")
    if args.kind == "append":
        # At stage 10 these are previous radical targets at the two archived primes.
        # At stage 9 they are two explicit hypotheses of a conditional test.
        assert p in (65521, 32009)
        rows += [gens["nr2"], gens["nr3"]]
    if args.kind == "r2only":
        rows.append(gens["nr2"])
    info = write_input(args.output, rows, p, source.variables, target=gens["ni2"], target_name="tt", aux_last=True)
else:
    assert args.input.name.startswith("g6_") and "tt" in gens
    target = rows.pop()
    tt = gens["tt"]
    if args.kind == "drop":
        i = source.variables.index("tt")
        assert target.degrees()[i] == 1 and target.subs({"tt": 0}).is_constant()
        h = gens["h0"]
        # Reuse the existing inverse variable. Keep the original constant.
        combined = target.derivative(i) * (6-h) * (6-3*h) * tt + target.subs({"tt": 0})
        info = write_input(args.output, rows+[combined], p, source.variables)
    else:
        i = source.variables.index("tt")
        assert target.degrees()[i] == 1 and target.subs({"tt": 0}).is_constant()
        info = write_input(args.output, rows+[target.derivative(i)], p, source.variables)
summary = dict(variables=info.variables, polynomial_count=info.n_polys, sha256=info.sha256, bytes=info.nbytes)
Path(str(args.output) + ".meta.json").write_text(json.dumps(summary, indent=1) + "\n")
print(json.dumps(summary))
