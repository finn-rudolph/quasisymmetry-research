# Last updated 2026-11-27 09:45 by X48
"""Singular check of the vertical order-one rank test at s=7."""
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights
from i105_cover import singular_control
from i105_exact import SCRATCH


for h in (20612,44909):
    path = SCRATCH/f"i105_vertical1_rank_{h}.ms"
    parsed,sha=weights.read_input(path)
    names=list(parsed.variables)
    ctx=nmod_mpoly_ctx.get(names,parsed.char,Ordering.degrevlex)
    j=names.index("ps")
    values=list(ctx.gens())
    values[j]=ctx.constant(7)
    fs=[ctx.from_dict(f).compose(*values) for f in parsed.polys]
    print("h, s",h,7,"plane SHA",sha,flush=True)
    singular_control(SCRATCH/f"i105_vertical1_singular_{h}.ms",ctx,fs,ctx.constant(1),
                     [n for n in names if n!="ps"])
