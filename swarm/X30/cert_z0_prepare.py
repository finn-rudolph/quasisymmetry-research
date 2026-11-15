"""Necessary augmented minors/resultants on Z=0, with no extra division."""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--triples',default='012,013,014,023');ap.add_argument('--resultants',action='store_true');a=ap.parse_args();start=time.time()
d=json.loads(Path('swarm/X30/runs/scope_z0_system.json').read_text())
A=fmpq_mpoly_ctx.get(('K2','T','p','y','x'),ordering='lex')
B=fmpq_mpoly_ctx.get(('p','y','x'),ordering='lex');p,y,x=B.gens()
raw=[fmpq_mpoly(t,A) for t in d['equations'][:-1]]
guards=[fmpq_mpoly(t,B) for t in d['guards']]
def part(f,k,t):return B.from_dict({tuple(m[2:]):c for m,c in f.to_dict().items() if m[0]==k and m[1]==t})
assert len(raw)==7 and all(m[:2]==(0,0) for m in raw[0].to_dict())
F=part(raw[0],0,0);assert all(m[0]+m[1]<=1 for f in raw[1:] for m in f.to_dict())
rows=[(part(f,1,0),part(f,0,1),part(f,0,0)) for f in raw[1:]]
def clean(f):
 powers=[]
 for g in guards:
  k=0
  while f:
   z,r=divmod(f,g)
   if r:break
   f=z;k+=1
  powers.append(k)
 assert f
 den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
 co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
 if f.coeffs()[0]<0:co=-co
 return f/co,powers,str(co)+'/'+str(den)
print('F degrees',F.degrees(),'terms',len(F),flush=True)
for triple in a.triples.split(','):
 i,j,k=map(int,triple);ai,bi,ci=rows[i];aj,bj,cj=rows[j];ak,bk,ck=rows[k]
 E=ai*(bj*ck-cj*bk)-bi*(aj*ck-cj*ak)+ci*(aj*bk-bj*ak)
 E,units,co=clean(E);out={'triple':triple,'F':str(F),'minor':str(E),'guards':d['guards'],
  'removed_guard_powers':units,'removed_content':co}
 print('MINOR',triple,'degrees',E.degrees(),'terms',len(E),'seconds',time.time()-start,flush=True)
 if a.resultants:
  R=F.resultant(E,'p');R,units,co=clean(R)
  out.update(resultant=str(R),resultant_removed_guard_powers=units,resultant_content=co)
  print('RESULTANT',triple,'degrees',R.degrees(),'terms',len(R),'seconds',time.time()-start,flush=True)
 blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000
 Path('swarm/X30/runs/cert_z0_minor_'+triple+'.json.gz').write_bytes(blob)
