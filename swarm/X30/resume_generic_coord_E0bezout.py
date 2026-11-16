"""Compact modular Bezout for the certified E0 R13 quotient and companions."""
import gzip,json,time
from pathlib import Path
from flint import nmod_poly
b=Path('swarm/X30/runs');prime=32003;start=time.time()
base=json.load(open(b/'resume_generic_E0_mod_13_p32003.json'));R=nmod_poly(base['raw_resultant_ascending'],prime)
factor=nmod_poly([0,1],prime)**238*nmod_poly([-1,1],prime)**69*nmod_poly([-1,3],prime)**3
H,rem=divmod(R,factor);assert not rem and H.degree()==1196
more=json.load(gzip.open(b/'resume_generic_E0_more_minors.json.gz','rt'));candidates=[]
for index in [0,1,2]:
    rec=more['minors'][index]
    for projection in rec['projection_records']:
        candidates.append(({'kind':'new','new_minor':index,'rows':rec['rows'],'old_minor':projection['old_minor']},nmod_poly(projection['raw_mod_ascending'],prime)))
order=[candidates[0]]
for pair in ['01','14','12','23']:
    d=json.load(open(b/('resume_generic_E0_mod_'+pair+'_p32003.json')));order.append(({'kind':'old','pair':pair},nmod_poly(d['raw_resultant_ascending'],prime)))
order.extend(candidates[1:]);polys=[H];records=[{'kind':'normalized','pair':'13','factor':'y^238*(y-1)^69*(3*y-1)^3'}]
lc=int(H[H.degree()]);g=H*pow(lc,-1,prime);multipliers=[nmod_poly([pow(lc,-1,prime)],prime)]
steps=[]
for rec,f in order:
    h,u,v=g.xgcd(f)
    if h.degree()==g.degree():
        steps.append({'candidate':rec,'gcd_degree':h.degree(),'used':False});continue
    multipliers=[u*a for a in multipliers]+[v];polys.append(f);records.append(rec);g=h
    steps.append({'candidate':rec,'gcd_degree':h.degree(),'used':True});print('GCD',rec,h.degree(),flush=True)
    if h==1:break
assert g==1 and sum((a*f for a,f in zip(multipliers,polys)),nmod_poly([],prime))==1
out={'prime':prime,'normalizing_factor':records[0]['factor'],'quotient_degree':1196,'selected':records,'steps':steps,
     'polynomials_mod':[[int(c) for c in f.coeffs()] for f in polys],'bezout_mod':[[int(c) for c in f.coeffs()] for f in multipliers],
     'verified_modular_identity':True,'seconds':time.time()-start}
blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(b/'resume_generic_coord_E0bezout.json.gz').write_bytes(blob)
print('MODULAR_E0_BEZOUT_PASS','companions',len(polys)-1,'seconds',time.time()-start,flush=True)
