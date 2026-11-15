"""Modular candidate reconstruction; exact verification is separate."""
import json,re,math
from fractions import Fraction
from pathlib import Path
from sympy.ntheory.modular import crt
primes=[32003,32009,65521]
coeff=[]
for p in primes:
 txt=Path(f'swarm/X19/runs/pencil_ideal_p{p}.txt').read_text().split('FINITE_DIM')[0]
 rows=txt.strip().splitlines()[2:]
 vals=[]
 for row in rows:
  terms=re.findall(r'([+-]\d+)([ab])',row)
  vals.extend(int(n) for n,var in terms)
 assert len(vals)==6,(p,vals)
 coeff.append(vals)
def reconstruct(n,m):
 bound=math.isqrt(m//2); r0,r1=m,int(n);t0,t1=0,1
 while abs(r1)>bound:q=r0//r1;r0,r1=r1,r0-q*r1;t0,t1=t1,t0-q*t1
 if abs(t1)>bound or math.gcd(r1,t1)!=1:return None
 f=Fraction(r1,t1)
 assert (f.numerator-int(n)*f.denominator)%m==0
 return str(f)
rec=[]
for j in range(6):
 n,m=crt(primes,[row[j] for row in coeff]);rec.append(reconstruct(int(n),int(m)))
print(json.dumps({'coefficients':rec}),flush=True)
Path('swarm/X19/runs/pencil_candidate_gb.json').write_text(json.dumps({'coefficients':rec,'primes':primes},indent=2)+'\n')
