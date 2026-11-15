"""Heuristic rational reconstruction only. It does not promote modular output to proof."""
import json,math,sys
from pathlib import Path
from fractions import Fraction
out=Path('swarm/X4/runs')
files=sys.argv[1:] or ['physical_M10_p67108859.json','physical_M12_p33554393.json']
res=[]
for name in files:
    prime=int(name.rsplit('_p',1)[1].split('.')[0])
    data=json.loads((out/name).read_text())[0]['normal']
    res.append((prime,data))
mod=math.prod(p for p,_ in res)
def rr(x):
    if x==0:return '0'
    bound=math.isqrt(mod//2);r0,r1=mod,x;s0,s1=0,1
    while abs(r1)>bound:
        q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
    return str(Fraction(r1,s1)) if s1 and abs(s1)<=bound and math.gcd(r1,s1)==1 else None
q=[]
for i in range(2):
    row=[]
    for j in range(2):
        x=0;prod=1
        for prime,data in res:
            x=x+prod*((data[i][j]-x)*pow(prod,-1,prime)%prime)
            prod*=prime
        row.append(rr(x))
    q.append(row)
print('primes:',[p for p,_ in res])
print('HEURISTIC CRT rational reconstruction:',q)
if all(v is not None for row in q for v in row):
    H=[[Fraction(v) for v in row] for row in q]
    det=H[0][0]*H[1][1]-H[0][1]*H[1][0]
    print('reconstructed determinant:',det,'positive definite:',H[0][0]>0 and det>0)
(out/f'rational_obstruction_guess_{len(res)}primes.json').write_text(json.dumps(q,indent=2)+'\n')
