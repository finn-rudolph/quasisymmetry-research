"""Exact finite-field diagnosis of persistent pairwise-projection artifacts."""
import gzip,json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
b=Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['y','a'],ordering='lex');p=32003;y0=(-14143)%p;tags=['012','013','014','023','015'];rows=[];g=None;out={'prime':p,'y':y0,'rows':[]}
for tag in tags:
    f=fmpq_mpoly(json.load(gzip.open(b/('resume_z0cert_scaled_'+tag+'.json.gz'),'rt'))['resultant'],C);degree=int(f.degrees()[1]);cs=[0]*(degree+1)
    for m,c in zip(f.monoms(),f.coeffs()):cs[int(m[1])]=(cs[int(m[1])]+int(c.numerator)*pow(int(c.denominator),-1,p)*pow(y0,int(m[0]),p))%p
    h=nmod_poly(cs,p);rows.append(h);g=h if g is None else g.gcd(h);out['rows'].append({'tag':tag,'degree':h.degree(),'common_gcd_degree':g.degree(),'polynomial':list(map(int,h.coeffs()))});print(tag,'degree',h.degree(),'gcd',g.degree(),flush=True)
out['common_factorization']=str(g.factor());out['pairwise_gcd_degrees']=[[rows[i].gcd(rows[j]).degree() for j in range(len(rows))] for i in range(len(rows))]
print('COMMON',str(g.factor()),'PAIRWISE',out['pairwise_gcd_degrees'],flush=True)
(b/'resume_z0cert_linear_slice.json').write_text(json.dumps(out,indent=2))
