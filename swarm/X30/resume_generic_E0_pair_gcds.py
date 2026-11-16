"""Cheap exact pair-gcd diagnostic before another expensive resultant."""
import gzip,itertools,json,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
t=time.time();base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex')
fs=[fmpq_mpoly(z['poly'],C) for z in d['minors']];records=[]
for i,j in itertools.combinations(range(5),2):
    g=fs[i].gcd(fs[j]);r={'pair':[i,j],'degrees':list(map(int,g.degrees())),
        'terms':len(g),'seconds':time.time()-t}
    if int(g.total_degree())<=20:r['gcd']=str(g)
    records.append(r);print(r,flush=True)
    (base/'resume_generic_E0_pair_gcds.json').write_text(json.dumps(records,indent=2))
print('COMPLETE',time.time()-t,flush=True)
