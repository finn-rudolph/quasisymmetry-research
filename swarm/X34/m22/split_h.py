"""Split the polynomial pivot H=k3v0-13/4; exact necessary ideals."""
import json,sys,math
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
sys.path.insert(0,'swarm/X13')
from model import constant_eliminate,span_reduce
from exact_reduce import eliminate
D=json.loads(Path('swarm/X34/m22/two_pivots.json').read_text());names=D['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');es=[fmpq_mpoly(e,C) for e in D['equations']];u=C.gen(0);H=4*u-13

def prim(f):
 if not f:return f
 cs=list(f.to_dict().values());den=math.lcm(*(int(c.denominator) for c in cs));g=math.gcd(*(int(c.numerator)*(den//int(c.denominator)) for c in cs));return f*fmpq(den,g)

def strip(f):
 while f:
  q,r=divmod(f,H)
  if r:break
  f=q
 return prim(f)

def save(tag,fs,steps):
 fs=[prim(f) for f in fs if f]; fs=span_reduce(fs,C);basis=list(fs);fs,x,trace=eliminate(fs,C);n=len(trace);fs=[prim(f) for f in fs if f]
 active=sorted({j for f in fs for j,d in enumerate(f.degrees()) if d});vs=[names[j] for j in active][::-1]
 data=dict(variables=names,active=[names[j] for j in active],equations=[str(f) for f in fs],prime=0,steps=steps,substitutions=[str(f) for f in x],branch=tag,basis=[str(f) for f in basis],elimination_trace=trace)
 Path(f'swarm/X34/m22/{tag}.json').write_text(json.dumps(data,indent=2))
 Path(f'swarm/X34/m22/{tag}.sing').write_text('ring r=0,('+','.join(vs)+'),dp;\nideal I='+',\n'.join(map(str,fs))+';\noption(redSB);ideal G=std(I);G;quit;\n')
 print(tag,'equations',len(fs),'active',data['active'],'terms',sum(len(f) for f in fs),'degrees',[int(f.total_degree()) for f in fs],flush=True)
 for i,f in enumerate(fs):
  if len(f)<18:print(i,str(f),flush=True)

sub=list(C.gens());sub[0]=C.constant(fmpq(13,4));save('h_zero',[f.compose(*sub) for f in es],[])
fs=list(es);steps=[]
for j in [7,6]:
 candidates=[]
 for i,f in enumerate(fs):
  if f.degrees()[j]!=1:continue
  P=f.derivative(j);q,r=divmod(P,H)
  if not r and q.is_constant() and q:
   candidates.append((len(f),i,P))
 assert candidates,(j,'no pivot')
 _,i,P=min(candidates);f=fs.pop(i);R=f-P*C.gen(j);steps.append(dict(variable=names[j],pivot=str(P),remainder=str(R)))
 print('ELIM',names[j],'pivot',P,'rhs_terms',len(R),flush=True)
 out=[]
 for f in fs:
  dj=f.degrees()[j]
  if dj<=0:out.append(strip(f));continue
  parts={}
  for mon,c in f.to_dict().items():
   m=list(mon);d=m[j];m[j]=0;parts.setdefault(d,{})[tuple(m)]=c
  g=sum((C.from_dict(vals)*(-R)**d*P**(dj-d) for d,vals in parts.items()),C.constant(0));out.append(strip(g))
 fs=out
save('h_nonzero',fs,steps)
