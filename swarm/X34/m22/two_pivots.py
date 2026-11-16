"""Two polynomial-unimodular pivots, then nonzero-alpha normalization."""
from pathlib import Path
import re,sys,json,hashlib,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly
S=Path('swarm/M22/runs/certb_1s1s1s1sm1_L9.sing');s=S.read_text()
names=s.split('(')[1].split(')')[0].split(',');C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
es=[fmpq_mpoly(q.replace('(','').replace(')','').strip().replace('+-','-'),C) for q in s.split('ideal I=',1)[1].split(';',1)[0].split(',')]
u,t,w,k,a,b,k5,k6,k7=C.gens()
A=2*u-3;B=12*u+3
assert es[0]==4*(A*t+B*w)
sub=list(C.gens());sub[1]=B*t;sub[2]=-A*t
ps=[f.compose(*sub) for f in es]
f=ps[2];A=12*u+3;B=-4*u-15
R=f-A*a-B*b
assert not R.degrees()[4] and not R.degrees()[5]
assert A+3*B==-42
sub2=list(C.gens());sub2[4]=R/42+B*b;sub2[5]=R/14-A*b
ps=[f.compose(*sub2) for f in ps]
assert not ps[2]
# b is q. On t !=0 set q=t*b, retaining a polynomial normalized quotient.
sub3=list(C.gens());sub3[5]=t*b
ps=[f.compose(*sub3) for f in ps]
ps=[f for f in ps if f]
assert all(min(m[1] for m in f.monoms())>=1 for f in ps)
ps=[f/t for f in ps]
sys.path.insert(0,'swarm/X13')
from model import span_reduce,constant_eliminate
from exact_reduce import eliminate
ps=span_reduce(ps,C)
print('QUOTIENT',len(ps),'eq',sum(len(f) for f in ps),'terms',flush=True)
for i,f in enumerate(ps):
 if len(f)<45:print(i,str(f),flush=True)
basis=list(ps);ps,x,trace=eliminate(ps,C);n=len(trace)
print('AFTER_CONST',len(ps),'eq',sum(len(f) for f in ps),'terms','subs',n,flush=True)
active=sorted({j for f in ps for j,e in enumerate(f.degrees()) if e})
d=dict(source=str(S),source_sha256=hashlib.sha256(S.read_bytes()).hexdigest(),variables=names,active=[names[j] for j in active],equations=[str(f) for f in ps],prime=0,substitutions=[str(f) for f in x],guard='new k3v1 != 0',basis=[str(f) for f in basis],elimination_trace=trace,transforms=[[str(f) for f in sub],[str(f) for f in sub2],[str(f) for f in sub3]])
Path('swarm/X34/m22/two_pivots.json').write_text(json.dumps(d,indent=2))
print('ACTIVE',d['active'],flush=True)
# Do not run a solver: export a small standalone exact or modular ideal.
vs=[names[j] for j in active][::-1]
Path('swarm/X34/m22/two_pivots.sing').write_text('ring r=0,('+','.join(vs)+'),dp;\nideal I='+',\n'.join(map(str,ps))+';\noption(redSB);ideal G=std(I);G;quit;\n')
