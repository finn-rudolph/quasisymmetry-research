"""Inspect geometry pivot on Z=0 with exact factorizations. Run via sw."""
import json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
t=time.time()
d=json.loads(Path('swarm/X30/runs/scope_z0_system.json').read_text())
A=fmpq_mpoly_ctx.get(('K2','T','p','y','x'),ordering='lex')
B=fmpq_mpoly_ctx.get(('p','y','x'),ordering='lex')
p,y,x=B.gens()
raw=[fmpq_mpoly(s,A) for s in d['equations'][:-1]]
def part(f,k,t):
    return B.from_dict({m[2:]:c for m,c in f.to_dict().items() if m[:2]==(k,t)})
out=[]
for i,f in enumerate(raw):
    row=[part(f,1,0),part(f,0,1),part(f,0,0)]
    rec={'row':i,'degrees':[list(map(int,a.degrees())) for a in row],
         'terms':[len(a) for a in row]}
    print(rec,flush=True)
    if i in (0,1):
        rec['factors']=[str(a.factor()) if a else '0' for a in row]
        print('FACTORS',rec['factors'],flush=True)
    out.append(rec)
Path('swarm/X30/runs/resume_z0_structure.json').write_text(json.dumps(out,indent=2))
print('COMPLETE',time.time()-t,flush=True)
