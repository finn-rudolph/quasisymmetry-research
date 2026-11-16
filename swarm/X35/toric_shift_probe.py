import gzip,json,time,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();r=Path('swarm/X35');d=json.load(gzip.open(r/'toric_generic.json.gz','rt'));C=fmpq_mpoly_ctx.get(('H','P','W','X','Y'),ordering='lex');H,P,W,X,Y=C.gens();f=[fmpq_mpoly(s,C) for s in d['equations'][:-1]]
print('COMPOSE_DOC',f[0].compose.__doc__,flush=True)
records=[]
for a,b,c in itertools.product([-2,-1,0,1,2],[-2,-1,0,1,2],[0,1]):
 wn=W+a*Y+b;yn=Y+c
 # A genuine simultaneous affine invertible map.
 out=[q.compose(H,P,wn,X,yn) for q in f]
 rec={'w':[a,b],'y_shift':c,'terms':[len(q) for q in out],'degrees':[int(q.total_degree()) for q in out]};records.append(rec)
records.sort(key=lambda z:(sum(z['degrees']),sum(z['terms'])))
for z in records[:10]:print('BEST',z,flush=True)
(r/'toric_shift_probe.json').write_text(json.dumps({'records':records,'seconds':time.time()-start},indent=2));print('DONE',time.time()-start,flush=True)
