"""Inspect exact leading-coefficient boundary artifacts of projected Z0 rows."""
import gzip,json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
b=Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['y','a'],ordering='lex'); y,a=C.gens();tags=['012','013','014','023','015'];common=None;out={};polys=[]
for tag in tags:
    d=json.load(gzip.open(b/('resume_z0cert_scaled_'+tag+'.json.gz'),'rt'));f=fmpq_mpoly(d['resultant'],C);degree=int(f.degrees()[1]);lc=C.from_dict({(int(m[0]),0):c for m,c in zip(f.monoms(),f.coeffs()) if m[1]==degree})
    common=lc if common is None else common.gcd(lc);out[tag]={'leading':str(lc),'factorization':str(lc.factor())};polys.append(lc)
out['common']=str(common);out['common_factorization']=str(common.factor());print('COMMON_LEADING',out['common_factorization'],flush=True)
for tag,lc in zip(tags,polys):print(tag,'FACTOR',str(lc.factor()),flush=True)
d=json.load(open(b/'cert_z0_projected_gcd_with_015.json'));old=fmpq_mpoly(d['remaining'].replace('y','y'),C);prime=32003
def mod(f):
    cs=[0]*(int(f.degrees()[0])+1)
    for m,c in zip(f.monoms(),f.coeffs()):assert m[1]==0;cs[int(m[0])]=int(c.numerator)%prime*pow(int(c.denominator)%prime,-1,prime)%prime
    return nmod_poly(cs,prime)
g=mod(old);l=mod(common);h=g.gcd(l);out['mod_remaining_degree']=g.degree();out['leading_gcd_degree']=h.degree();out['remaining_quotient']=str(g//h)
print('MOD_COMMON_LEADING_GCD_DEGREE',h.degree(),'old',g.degree(),'remaining',str(g//h),flush=True)
(b/'resume_z0cert_leading.json').write_text(json.dumps(out,indent=2))
