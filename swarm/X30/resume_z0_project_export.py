"""Export necessary bivariate Z=0 eliminants with original guards only."""
import json,gzip
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
C=fmpq_mpoly_ctx.get(('sat','y','x'),ordering='degrevlex')
sat,y,x=C.gens()
names=['012','013','014','023','015']
rows=[]
for n in names:
    d=json.loads(gzip.decompress(Path('swarm/X30/runs/cert_z0_minor_'+n+'.json.gz').read_bytes()))
    r=fmpq_mpoly(d['resultant'],C)
    rows.append(str(r))
g=x*y*(y-1)*(x*(y-1)*(y-2)+y)*(x*(y-1)*(y-4)+y)*(-x*(y-1)*(y+2)+y)
rows.append(str(sat*g-1))
Path('swarm/X30/runs/resume_z0_project.ms').write_text('sat,y,x\n0\n'+',\n'.join(rows)+'\n')
print('EXPORTED',len(rows),'necessary rows, original guard only',flush=True)
