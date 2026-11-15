"""Stream modular bases into CRT; sample rational reconstruction, bounded artifacts."""
import argparse,json,pathlib,re,gzip,time,subprocess,os,random
from flint import fmpq_mpoly_ctx,fmpq_mpoly
from cert_fast_rr import RationalReconstructor
ap=argparse.ArgumentParser();ap.add_argument('--max-primes',type=int,default=128);ap.add_argument('--prune',action='store_true');ap.add_argument('--resume');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');d=json.load(open(b/'cert_conic_homog.json'));names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');start=time.time();crt=None;M=1;primes=[];samples=None;candidate=None;import sympy as s
prime=1000000007;env=dict(os.environ,SW_TIMEOUT='15',SW_MEM_GB='4')
if a.resume:
 state=json.load(open(a.resume));assert state['variables']==names;M=int(state['modulus']);primes=state['primes'];prime=primes[-1];crt={}
 for path in state['crt_chunks']:
  for lm,terms in json.loads(gzip.decompress(pathlib.Path(path).read_bytes())):crt[tuple(lm)]={tuple(mon):int(v) for mon,v in terms}
 print('RESUMED',len(primes),'primes',flush=True)
def parse(status):
 t=b''.join(gzip.decompress(pathlib.Path(p).read_bytes()) for p in status['chunks']).decode();block=t[t.index('[')+1:t.index(']:')];F=[fmpq_mpoly(x.strip(),C) for x in block.split(',') if x.strip()];return {tuple(map(int,f.monoms()[0])):{tuple(map(int,m)):int(c)%prime for m,c in zip(f.monoms(),f.coeffs())} for f in F}
for idx in range(a.max_primes-len(primes)):
 if primes:prime=int(s.nextprime(prime))
 stat=b/('cert_conic_homog_p'+str(prime)+'_status.json')
 prev=json.loads(stat.read_text()) if stat.exists() else {}
 if prev.get('rc')!=0 or not all(pathlib.Path(p).exists() for p in prev.get('chunks',[])) or not prev.get('chunks'):
  with (b/('cert_homog_msolve_p'+str(prime)+'_driver.txt')).open('w') as out:
   rc=subprocess.run(['swarm/sw','run','X30','swarm/X30/cert_homog_msolve.py','--seconds','10','--prime',str(prime)],stdout=out,stderr=subprocess.STDOUT,env=env).returncode
  assert rc==0
 status=json.loads(stat.read_text());assert status['rc']==0;gb=parse(status)
 if candidate is not None:
  wrong=0
  for lm,poly in candidate.items():
   for mon in set(poly)|set(gb[lm]):
    c=poly.get(mon,0)
    if int(c.numerator)*pow(int(c.denominator),-1,prime)%prime!=gb[lm].get(mon,0):wrong+=1
  print('FRESH_PRIME_CHECK',prime,'wrong',wrong,flush=True)
  if wrong==0:print('RECONSTRUCTED_CANDIDATE',len(primes),flush=True);break
  candidate=None
 if crt is None:crt=gb;M=prime
 else:
  assert set(gb)==set(crt),'unlucky leading ideal';inv=pow(M,-1,prime)
  for lm,poly in crt.items():
   new=gb[lm]
   for mon in set(poly)|set(new):v=poly.get(mon,0);poly[mon]=v+M*((new.get(mon,0)-v)*inv%prime)
  M*=prime
 primes.append(prime)
 if a.prune and idx>0:
  for p in status['chunks']:pathlib.Path(p).unlink()
  status['basis_pruned_after_crt']=True;stat.write_text(json.dumps(status,indent=2))
 if samples is None:
  positions=[(lm,mon) for lm,poly in crt.items() for mon in poly];samples=random.Random(30).sample(positions,500)
 if len(primes)%16==0:
  rr=RationalReconstructor(M);fail=sum(rr(crt[lm][mon]) is None for lm,mon in samples);print('SAMPLE',len(primes),'bits',M.bit_length(),'failed',fail,'seconds',time.time()-start,flush=True)
  if fail==0:
   candidate={};fullfail=0
   for lm,poly in crt.items():
    target={}
    for mon,val in poly.items():
     q=rr(val)
     if q is None:fullfail+=1
     elif q:target[mon]=q
    candidate[lm]=target
   print('FULL_RECONSTRUCTION',len(primes),'failed',fullfail,'seconds',time.time()-start,flush=True)
   if fullfail:candidate=None
  rr.close()
else:print('PRIME_LIMIT',a.max_primes,flush=True)
out={'variables':names,'candidate_only':True,'source_model':'swarm/X30/runs/cert_conic_homog.json','primes':primes,'modulus_bits':M.bit_length(),'reconstructed':candidate is not None,'seconds':time.time()-start,'proof_modular_status':'swarm/X30/runs/cert_conic_homog_p32003_status.json'}
if candidate is not None:
 out['failed']=0;chunks=[];buf=[];nbytes=0
 for lm,poly in sorted(candidate.items()):
  text=str(C.from_dict(poly))
  if nbytes+len(text)>700000 and buf:
   path=str(b/('cert_homog_candidate_'+str(len(chunks))+'.json.gz'));data=gzip.compress(json.dumps(buf).encode(),mtime=0);assert len(data)<1900000;pathlib.Path(path).write_bytes(data);chunks.append(path);buf=[];nbytes=0
  buf.append(text);nbytes+=len(text)
 if buf:
  path=str(b/('cert_homog_candidate_'+str(len(chunks))+'.json.gz'));data=gzip.compress(json.dumps(buf).encode(),mtime=0);assert len(data)<1900000;pathlib.Path(path).write_bytes(data);chunks.append(path)
 out['basis_chunks']=chunks
else:
 # Save bounded independent chunks of the exact CRT state for a continuation.
 chunks=[];buf=[];nbytes=0
 for lm,poly in sorted(crt.items()):
  item=[list(map(int,lm)),[[list(map(int,mon)),str(v)] for mon,v in poly.items()]];text=json.dumps(item)
  if nbytes+len(text)>700000 and buf:
   path=str(b/('cert_crt_state_'+str(len(chunks))+'.json.gz'));pathlib.Path(path).write_bytes(gzip.compress(json.dumps(buf).encode(),mtime=0));chunks.append(path);buf=[];nbytes=0
  buf.append(item);nbytes+=len(text)
 if buf:
  path=str(b/('cert_crt_state_'+str(len(chunks))+'.json.gz'));pathlib.Path(path).write_bytes(gzip.compress(json.dumps(buf).encode(),mtime=0));chunks.append(path)
 out['crt_chunks']=chunks;out['modulus']=str(M)
(b/('cert_homog_candidate.json' if candidate is not None else 'cert_crt_state.json')).write_text(json.dumps(out,indent=2));print('FINISHED',out['reconstructed'],'seconds',time.time()-start,flush=True)
