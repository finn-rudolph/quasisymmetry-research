import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
C=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex');h,p,w,x,y=C.gens();d=json.load(gzip.open('swarm/X30/runs/generic_h.json.gz','rt'))
f=[fmpq_mpoly(t,C) for t in d['equations'][:-1]]
def cf(g,j,k): return C.from_dict({tuple(0 if i==j else e for i,e in enumerate(m)):c for m,c in g.to_dict().items() if m[j]==k})
parts=[(cf(g,0,1),cf(g,0,0)) for g in f[1:]]
rec=[]
for i,(u,v) in enumerate(parts):
 print('ROW',i,'u',len(u),u.degrees(),'v',len(v),v.degrees(),flush=True)
 rec.append({'row':i,'u':str(u),'v':str(v)})
 if len(u)<100: print('UFACTORS',u.factor(),flush=True)
for i in range(1,5):
 r=parts[0][0]*parts[i][1]-parts[0][1]*parts[i][0]
 print('PAIR',0,i,'terms',len(r),'degree',r.degrees(),flush=True)
 for q in [x,y,2*y-1-w,2*y-2-w,y-1-w,x*(y-1)*(3*y-2*w)-y,y-1-3*w]:
  n=0
  while r:
   a,b=divmod(r,q)
   if b:break
   r=a;n+=1
  if n:print('REMOVE',str(q),n,flush=True)
 print('CLEAN',len(r),r.degrees(),flush=True)
Path('swarm/X35/structure_parts.json.gz').write_bytes(gzip.compress(json.dumps(rec).encode(),mtime=0))
