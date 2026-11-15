"""One-geometry-variable generic chart and exact pressure pseudo-reduction."""
import json,time,math,gzip
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly
from guarded_algebra import Algebra
start=time.time();base='swarm/X30/runs/generic_h'
d=json.loads(Path('swarm/X30/runs/normalized_mode2_generic.json').read_text())
loc={v:s.Symbol(v) for v in d['variables']};K2,T=loc['K2'],loc['T']
guards=['x','y','-w+2*y-1','-w+2*y-2','-w+y-1','x*(y-1)*(3*y-2*w)-y']
A=Algebra(['h','p','w','x','y'],guards);h,p,w,x,y=[A.poly(z) for z in A.symbols]
F=A.poly(s.sympify(d['equations'][0].replace('^','**'),locals=loc))
rows=[]
for txt in d['equations'][1:7]:
 f=s.Poly(s.sympify(txt.replace('^','**'),locals=loc),K2,T)
 assert f.total_degree()<=1
 rows.append([A.poly(f.coeff_monomial(m)) for m in (K2,T,s.S.One)])
a0,b0,c0=rows[0];L=a0+w*b0
assert L==96*A.guards[2]*A.guards[5]
def clean(f):
 for g in A.guards:
  while f:
   q,r=divmod(f,g)
   if r:break
   f=q
 if not f:return f
 lc=math.lcm(*(int(c.q) for c in f.coeffs()));f*=lc
 co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
 return f/co
def degree(f):return max((m[1] for m in f.to_dict()),default=-1)
def coeff(f,n):
 out=A.ctx.constant(0)
 for m,c in f.to_dict().items():
  if m[1]!=n:continue
  mon=A.ctx.constant(c)
  for k,e in enumerate(m):
   if k!=1 and e:mon*=A.poly(A.symbols[k])**e
  out+=mon
 return out
fd=degree(F);lc=coeff(F,fd)
lc_expr=s.sympify(str(lc).replace('^','**'),locals=dict(zip(A.names,A.symbols)))
print('F pressure degree',fd,'leading coefficient',s.factor(lc_expr),flush=True)
unit=True
try:A.denominator(lc_expr)
except ValueError:unit=False
print('pressure leading coefficient unit on chart',unit,flush=True)
eqs=[clean(F)];records=[]
for i,(aa,bb,cc) in enumerate(rows[1:],1):
 aa=aa+w*bb
 original=clean((L*bb-aa*b0)*h+L*cc-aa*c0)
 r=original;q=A.ctx.constant(0);k=0
 if unit:
  while degree(r)>=fd:
   dd=degree(r);c=coeff(r,dd)
   r=lc*r-c*p**(dd-fd)*F
   q=lc*q+c*p**(dd-fd);k+=1
  assert lc**k*original==q*F+r
 reduced=clean(r);eqs.append(reduced)
 records.append({'row':i,'pressure_pseudopower':k,'original_terms':len(original),'terms':len(reduced)})
 print('row',i,'terms',len(original),'->',len(reduced),'pdegree',degree(reduced),'seconds',time.time()-start,flush=True)
names=['sat']+list(A.names)
texts=[str(f) for f in eqs]
guard=s.expand(s.Symbol('sat')*s.prod(s.sympify(g) for g in guards)-1)
texts.append(str(guard).replace('**','^'))
ms=','.join(names)+'\n0\n'+',\n'.join(texts)+'\n';assert len(ms)<1900000
Path(base+'.ms').write_text(ms)
record={'variables':names,'guard_factors':guards,'pivot':'A0+w*B0=96*(2*y-1-w)*Z',
 'reconstruction':'h=T-w*K2; K2=-(B0*h+C0)/(96*(2*y-1-w)*Z)',
 'pressure_leading_coefficient':str(lc_expr),'leading_unit':unit,'rows':records,'equations':texts}
blob=gzip.compress(json.dumps(record,indent=2).encode(),mtime=0);assert len(blob)<1900000
Path(base+'.json.gz').write_bytes(blob)
print('COMPLETE 7 equations6variables bytes',len(ms),'seconds',time.time()-start,flush=True)
