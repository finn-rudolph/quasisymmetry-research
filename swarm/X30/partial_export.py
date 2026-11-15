"""Retain high profiles to avoid the degree growth of full elimination.

Exact necessary system; divisions only by the stated first-block pivots.
All original rows are evaluated, including the rows eliminated identically.
"""
import argparse,gzip,json,pickle,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra,Rational
ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,choices=[2,3],default=3);a=ap.parse_args();start=time.time()
source=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
branch=pickle.load(gzip.open('swarm/X30/runs/normalized_mode2_branch_stage%d.pkl.gz'%a.stage,'rb'))
sub={str(k):v for k,v in branch['sub'].items()}
names=[v for v in source['variables'] if v!='sat' and v not in sub]
guards=['x','y','2*y-1-w']+(['2*y-2-w'] if a.stage==3 else [])
A=Algebra(names,guards);env={v:A.from_expr(sub[v]) if v in sub else A.from_expr(s.Symbol(v)) for v in source['variables'] if v!='sat'}
power={};out=[];records=[]
for i,rec in enumerate(source['equations']):
 terms=[];den=[0]*len(guards)
 for coeff,mon in rec['terms']:
  term=A.constant(coeff)
  for v,e in zip(source['variables'],mon):
   if not e:continue
   if (v,e) not in power:power[v,e]=env[v]**e
   term=term*power[v,e]
  terms.append(term);den=[max(d,e) for d,e in zip(den,term.den)]
 num=A.ctx.constant(0)
 for t in terms:
  p=t.num
  for j,(e,f) in enumerate(zip(den,t.den)):
   if e>f:p*=A.power(j,e-f)
  num+=p
 r=Rational(A,num,den).normalize();p=r.integer_numerator()
 if rec['order']<=a.stage and rec['key'][3]!=2:assert not p,(i,'eliminated row nonzero')
 if p:out.append(str(p))
 records.append({'source_row':i,'order':rec['order'],'key':rec['key'],'terms':len(p),'denominator_exponents':r.den,
                 'degree':int(p.total_degree()) if p else None})
 print(records[-1],flush=True)
out.append(str(s.expand(s.Symbol('sat')*s.prod(s.sympify(g) for g in guards)-1)).replace('**','^'))
text=','.join(['sat']+names)+'\n0\n'+',\n'.join(out)+'\n';assert len(text)<1900000
base='swarm/X30/runs/partial_stage%d'%a.stage
Path(base+'.ms').write_text(text)
Path(base+'.json').write_text(json.dumps({'source':'scope_eta_mode2_e2.json','stage':a.stage,'variables':['sat']+names,
 'guards':guards,'records':records,'seconds':time.time()-start},indent=2))
print('COMPLETE',len(out),'equations',len(names)+1,'variables','bytes',len(text),'seconds',time.time()-start)
