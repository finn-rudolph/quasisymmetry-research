"""Diagnose D2 profile-pivot branch; all substitutions have stated units."""
import json,gzip,pathlib,time,math,argparse
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpz_mod_mpoly_ctx,fmpz_mod_mpoly,nmod_poly
ap=argparse.ArgumentParser();ap.add_argument('--exact',action='store_true');args=ap.parse_args();b=pathlib.Path('swarm/X30/runs');d=json.load(gzip.open(b/'cert_exception2_minor_012.json.gz','rt'));C=fmpq_mpoly_ctx.get(['K','p','y','x'],ordering='lex');K,p,y,x=C.gens();F=fmpq_mpoly(d['F'],C);H=fmpq_mpoly(d['H'],C);start=time.time()
def coeff(f,iv,k):
 out={}
 for m,c in zip(f.monoms(),f.coeffs()):
  if m[iv]==k:m=list(map(int,m));m[iv]=0;out[tuple(m)]=c
 return C.from_dict(out)
def clean(f):
 powers=[]
 for unit in [x,y,y-1]:
  k=0
  while f:
   z,r=divmod(f,unit)
   if r:break
   f=z;k+=1
  powers.append(k)
 den=math.lcm(*(int(c.denominator) for c in f.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()))
 if f.coeffs()[0]<0:content=-content
 return f*(C.constant(den)/C.constant(content)),powers
def subst(f,num,den):
 degree=int(f.degrees()[1]);return sum((coeff(f,1,k)*num**k*den**(degree-k) for k in range(degree+1)),C.constant(0))
a=coeff(H,0,1);bb=coeff(H,0,0);a1=coeff(a,1,1);a0=coeff(a,1,0);assert a==a1*p+a0
assert clean(a1)[0].is_one();Fa,uf=clean(subst(F,-a0,a1));Ba,ub=clean(subst(bb,-a0,a1));print('a1',a1,'F_atpivot',Fa.degrees(),len(Fa),'B_atpivot',Ba.degrees(),len(Ba),flush=True)
out={'H_K_coefficient':str(a),'a1':str(a1),'a0':str(a0),'F_atpivot':str(Fa),'B_atpivot':str(Ba),'removed_F':uf,'removed_B':ub,'guard':'x*y*(y-1)!=0'}
M=fmpz_mod_mpoly_ctx.get(['K','p','y','x'],32003,ordering='lex');fm=fmpz_mod_mpoly(str(Fa),M);bm=fmpz_mod_mpoly(str(Ba),M);r=fm.resultant(bm,'y');val=min(int(m[3]) for m in r.monoms());r=r//M.gens()[3]**val;out['mod_projection']=str(r);print('PIVOT_PROJECTION_MOD_DEGREE',r.degrees(),'valuation',val,flush=True)
rec=json.load((b/'cert_exception2_mod_resultant_012_245_p32003.json').open());common=fmpz_mod_mpoly(rec['common_gcd'],M);g=common.gcd(r);print('GCD_WITH_PROJECTION',g.degrees(),'COMMON_DEGREE',common.degrees(),flush=True)
coeffs=[0]*(int(common.degrees()[3])+1)
for m,c in zip(common.monoms(),common.coeffs()):coeffs[int(m[3])]=int(c)
factor=nmod_poly(coeffs,32003).factor();print('COMMON_FACTOR_DEGREES',[(f.degree(),e,str(f) if f.degree()<=3 else 'omitted') for f,e in factor[1]],flush=True);out['common_factor_degrees']=[(f.degree(),e) for f,e in factor[1]]
if args.exact:
 rq=Fa.resultant(Ba,'y');rq,units=clean(rq);print('EXACT_PIVOT_PROJECTION',rq.degrees(),len(rq),flush=True);out['exact_projection']=str(rq);out['exact_projection_removed']=units
 fac=rq.factor();out['exact_projection_factors']=[(str(f),e) for f,e in fac[1]];print('EXACT_FACTOR_DEGREES',[(f.degrees(),e,str(f) if len(f)<5 else 'omitted') for f,e in fac[1]],flush=True)
(b/'cert_exception2_pivot.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('SECONDS',time.time()-start,flush=True)
