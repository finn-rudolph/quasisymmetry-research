"""CRT/rational reconstruction of homogeneous GB candidate; not proof alone."""
import argparse,json,pathlib,re,math,gzip,time
from fractions import Fraction
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('answers',nargs='+');a=ap.parse_args();d=json.load(open('swarm/X30/runs/cert_conic_homog.json'));names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');start=time.time();paths=a.answers
if len(paths)==1 and isinstance(json.load(open(paths[0])),list):paths=json.load(open(paths[0]))
crt=None;M=1;primes=[]
for path in paths:
 if path.endswith('.json'):
  stat=json.load(open(path));assert stat['rc']==0;text=b''.join(gzip.decompress(pathlib.Path(p).read_bytes()) for p in stat['chunks']).decode()
 else:text=pathlib.Path(path).read_text()
 p=int(re.search(r'field characteristic:\s*(\d+)',text)[1]);block=text[text.index('[')+1:text.index(']:')];polys=[fmpq_mpoly(s.strip(),C) for s in block.split(',') if s.strip()];gb={tuple(f.monoms()[0]):{tuple(m):int(c)%p for m,c in zip(f.monoms(),f.coeffs())} for f in polys};assert len(gb)==len(polys)
 if crt is None:crt=gb;M=p
 else:
  assert set(gb)==set(crt),'Unlucky leading ideal';inv=pow(M,-1,p)
  for lm,poly in crt.items():
   new=gb[lm]
   for mon in set(poly)|set(new):old=poly.get(mon,0);poly[mon]=old+M*((new.get(mon,0)-old)*inv%p)
  M*=p
 primes.append(p);print('CRT',p,'bits',M.bit_length(),'seconds',time.time()-start,flush=True)
def rr(v,n):
 b=math.isqrt(n//2);r0,r1=n,v;s0,s1=0,1
 while abs(r1)>b:q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
 if not s1 or abs(s1)>b or math.gcd(r1,s1)!=1:return None
 return fmpq(r1,s1)
candidates=[];failed=0;total=0
for lm,poly in sorted(crt.items()):
 terms={}
 for mon,val in poly.items():
  total+=1;rat=rr(val,M)
  if rat is None:failed+=1;continue
  if rat:terms[mon]=rat
 candidates.append(str(C.from_dict(terms)))
print('RECONSTRUCTION',len(primes),'bits',M.bit_length(),'basis',len(crt),'terms',total,'failed',failed,'seconds',time.time()-start,flush=True)
out={'variables':names,'candidate_only':True,'source_model':'swarm/X30/runs/cert_conic_homog.json','modular_answers':paths,'primes':primes,'modulus_bits':M.bit_length(),'failed':failed}
b=pathlib.Path('swarm/X30/runs');chunks=[];buf=[];size=0
for g in candidates:
 if size+len(g)>700000 and buf:
  path=str(b/('cert_homog_candidate_'+str(len(chunks))+'.json.gz'));pathlib.Path(path).write_bytes(gzip.compress(json.dumps(buf).encode(),mtime=0));chunks.append(path);buf=[];size=0
 buf.append(g);size+=len(g)
if buf:
 path=str(b/('cert_homog_candidate_'+str(len(chunks))+'.json.gz'));pathlib.Path(path).write_bytes(gzip.compress(json.dumps(buf).encode(),mtime=0));chunks.append(path)
out['basis_chunks']=chunks;(b/'cert_homog_candidate.json').write_text(json.dumps(out,indent=2));print('CANDIDATE_SAVED',len(chunks),flush=True)
