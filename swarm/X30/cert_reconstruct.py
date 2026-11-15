"""Reconstruct a rational homogeneous GB candidate from complete msolve bases.
The candidate is discovery output only until the Hilbert/GB audit passes.
"""
import argparse,json,pathlib,re,math
from fractions import Fraction
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('answers',nargs='+');a=ap.parse_args();d=json.load(open('swarm/X30/runs/cert_conic_homog.json'));names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');allgb=[];primes=[]
for path in a.answers:
 text=pathlib.Path(path).read_text();p=int(re.search(r'field characteristic:\s*(\d+)',text)[1]);block=text[text.index('[')+1:text.index(']:')];polys=[fmpq_mpoly(s.strip(),C) for s in block.split(',') if s.strip()];gb={tuple(f.monoms()[0]):{tuple(m):int(c)%p for m,c in zip(f.monoms(),f.coeffs())} for f in polys};assert len(gb)==len(polys);allgb.append(gb);primes.append(p)
assert all(set(g)==set(allgb[0]) for g in allgb),'Unlucky initial ideal'
def rr(v,n):
 b=math.isqrt(n//2);r0,r1=n,v;s0,s1=0,1
 while abs(r1)>b:q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
 if not s1 or abs(s1)>b or math.gcd(r1,s1)!=1:return None
 return Fraction(r1,s1)
keys=sorted(allgb[0]);candidates=[];M=math.prod(primes);failed=0
for lm in keys:
 supports=set().union(*(set(g[lm]) for g in allgb));terms={}
 for mon in supports:
  val=0;mod=1
  for gb,p in zip(allgb,primes):val+=mod*((gb[lm].get(mon,0)-val)*pow(mod,-1,p)%p);mod*=p
  rat=rr(val,M)
  if rat is None:failed+=1;continue
  if rat:terms[mon]=fmpq(rat.numerator,rat.denominator)
 if not failed:candidates.append(str(C.from_dict(terms)))
print('primes',primes,'modulus_bits',M.bit_length(),'basis_count',len(keys),'reconstruction_failures',failed)
if failed:raise SystemExit(1)
out={'variables':names,'equations':candidates,'candidate_only':True,'source_model':'swarm/X30/runs/cert_conic_homog.json','modular_answers':a.answers,'primes':primes,'modulus_bits':M.bit_length()};text=json.dumps(out,indent=2);assert len(text)<1900000;pathlib.Path('swarm/X30/runs/cert_homog_candidate.json').write_text(text)
