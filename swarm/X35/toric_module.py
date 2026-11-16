"""Direct exact pressure quotient module on the toric gE chart; no solver.
Run through swarm/sw run X35. Saves all pseudodivision identities.
"""
import gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();root=Path('swarm/X35');d=json.load(gzip.open(root/'toric_generic.json.gz','rt'));C=fmpq_mpoly_ctx.get(('H','P','W','X','Y'),ordering='lex');H,P,W,X,Y=C.gens();polys=[fmpq_mpoly(z,C) for z in d['equations'][:-1]];F=polys[0]
guards=[fmpq_mpoly(z,C) for z in d['guard_factors']]+[Y-1-3*W];lc=48*(Y-1-3*W)*(Y-1-W)**2
assert lc==C.from_dict({(m[0],0,m[2],m[3],m[4]):c for m,c in F.to_dict().items() if m[1]==3})
def clean(f):
 ps=[]
 for g in guards:
  n=0
  while f:
   q,r=divmod(f,g)
   if r:break
   f=q;n+=1
  ps.append(n)
 if not f:return f,ps,'1'
 den=math.lcm(*(int(c.q) for c in f.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()));scale=C.constant(den)/C.constant(content);return f*scale,ps,str(scale)
def coeff(f,h,p):return C.from_dict({(0,0,m[2],m[3],m[4]):c for m,c in f.to_dict().items() if m[0]==h and m[1]==p})
def reduce(f):
 r=f;q=C.constant(0);k=0
 while r and r.degrees()[1]>=3:
  deg=int(r.degrees()[1]);a=C.from_dict({(m[0],0,m[2],m[3],m[4]):c for m,c in r.to_dict().items() if m[1]==deg});r=lc*r-a*P**(deg-3)*F;q=lc*q+a*P**(deg-3);k+=1
 assert lc**k*f==q*F+r
 z,ps,scale=clean(r);rec={'power':k,'quotient':str(q),'guard_powers':ps,'scale':scale}
 restored=z/fmpq_mpoly(scale,C)
 for g,n in zip(guards,ps):restored*=g**n
 assert restored==r
 return z,rec
reduced=[];reductions=[]
for i,f in enumerate(polys[1:]):
 z,rec=reduce(f);reduced.append(z);reductions.append(rec);print('REDUCED',i,'terms',len(z),'degree',z.total_degree(),'degrees',z.degrees(),flush=True)
rows=[];meta=[];matrix=[]
for j in range(3):
 for i,f in enumerate(reduced):
  z,rec=reduce(P**j*f);assert z.degrees()[0]<=1 and z.degrees()[1]<=2
  row=[coeff(z,h,p) for h in (1,0) for p in (2,1,0)];assert sum((q*H**h*P**p for q,(h,p) in zip(row,[(h,p) for h in (1,0) for p in (2,1,0)])),C.constant(0))==z
  rows.append(z);matrix.append(row);meta.append({'source':i,'power_P':j,**rec})
  print('MODULE',j,i,'terms',sum(len(q) for q in row),'maxdegree',max(int(q.total_degree()) for q in row if q),'degrees',z.degrees(),flush=True)
record={'source':'toric_generic.json.gz','F':str(F),'guard_factors':list(map(str,guards)),'pressure_lc':str(lc),'reduced_rows':list(map(str,reduced)),'reductions':reductions,'module_rows':meta,'matrix':[[str(z) for z in row] for row in matrix],'columns':['H*P^2','H*P','H','P^2','P','1'],'seconds':time.time()-start,'evidence':'exact quotient-module row identities on G*E!=0; no rank or ideal decision'}
blob=gzip.compress(json.dumps(record).encode(),mtime=0);assert len(blob)<1900000;(root/'toric_module.json.gz').write_bytes(blob)
S=fmpq_mpoly_ctx.get(('sat','H','P','W','X','Y'),ordering='lex');g=S.constant(1)
for q in guards:g*=fmpq_mpoly(str(q),S)
texts=[str(F)]+list(map(str,reduced))+[str(S.gens()[0]*g-1)];(root/'toric_reduced_Q.ms').write_text('sat,H,P,W,X,Y\n0\n'+',\n'.join(texts)+'\n')
print('COMPLETE',time.time()-start,flush=True)
