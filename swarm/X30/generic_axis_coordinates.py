"""Use transform and sigma first amplitude instead of x,w.

x=n^2, w=y-1+s/n, h=H/n, p=v/y^2. The map is a two-fold cover on
n*y!=0 and preserves complex nonemptiness and the physical real x>0 set.
Only n,y monomials are removed. No solver conclusion is asserted.
"""
import gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
start=time.time();d=json.loads(gzip.decompress(Path('swarm/X30/runs/generic_h.json.gz').read_bytes()))
old=fmpq_mpoly_ctx.get(tuple(d['variables']),ordering='degrevlex')
names=('sat','H','v','s','n','y');ctx=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
sat,H,v,s,n,y=ctx.gens();wnum=n*(y-1)+s
rows=[];records=[]
for i,txt in enumerate(d['equations'][:-1]):
 f=fmpq_mpoly(txt,old);mon=f.to_dict()
 nd=int(max(0,max(m[3]+m[1]-2*m[4] for m in mon)))
 yd=int(max(0,max(2*m[2]-m[5] for m in mon)))
 wp=[wnum**k for k in range(int(max(m[3] for m in mon))+1)]
 g=ctx.constant(0)
 for m,c in mon.items():
  assert m[0]==0
  powers=(0,m[1],m[2],0,nd+2*m[4]-m[3]-m[1],yd+m[5]-2*m[2])
  g+=ctx.from_dict({powers:c})*wp[m[3]]
 assert g
 nm=int(min(m[4] for m in g.to_dict()));ym=int(min(m[5] for m in g.to_dict()))
 g/=n**nm*y**ym
 den=math.lcm(*(int(c.q) for c in g.coeffs()));g*=den
 content=math.gcd(*(abs(int(c.p)) for c in g.coeffs()));g/=content
 rows.append(str(g));records.append({'row':i,'source_terms':len(f),'terms':len(g),'degree':int(g.total_degree()),
  'clear_n':nd,'clear_y':yd,'remove_n':nm,'remove_y':ym,'rational_multiplier':str(den)+'/'+str(content)})
 print(records[-1],flush=True)
Z=n*n*(y-1)*(y+2)-2*n*s*(y-1)-y
guard=n*y*s*(n*y-s)*(n*(y-1)-s)*Z
rows.append(str(sat*guard-1))
base='swarm/X30/runs/generic_axis';text=','.join(names)+'\n0\n'+',\n'.join(rows)+'\n';assert len(text)<1900000
Path(base+'.ms').write_text(text)
Path(base+'.json').write_text(json.dumps({'source':'generic_h.json.gz','variables':names,'rows':records,
 'substitution':{'x':'n^2','w':'y-1+s/n','h':'H/n','p':'v/y^2'},'guard':str(guard),
 'seconds':time.time()-start,'evidence':'exact algebraic covering; no solve asserted'},indent=2))
print('COMPLETE bytes',len(text),'seconds',time.time()-start)
