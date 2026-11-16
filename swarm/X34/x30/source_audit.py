"""Independent eta^4=1 mode export audit: ordinary polynomial arithmetic.

Imports neither producer nor guarded-algebra. Checks source substitutions,
all discarded unit factors, scalar determinants, geometry pivot identities,
pressure pseudo-division and literal external-solver input.
"""
import argparse,json,time
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int,choices=[2,3,4]);a=ap.parse_args()
start=time.time();base=Path(f'swarm/X34/x30/runs/resume_modes_eta1_n{a.mode}')
raw=json.loads(Path(str(base)+'_raw.json').read_text());out=json.loads(Path(str(base)+'_h.json').read_text())
source=json.loads(Path(raw['source']).read_text())
assert raw['variables']==['sat','K2','T','p','w','x'] and raw['guards']==['x','w','w-1']
assert out['variables']==['sat','h','p','w','x'] and out['guards']==raw['guards']
assert raw['specialization']=={'y':1}
S=fmpq_mpoly_ctx.get(source['variables'],ordering='degrevlex')
R=fmpq_mpoly_ctx.get(raw['variables'][1:],ordering='degrevlex');K2,T,p,w,x=R.gens();one=R.constant(1);zero=R.constant(0)
guards=[x,w,w-1]
def stripunits(f,gg):
    assert f
    for g in gg:
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q
    return f

def same_up_units(f,g,gg):
    assert f and g
    ff=stripunits(f,gg);ggg=stripunits(g,gg)
    co=ff.leading_coefficient()/ggg.leading_coefficient()
    assert ff==co*ggg

env={}
for name,rec in raw['substitutions'].items():
    nn=fmpq_mpoly(rec['numerator'],R);dd=one
    assert len(rec['denominator_powers'])==3
    for g,e in zip(guards,rec['denominator_powers']):assert e>=0;dd*=g**e
    env[name]=(nn,dd)
env['sat']=(zero,one);assert env['y']==(one,one)
powers={}
def evaluate(f):
    terms=[];common=one
    for mon,co in f.to_dict().items():
        nn=one;dd=one
        for name,e in zip(source['variables'],mon):
            if not e:continue
            if (name,e) not in powers:
                a0,b0=env[name];powers[name,e]=(a0**e,b0**e)
            a0,b0=powers[name,e];nn*=a0;dd*=b0
        common*=dd/common.gcd(dd);terms.append((nn,dd,co))
    result=zero
    for nn,dd,co in terms:
        q,r=divmod(common,dd);assert not r;result+=co*nn*q
    return result,common
records={(r['order'],tuple(r['key'])):(i,r) for i,r in enumerate(raw['records'])}
first_count=quadratic_count=0
first_expr={k:[] for k in (2,3,4)};loc={v:s.Symbol(v) for v in source['variables']}
for rec in source['equations']:
    f=fmpq_mpoly(rec['equation'].replace('**','^'),S);nn,dd=evaluate(f)
    key=(rec['order'],tuple(rec['key']))
    if rec['key'][3]<2:
        first_count+=1
        first_expr[rec['order']].append(s.sympify(rec['equation'],locals=loc).subs(loc['y'],1))
    else:quadratic_count+=1
    if key not in records:assert not nn,key
    else:
        index,r=records[key];qn=fmpq_mpoly(r['numerator'],R);qd=one
        for g,e in zip(guards,r['denominator_powers']):qd*=g**e
        assert nn*qd==qn*dd,key
        same_up_units(qn,fmpq_mpoly(raw['equations'][index],R),guards)
assert (first_count,quadratic_count)==(11,6) and len(records)==7
for order in (2,3,4):
    pr=raw['pivots'][str(order)];unknowns=[loc[v] for v in pr['variables']]
    matrix,_=s.linear_eq_to_matrix(first_expr[order],unknowns)
    determinant=s.factor(matrix[pr['rows'],:].det(method='domain-ge'))
    assert s.expand(determinant-s.sympify(pr['determinant']))==0
    det=fmpq_mpoly(str(s.expand(determinant)).replace('**','^'),R)
    assert stripunits(det,guards).total_degree()==0
print('SOURCE_SUBSTITUTION_AND_GLOBAL_PIVOTS_PASS',first_count,quadratic_count,flush=True)

C=fmpq_mpoly_ctx.get(out['variables'][1:],ordering='degrevlex');h,p,w,x=C.gens();cg=[x,w,w-1]
def split(txt):
    f=fmpq_mpoly(txt,R);parts=[{}, {}, {}]
    for m,co in f.to_dict().items():
        assert m[0]+m[1]<=1
        i=0 if m[0] else 1 if m[1] else 2
        parts[i][(0,)+m[2:]]=co
    return [C.from_dict(d) for d in parts]
aa,bb,F=split(raw['equations'][0]);assert not aa and not bb
matrix=[split(f) for f in raw['equations'][1:7]]
assert matrix==[[fmpq_mpoly(f,C) for f in row] for row in out['matrix']]
a0,b0,c0=matrix[0];L=a0+w*b0
assert L==fmpq_mpoly(out['pivot'],C) and stripunits(L,cg).total_degree()==0
assert F==fmpq_mpoly(out['F'],C)
fd=int(F.degrees()[1]);lc=C.from_dict({(m[0],0,m[2],m[3]):co for m,co in F.to_dict().items() if m[1]==fd})
assert fd==out['pressure_degree'] and lc==fmpq_mpoly(out['pressure_leading'],C)
isunit=stripunits(lc,cg).total_degree()==0;assert isunit==out['pressure_leading_unit']
same_up_units(F,fmpq_mpoly(out['equations'][0],C),cg)
for i,((aa,bb,cc),rec) in enumerate(zip(matrix[1:],out['records']),1):
    alpha=aa+w*bb;eq=(L*bb-alpha*b0)*h+L*cc-alpha*c0
    original=fmpq_mpoly(rec['raw'],C);same_up_units(eq,original,cg)
    quotient=fmpq_mpoly(rec['pseudo_quotient'],C);remainder=fmpq_mpoly(rec['pseudo_remainder'],C)
    k=rec['pseudopower'];assert rec['row']==i and k>=0
    assert lc**k*original==quotient*F+remainder
    if isunit and remainder:assert remainder.degrees()[1]<fd
    if not isunit:assert k==0 and not quotient
    same_up_units(remainder,fmpq_mpoly(out['equations'][i],C),cg)
assert len(out['records'])==5 and len(out['equations'])==7
for tag,model in (('_raw',raw),('_h',out)):
    Full=fmpq_mpoly_ctx.get(model['variables'],ordering='degrevlex')
    sat=Full.gens()[0];guard=sat
    for g in model['guards']:guard*=fmpq_mpoly(g,Full)
    assert fmpq_mpoly(model['equations'][-1],Full)==guard-1
    ms=Path(str(base)+tag+'.ms').read_text().splitlines()
    assert ms[0]==','.join(model['variables']) and ms[1]=='0'
    assert [f.strip() for f in '\n'.join(ms[2:]).split(',')]==model['equations']
    assert all('(' not in f and ')' not in f for f in model['equations'])
result={'verified':True,'mode':a.mode,'source_rows':17,'first_rows':11,'quadratic_rows':6,
        'pivot':str(L),'pressure_degree':fd,'pressure_leading_unit':isunit,'seconds':time.time()-start,
        'conclusion':'equivalent eta^4=1 retained equations on sole x*w*(w-1)!=0 guard; no solve asserted'}
Path(str(base)+'_audit.json').write_text(json.dumps(result,indent=2)+'\n')
print('EXACT_ETA1_MODE_AUDIT_PASS',a.mode,time.time()-start,flush=True)
