import gzip,json,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly
C=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex');h,p,w,x,y=C.gens();d=json.load(gzip.open('swarm/X35/structure_parts.json.gz','rt'))
U=[fmpq_mpoly(r['u'],C) for r in d];V=[fmpq_mpoly(r['v'],C) for r in d]
for i in range(5):
 print('UFACTOR',i,U[i].factor(),flush=True)
print('U01GCD',U[0].gcd(U[1]),flush=True)
