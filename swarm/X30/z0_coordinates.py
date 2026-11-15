"""Invertible Z0 reparameterization a=x*(y-1), q=p*y^2.

All divisions use existing guards. This aims to reduce clearing artifacts
around y=1; it does not infer emptiness from an algebraic reparameterization.
"""
import json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
start=time.time();d=json.loads(Path('swarm/X30/runs/scope_z0_system.json').read_text())
old=fmpq_mpoly_ctx.get(('K2','T','p','y','x'),ordering='lex')
names=('sat','K2','T','q','y','a');C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
sat,K2,T,q,y,a=C.gens();guards=[a,y,y-1,a*(y-2)+y,a*(y-4)+y,-a*(y+2)+y]
rows=[];records=[]
for i,txt in enumerate(d['equations'][:-1]):
 f=fmpq_mpoly(txt,old);mon=f.to_dict();dx=int(max(m[4] for m in mon));dp=int(max(m[2] for m in mon))
 yp=[(y-1)**k for k in range(dx+1)];g=C.constant(0)
 for m,c in mon.items():g+=C.from_dict({(0,m[0],m[1],m[2],m[3]+2*(dp-m[2]),m[4]):c})*yp[dx-m[4]]
 removed=[]
 for u in guards:
  k=0
  while g:
   b,r=divmod(g,u)
   if r:break
   g=b;k+=1
  removed.append(k)
 assert g
 den=math.lcm(*(int(c.q) for c in g.coeffs()));g*=den
 content=math.gcd(*(abs(int(c.p)) for c in g.coeffs()));g/=content
 rows.append(str(g));records.append({'row':i,'clear_y1':dx,'clear_y':2*dp,'removed_guard_powers':removed,
 'rational_multiplier':str(den)+'/'+str(content),'terms':len(g),'degree':int(g.total_degree())})
 print(records[-1],flush=True)
guard=C.constant(1)
for g in guards:guard*=g
rows.append(str(sat*guard-1));base='swarm/X30/runs/z0_coordinates'
text=','.join(names)+'\n0\n'+',\n'.join(rows)+'\n';assert len(text)<1900000
Path(base+'.ms').write_text(text)
Path(base+'.json').write_text(json.dumps({'source':'scope_z0_system.json','variables':names,'substitution':{'x':'a/(y-1)','p':'q/y^2'},
 'guards':list(map(str,guards)),'rows':records,'seconds':time.time()-start,'evidence':'exact invertible substitution, no zero-set assertion'},indent=2))
print('COMPLETE bytes',len(text),'seconds',time.time()-start)
