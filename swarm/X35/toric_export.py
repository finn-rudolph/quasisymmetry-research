"""Guard-preserving Laurent reparametrization with independent inverse audit.
Run only through swarm/sw run X35. No solver claim is made.
"""
import gzip,hashlib,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();out=Path('swarm/X35');source=Path('swarm/X30/runs/generic_h.json.gz');d=json.load(gzip.open(source,'rt'))
O=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex');C=fmpq_mpoly_ctx.get(('H','P','W','X','Y'),ordering='lex');H,P,W,X,Y=C.gens()
new=[];records=[]
for i,txt in enumerate(d['equations'][:-1]):
 f=fmpq_mpoly(txt,O);dd=f.to_dict();clear=max(m[0]+2*m[1]+m[3] for m in dd)
 nd={(m[0],m[1],m[2],clear-m[0]-2*m[1]-m[3],m[4]-2*m[1]):c for m,c in dd.items()}
 assert len(nd)==len(dd) and all(min(m)>=0 for m in nd)
 z=C.from_dict(nd)
 # Independent inverse monomial map: H=h/x, P=p*y^2/x^2, X=1/x.
 restored=O.from_dict({(m[0],m[1],m[2],clear-m[0]-2*m[1]-m[3],m[4]+2*m[1]):c for m,c in z.to_dict().items()})
 assert restored==f
 new.append(z);rec={'row':i,'multiply_X':int(clear),'terms':len(z),'old_degree':int(f.total_degree()),'new_degree':int(z.total_degree()),'degrees':list(map(int,z.degrees()))};records.append(rec);print('ROW',rec,flush=True)
D1=2*Y-1-W;D2=2*Y-2-W;D3=Y-1-W;Z=(Y-1)*(3*Y-2*W)-X*Y;E=Y-1-3*W
guards=[X,Y,D1,D2,D3,Z]
g=C.constant(1)
for gg in guards:g*=gg
F=new[0];lc=C.from_dict({(0,0,m[2],m[3],m[4]):c for m,c in F.to_dict().items() if m[1]==3});assert lc==48*E*D3**2
S=fmpq_mpoly_ctx.get(('sat','H','P','W','X','Y'),ordering='lex');sat=S.gens()[0]
eqs=[str(v) for v in new]+[str(sat*fmpq_mpoly(str(g),S)-1)]
record={'variables':['sat','H','P','W','X','Y'],'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'substitution':{'x':'1/X','h':'H/X','p':'P/(X^2*Y^2)','w':'W','y':'Y'},'inverse':{'X':'1/x','H':'h/x','P':'p*y^2/x^2','W':'w','Y':'y'},'rows':records,'guard_factors':list(map(str,guards)),'E':str(E),'leading_pressure_coefficient':str(lc),'equations':eqs,'inverse_verified':True,'evidence':'Exact reversible polynomial/Laurent identities, no ideal decision'}
blob=gzip.compress(json.dumps(record).encode(),mtime=0);assert len(blob)<1900000;(out/'toric_generic.json.gz').write_bytes(blob)
for prime in [0,32003,65521]:
 texts=[]
 for txt in eqs:
  z=fmpq_mpoly(txt,S)
  if prime:
   zz=S.from_dict({m:int(c.p)*pow(int(c.q),-1,prime)%prime for m,c in z.to_dict().items()});assert all(0<=int(c)<prime for c in zz.coeffs());z=zz
  texts.append(str(z))
 text=','.join(record['variables'])+'\n'+str(prime)+'\n'+',\n'.join(texts)+'\n';assert len(text)<1900000
 (out/('toric_generic_Q.ms' if not prime else 'toric_generic_p'+str(prime)+'.ms')).write_text(text)
print('EXACT_INVERSE_PASS',time.time()-start,flush=True)
