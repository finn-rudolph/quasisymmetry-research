# Last updated 2026-11-26 18:47 by X43
"""Projection of the actual new part of Bn (boundary n=0, mp=0) on the guarded plane."""
from pathlib import Path
from qslib import msolve
from flint import nmod_mpoly_ctx
from inputs import digest
import sys
src=Path(sys.argv[1]); dest=Path(sys.argv[2]); pi=msolve.parse_input(src.read_text())
assert pi.report.ok and pi.char==65521
v=list(pi.variables); names=['a2','a3','sig','zg','h0','g0']; rows=[]
for d in pi.polys:
    f={tuple(e[v.index(i)] for i in names):c for e,c in d.items() if not e[v.index('n')] and not e[v.index('mp')]}
    if f: rows.append(f)
msolve.write_input(str(dest),rows,65521,names)
run=msolve.run_msolve(str(dest),timeout=180,threads=2,mode='g2',linalg=2,elim=4,elim_drl=0)
print('BNNEW',digest(dest),run.summary(),flush=True)
if not run.answer.ok: sys.exit(3)
C=nmod_mpoly_ctx.get(names[-2:],65521); got=0
for row in run.answer.basis:
    f=msolve.parse_polynomial(row,names)
    if any(any(e[:-2]) for e in f):continue
    a=C.from_dict({e[-2:]:c for e,c in f.items()}); got+=1;print('ELIM',str(a),[(str(g),k) for g,k in a.factor()[1]],flush=True)
print('PARAMETER GENERATORS',got)
