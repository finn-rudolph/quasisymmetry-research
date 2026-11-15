"""Exact x=8/3 boundary certificate for the lower all-eta exception."""
import json,gzip,pathlib,math
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq,nmod_poly
b=pathlib.Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['q','y','x'],ordering='lex');q,y,x=C.gens();pairs=['012','013','014','023'];F=[fmpq_mpoly(json.load(gzip.open(b/('cert_exception1_minor_'+p+'.json.gz'),'rt'))['resultant'],C) for p in pairs];x0=fmpq(8,3);out={'x0':'8/3','pairs':pairs,'at_x0_y0':[]}
def atx(f):
 terms={}
 for m,c in zip(f.monoms(),f.coeffs()):
  key=(0,int(m[1]),0);terms[key]=terms.get(key,0)+c*x0**int(m[2])
 return C.from_dict(terms)
special=[atx(f) for f in F]
for f in special:
 value=sum(c for m,c in zip(f.monoms(),f.coeffs()) if m[1]==0);assert value==0;out['at_x0_y0'].append(str(value))
polys=[]
for f in special[:2]:
 h,r=divmod(f,y);assert not r;den=1
 for c in h.coeffs():den=math.lcm(den,int(c.denominator))
 nums=[int(c*den) for c in h.coeffs()];content=math.gcd(*nums);h=h*fmpq(den,content);assert all(c.denominator==1 for c in h.coeffs());degree=int(h.degrees()[1]);coeff=[0]*(degree+1)
 for m,c in zip(h.monoms(),h.coeffs()):coeff[int(m[1])]=int(c)
 polys.append(coeff)
p=32003;A,B=[nmod_poly([c%p for c in coeff],p) for coeff in polys];assert A.degree()==len(polys[0])-1 and B.degree()==len(polys[1])-1;g,u,v=A.xgcd(B);assert g==1 and u*A+v*B==1
out.update(primitive_special_quotients_ascending=polys,prime=p,special_degrees=[A.degree(),B.degree()],bezout_ascending=[list(map(int,u.coeffs())),list(map(int,v.coeffs()))],verified=True);(b/'cert_exception1_boundary.json').write_text(json.dumps(out,indent=2));print('PASS exact common Q resultant root x=8/3; its only common finite y-root is y=0, excluded by guard; degrees',out['special_degrees'])
