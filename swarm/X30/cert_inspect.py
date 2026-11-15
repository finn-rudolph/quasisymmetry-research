import json
from flint import fmpq_mpoly_ctx,fmpq_mpoly
j=json.load(open('swarm/X30/runs/cert_conic.json'));C=fmpq_mpoly_ctx.get(j['variables'],ordering='degrevlex');F=[fmpq_mpoly(e,C) for e in j['equations']]
for i,f in enumerate(F):print(i,'degree',f.total_degree(),'terms',len(f),'lm',f.monoms()[0],'lc',f.coeffs()[0])
for i in range(6):
 for k in range(i):
  fi,fk=F[i],F[k]
  if fi.monoms()[0]==fk.monoms()[0]:
   h=fi/fmpq_mpoly(str(fi.coeffs()[0]),C)-fk/fmpq_mpoly(str(fk.coeffs()[0]),C)
   print('leading_cancel',i,k,'degree',h.total_degree(),'terms',len(h))
