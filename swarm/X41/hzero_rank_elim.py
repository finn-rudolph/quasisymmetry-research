# Last updated 2026-11-22 20:03 by X41 (Codex), structural assistant
"""Small exact B-resultants of the h=0 linear-offset maximal minors."""
import gzip,json,time,subprocess,resource,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;d=json.loads(gzip.decompress((H/'runs/hzero_rank_locus.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens()
pp=[];start=time.time();out=[];common=None
for r in d['minors']:
    f=parse(r['polynomial'],c,names);k=min(m[0] for m in f.to_dict());f=f/z**k
    f=f/f.leading_coefficient();pp.append(f)
for i,j in [(0,1),(0,2),(1,2),(0,3),(2,4),(0,5)]:
    R=pp[i].resultant(pp[j],'B');fac=[]
    if R:
        k=min(m[0] for m in R.to_dict());R=R/z**k;R=R/R.leading_coefficient()
        common=R if common is None else common.gcd(R)
        unit,factors=R.factor();fac=[[str(p),int(e)] for p,e in factors]
        print('RES',i,j,'terms',len(R),'degrees',R.degrees(),'factor terms',[(len(p),e,p.degrees()) for p,e in factors],
              'common',len(common),common.degrees(),'seconds',round(time.time()-start,3),flush=True)
    else:print('ZERO RESULTANT',i,j,flush=True)
    out.append({'pair':[i,j],'resultant_primitive':str(R),'factors':fac})
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound: no conclusion from stop')
output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
        'guard':'z!=0','minors_primitive':list(map(str,pp)),'resultants':out,'common':str(common)}
payload=gzip.compress((json.dumps(output,default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs/hzero_rank_elim.json.gz').write_bytes(payload)
print('DONE bytes',len(payload),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
