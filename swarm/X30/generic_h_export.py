"""One-geometry-variable generic chart and exact pressure pseudo-reduction."""
import json,time,math,gzip
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly,fmpq_mpoly_ctx
from guarded_algebra import Algebra
start=time.time();base='swarm/X30/runs/generic_h'
d=json.loads(Path('swarm/X30/runs/normalized_mode2_generic.json').read_text())
loc={v:s.Symbol(v) for v in d['variables']};K2,T=loc['K2'],loc['T']
guards=['x','y','-w+2*y-1','-w+2*y-2','-w+y-1','x*(y-1)*(3*y-2*w)-y']
A=Algebra(['h','p','w','x','y'],guards);h,p,w,x,y=[A.poly(z) for z in A.symbols]
original_ctx=fmpq_mpoly_ctx.get(('K2','T','p','w','x','y'),ordering='degrevlex')
def coefficients(txt):
 f=fmpq_mpoly(txt,original_ctx);parts=[{}, {}, {}]
 for m,c in f.to_dict().items():
  assert m[0]+m[1]<=1
  i=0 if m[0] else (1 if m[1] else 2)
  mon=(0,)+m[2:];parts[i][mon]=parts[i].get(mon,0)+c
 return [A.ctx.from_dict(part) for part in parts]
F=coefficients(d['equations'][0])[2]
rows=[]
for txt in d['equations'][1:7]:
 rows.append(coefficients(txt))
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
def degree(f):return int(max((m[1] for m in f.to_dict()),default=-1))
def coeff(f,n):
 return A.ctx.from_dict({(m[0],0)+m[2:]:c for m,c in f.to_dict().items() if m[1]==n})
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
