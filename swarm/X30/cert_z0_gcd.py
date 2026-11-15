"""Inspect exact common factors; no factors are discarded here."""
import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
start=time.time();C=fmpq_mpoly_ctx.get(('p','y','x'),ordering='lex')
data=[json.load(gzip.open('swarm/X30/runs/cert_z0_minor_'+t+'.json.gz','rt')) for t in ['012','013','014','023']]
F=fmpq_mpoly(data[0]['F'],C);pd=int(F.degrees()[0])
lc=C.from_dict({(0,m[1],m[2]):c for m,c in F.to_dict().items() if m[0]==pd})
print('F leading factorization',lc.factor(),flush=True)
G=[fmpq_mpoly(d['resultant'],C) for d in data];g=G[0]
for f in G[1:]:
 g=g.gcd(f);print('gcd degrees',g.degrees(),'terms',len(g),'seconds',time.time()-start,flush=True)
out={'common_factor':str(g),'factorization':str(g.factor()),'pressure_leading':str(lc),'seconds':time.time()-start}
Path('swarm/X30/runs/cert_z0_gcd.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
