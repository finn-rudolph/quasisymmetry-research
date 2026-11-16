"""Independent exact audit of toric source inputs; imports no producer.
Run only via swarm/sw run X35. Reads original and new .ms coefficient lists.
"""
import hashlib,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();root=Path('swarm/X35');oldpath=Path('swarm/X30/runs/generic_h.ms');newpath=root/'toric_generic_Q.ms'
def read(path):
 lines=path.read_text().splitlines();return lines[0].split(','),int(lines[1]),[z.strip() for z in '\n'.join(lines[2:]).strip().rstrip(',').split(',')]
on,oc,ot=read(oldpath);nn,nc,nt=read(newpath);assert oc==nc==0 and on==['sat','h','p','w','x','y'] and nn==['sat','H','P','W','X','Y']
O=fmpq_mpoly_ctx.get(on,ordering='lex');N=fmpq_mpoly_ctx.get(nn,ordering='lex');S,h,p,w,x,y=O.gens();T,H,P,W,X,Y=N.gens()
old=[fmpq_mpoly(z,O) for z in ot];new=[fmpq_mpoly(z,N) for z in nt];assert len(old)==len(new)==7
# Map each new monomial by the exact inverse, allowing Laurent exponents.
# New T = old S*x^3, H=h/x, P=p*y^2/x^2, X=1/x.
def inverse(f):
 ans={}
 for m,c in f.to_dict().items():
  e=(m[0],m[1],m[2],m[3],3*m[0]-m[1]-2*m[2]-m[4],2*m[2]+m[5]);ans[e]=ans.get(e,0)+c
 return {m:c for m,c in ans.items() if c}
scales=[6,6,6,8,8,9];checks=[]
for i,k in enumerate(scales):
 dd=inverse(new[i]);restored={m[:4]+(m[4]+k,m[5]):c for m,c in dd.items()};assert all(min(m)>=0 for m in restored);assert O.from_dict(restored)==old[i]
 checks.append({'row':i,'inverse_multiplier_x':k,'old_degree':int(old[i].total_degree()),'new_degree':int(new[i].total_degree()),'terms':len(new[i])})
# Saturation identities compare in the Laurent coefficient ring without division.
assert inverse(new[-1])==old[-1].to_dict()
# Also check guard identity G=X^3*g_old and the full source leading coefficient.
G=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)*((Y-1)*(3*Y-2*W)-X*Y)
assert new[-1]==T*G-1
lc=N.from_dict({m[:2]+(0,)+m[3:]:c for m,c in new[0].to_dict().items() if m[2]==3});assert lc==48*(Y-1-3*W)*(Y-1-W)**2
prime_checks=[]
for prime in [32003,65521]:
 path=root/('toric_generic_p'+str(prime)+'.ms');pn,pc,pt=read(path);assert pn==nn and pc==prime and len(pt)==7
 for q,txt in zip(new,pt):
  r=fmpq_mpoly(txt,N);expect={m:int(c.p)*pow(int(c.q),-1,prime)%prime for m,c in q.to_dict().items()};expect={m:c for m,c in expect.items() if c};assert r.to_dict()==expect;assert all(0<=int(c)<prime for c in r.coeffs())
 prime_checks.append({'prime':prime,'rows':7,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
rec={'verified':True,'original_sha256':hashlib.sha256(oldpath.read_bytes()).hexdigest(),'new_sha256':hashlib.sha256(newpath.read_bytes()).hexdigest(),'rows':checks,'saturation_inverse_exact':True,'pressure_lc_exact':True,'modular_input_checks':prime_checks,'seconds':time.time()-start,'evidence':'exact rational bijective Laurent identities, including saturation; no unit-ideal conclusion'}
(root/'toric_audit.json').write_text(json.dumps(rec,indent=2)+'\n');print('TORIC_EXACT_INVERSE_AND_SATURATION_PASS',rec['seconds'],flush=True)
