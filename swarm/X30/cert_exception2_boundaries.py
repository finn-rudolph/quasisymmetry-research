"""Exact boundary diagnostics for the remaining projection factors."""
import json,gzip,pathlib,functools
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly,fmpq
b=pathlib.Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');x,y=C.gens();tags=['012','013','014','023','pair012_013'];Fs=[fmpq_mpoly(json.load(gzip.open(b/('cert_exception2_clean_'+s+'.json.gz'),'rt'))['resultant'],C) for s in tags]
def coeff(f,k):return C.from_dict({(int(m[0]),0):c for m,c in zip(f.monoms(),f.coeffs()) if m[1]==k})
def spec(f,a):return sum((coeff(f,j)*a**j for j in range(int(f.degrees()[1])+1)),C.constant(0))
out={}
for name,Gs in [('y0',[coeff(f,0) for f in Fs]),('y1',[spec(f,1) for f in Fs]),('infinity',[coeff(f,int(f.degrees()[1])) for f in Fs])]:
 g=functools.reduce(lambda a,b:a.gcd(b),Gs);fac=g.factor();out[name]={'gcd':str(g),'factors':[(str(q),e) for q,e in fac[1]]};print(name,'gcd',g,flush=True)
rec=json.load((b/'cert_exception2_mod_resultant_012_pair012_013_p32003.json').open());g=fmpq_mpoly(rec['common_gcd'],C);cs=[0]*(int(g.degrees()[0])+1)
for m,c in zip(g.monoms(),g.coeffs()):cs[int(m[0])]=int(c)
print('MOD_GCD_FACTORS',[(str(q),e) for q,e in nmod_poly(cs,32003).factor()[1]],flush=True);out['mod_common']=rec['common_gcd'];(b/'cert_exception2_boundaries.json').write_text(json.dumps(out,indent=2))
values=[]
for f in Fs:
 terms={}
 for m,c in zip(f.monoms(),f.coeffs()):key=(0,int(m[1]));terms[key]=terms.get(key,0)+c*fmpq(8,3)**int(m[0])
 z=C.from_dict(terms);values.append(z);v=coeff(f,0);k=0
 while v:
  q,r=divmod(v,3*x-8)
  if r:break
  v=q;k+=1
 print('AT8/3',int(z.degrees()[1]),'valuation',min(int(m[1]) for m in z.monoms()),'y0multiplicity',k,flush=True)
g=functools.reduce(lambda a,b:a.gcd(b),values);print('AT8/3 COMMON',g,flush=True);out['at_8_3_common']=str(g);(b/'cert_exception2_boundaries.json').write_text(json.dumps(out,indent=2))
