# Last updated 2026-11-22 22:20 by X41 (Codex), structural assistant
"""Exact finite-local-model leading and complete coefficient audits for E=J=0."""
import gzip,json,time,subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=65521
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_background_probe.json.gz');jp=load('stage10_jbranch_probe.json.gz');fibre=load('stage10_jbranch_fibre.json.gz')
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex);E=parse(d['polynomials']['E'],c,d['names'])
count=0
def scalar(q):
    global count
    q=Fraction(str(q));assert q.denominator%p;count+=1;return q.numerator%p*pow(q.denominator%p,-1,p)%p
def univ(f):
    vv=[0]*(f.degrees()[0]+1)
    for m,co in f.to_dict().items():assert m[1]==0;vv[m[0]]=scalar(co)
    return nmod_poly(vv,p)
coeff=c.from_dict({m:co for m,co in E.to_dict().items() if m[1]==E.degrees()[1]})/c.gen(1)**E.degrees()[1]
assert coeff.degrees()[:2]==(0,0)
leading=sum(scalar(co)*pow(6,m[2],p) for m,co in coeff.to_dict().items())%p;assert leading
pair=next(q for q in d['pairs'] if q['pair']==['E','J']);assert pair['bound_attained'] and pair['generic_A_bound']==24
res=parse(pair['special_resultant'],two,['A','B']);ur=univ(res);assert ur.degree()==24 and ur[24]
current=ur*pow(int(ur[24]),-1,p);trace=[]
for row in jp['necessary_resultants']:
    u=univ(parse(row['resultant'],two,['A','B']));g,s,t=current.xgcd(u);assert g==s*current+t*u
    trace.append({'source_index':row['source_index'],'previous':[int(a) for a in current.coeffs()],'resultant':[int(a) for a in u.coeffs()],
                  's':[int(a) for a in s.coeffs()],'t':[int(a) for a in t.coeffs()],'gcd':[int(a) for a in g.coeffs()]});current=g
assert [int(a) for a in current.coeffs()]==fibre['tree']['W']
for name in ['scaled_offsets_full10','scaled_offset_module_stage10_cubic']:
    source=load(name+'.json.gz');cc=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    strings=[row['polynomial'] for row in source['rows']] if 'rows' in source else [s for row in source['linear_consequences'] for s in row['coefficients']]
    for s in strings:
        for co in parse(s,cc,source['names']).to_dict().values():scalar(co)
for s in d['polynomials'].values():
    for co in parse(s,c,d['names']).to_dict().values():scalar(co)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,
     'local_base':'Z[r,z] localized at (65521,r-6,z-1)','A_cover_degree':24,'B_cover_degree':int(E.degrees()[1]),
     'E_B_leading_polynomial':str(coeff),'E_B_leading_value':leading,'A_leading_value':int(ur[24]),
     'resultant_gcd_trace':trace,'p_integral_coefficients':count,'status':'PASS: complete finite background cover, preserved degrees, complete source coefficient integrality, and all-fibre A projection'}
(H/'runs/stage10_jbranch_model.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print(out['status'],'coefficients',count,'seconds',round(time.time()-start,3),flush=True)
