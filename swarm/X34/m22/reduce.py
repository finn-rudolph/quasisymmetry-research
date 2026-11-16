"""Guard-free polynomial parametrisation of M22's first compatibility row.
Only writes below swarm/X34/m22. The source Singular file is read as data.
"""
import sys,re,json,time,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
SOURCE=Path('swarm/M22/runs/certb_1s1s1s1sm1_L9.sing')
OUT=Path('swarm/X34/m22')
s=SOURCE.read_text(); names=s.split('(')[1].split(')')[0].split(',')
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
raw=s.split('ideal I=',1)[1].split(';',1)[0].split(',')
es=[fmpq_mpoly(q.replace('(','').replace(')','').strip().replace('+-','-'),C) for q in raw]
u,v,w,kv,a,b,k5,k6,k7=C.gens()
assert es[0]==4*((2*u-3)*v+(12*u+3)*w)
# v stands for new t after composition; old v=(12u+3)t,w=(3-2u)t.
sub=list(C.gens());sub[1]=(12*u+3)*v;sub[2]=(3-2*u)*v
ps=[f.compose(*sub) for f in es]
assert not ps[0]
ps=[f for f in ps if f]
# exact rational row space reduction, canonical monomial order
sys.path.insert(0,'swarm/X13')
from model import span_reduce,constant_eliminate
ps=span_reduce(ps,C)
print('AFTER PARAM',len(ps),'eq,',sum(len(f) for f in ps),'terms, maxdegree',max(f.total_degree() for f in ps),flush=True)
for i,f in enumerate(ps):
 if len(f)<25:print(i, str(f),flush=True)
ps,x,n=constant_eliminate(ps,list(C.gens()),C,protected=[0,1])
print('AFTER CONST',len(ps),'eq,',sum(len(f) for f in ps),'terms, substitutions',n,flush=True)
used=sorted({j for f in ps for j,e in enumerate(f.degrees()) if e})
d=dict(source=str(SOURCE),source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),variables=names,equations=[str(f) for f in ps],substitutions=[str(f) for f in x],active=[names[j] for j in used],parameter_map={'old_k3v1':'(12*k3v0+3)*k3v1','old_k3v3':'(3-2*k3v0)*k3v1'},guard='k3v1 != 0 for non-Killing branch',prime=0)
(OUT/'reduced.json').write_text(json.dumps(d,indent=2))
print('ACTIVE',d['active'])
