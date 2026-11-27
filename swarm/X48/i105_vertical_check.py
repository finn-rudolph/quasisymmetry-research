# Last updated 2026-11-27 10:30 by X48
"""Singular check of the vertical rank and compatibility tests at s=7."""
import argparse
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights
from i105_cover import singular_control
from i105_exact import SCRATCH


parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--v3",action="store_true")
args=parser.parse_args()
files = [f"i105_vertical1_rank_{h}" for h in (20612,44909)] if not args.v3 else [
    n for h in (20612,44909) for n in (f"i105_v3_rank_{h}",f"i105_v3_{h}_order2_norm")]
for name in files:
    path = SCRATCH/f"{name}.ms"
    parsed,sha=weights.read_input(path)
    names=list(parsed.variables)
    ctx=nmod_mpoly_ctx.get(names,parsed.char,Ordering.degrevlex)
    j=names.index("ps")
    values=list(ctx.gens())
    values[j]=ctx.constant(7)
    fs=[ctx.from_dict(f).compose(*values) for f in parsed.polys]
    print(name,"s=7 plane SHA",sha,flush=True)
    singular_control(SCRATCH/f"{name}_singular.ms",ctx,fs,ctx.constant(1),
                     [n for n in names if n!="ps"])
