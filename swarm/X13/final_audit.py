"""Regenerate the exact certificate's input independently of saved metadata."""
import json
from pathlib import Path
from flint import fmpq_mpoly
from model import Model
M=Model(9,[1,0,0,0,1,0,0]);M.span=True
for lev in range(3,10):
    M.step(lev,compatibility_only=lev==9)
    if lev==3:M.fix3([7],[1,0,0,0,0,0,0,0])
d=json.loads(Path('swarm/X13/runs/point3_span_L9.json').read_text())
saved=[fmpq_mpoly(e,M.ctx) for e in d['equations']]
assert sorted(map(str,saved))==sorted(map(str,M.eqs))
assert M.ranktwo()==M.ctx.constant(-12)
for lev in range(1,4):assert not any(M.residual(lev))
oversized=[str(p) for p in Path('swarm/X13').rglob('*') if p.is_file() and p.stat().st_size>2*1024*1024]
assert not oversized,oversized
r=dict(certificate_system_regenerated=True,equations=len(saved),W=-12,low_rows_exact=True,no_oversized_files=True)
Path('swarm/X13/runs/final_audit.json').write_text(json.dumps(r,indent=2));print('CERTIFICATE INPUT REGENERATION PASSED',r)
