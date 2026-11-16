"""Bounded exact bivariate projections of E0,L!=0 necessary minors.

All original guards remain. Partial checkpoints are explicit, and no
unit-ideal inference is made merely because a computation times out.
"""
import argparse,gzip,hashlib,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,fmpq_poly,nmod_poly
ap=argparse.ArgumentParser();ap.add_argument('--pairs',default='01,12,13,14,23')
ap.add_argument('--variable',choices=['x','y'],default='x');a=ap.parse_args();t=time.time()
base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex');x,y=C.gens();variables=[x,y]
fs=[fmpq_mpoly(rec['poly'],C) for rec in d['minors']]
guards=[fmpq_mpoly(g,C) for g in d['guards']]
retained=1 if a.variable=='x' else 0
units=[y,y-1,5*y-2] if a.variable=='x' else [x]
record={'source':'resume_generic_E0module.json.gz','eliminate':a.variable,
        'requested_pairs':a.pairs.split(','),
        'guards':d['guards'],'source_degrees':[list(map(int,f.degrees())) for f in fs],
        'records':[],'evidence':'exact Q necessary resultants; no solve asserted'}
stem='resume_generic_E0_main_'+a.variable
def save():
    (base/(stem+'_summary.json')).write_text(json.dumps(record,indent=2))
def clean(f):
    powers=[]
    for g in units:
        k=0
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q;k+=1
        powers.append(k)
    if not f:return f,powers,'1'
    den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
    co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
    return f/co,powers,str(co)+'/'+str(den)
def primitive_integer(f):
    den=math.lcm(*(int(c.q) for c in f.coeffs()));z=f*den
    co=math.gcd(*(abs(int(c.p)) for c in z.coeffs()))
    return z/co,str(co)+'/'+str(den)
def chunk_polynomial(f,label):
    degree=int(f.degrees()[retained]);coeff=[0]*(degree+1)
    for m,c in f.to_dict().items():
        assert m[1-retained]==0 and int(c.q)==1
        coeff[int(m[retained])]=int(c.p)
    files=[]
    for start in range(0,len(coeff),128):
        payload=json.dumps({'start':start,'coefficients_ascending':coeff[start:start+128]}).encode()
        data=gzip.compress(payload,mtime=0);assert len(data)<1900000
        name=stem+'_'+label+'_coeff_'+str(start)+'.json.gz';(base/name).write_bytes(data);files.append(name)
    return {'degree':degree,'coefficient_chunks':files}
common=None;Rlist=[]
save();print('SOURCE_DEGREES',record['source_degrees'],flush=True)
for pair in a.pairs.split(','):
    i,j=map(int,pair)
    print('BEGIN_RESULTANT',pair,'elapsed',time.time()-t,flush=True)
    R=fs[i].resultant(fs[j],a.variable)
    if not R:
        record['records'].append({'pair':pair,'zero_resultant':True});save();continue
    R,powers,content=clean(R);assert all(m[1-retained]==0 for m in R.to_dict())
    common=R if common is None else common.gcd(R)
    Rlist.append(R)
    r={'pair':pair,'removed_units':list(map(str,units)),'removed_powers':powers,'content':content,
       **chunk_polynomial(R,pair),'seconds':time.time()-t}
    record['records'].append(r);record['common_gcd']=str(common)
    cdeg=int(common.degrees()[retained]);record['common_degree']=cdeg
    if cdeg<=40:record['common_factorization']=str(common.factor())
    save();print('RESULTANT_DONE',pair,r['degree'],'common_degree',cdeg,'seconds',time.time()-t,flush=True)
    if cdeg==0:break
if not Rlist:
    record.update(complete=False,status='all selected pair resultants vanish identically; no univariate condition obtained',seconds=time.time()-t)
    save();print('NO_NONZERO_ELIMINANT',time.time()-t,flush=True);raise SystemExit(0)
# A degree-preserving finite-field Bezout certificate for the quotients
# certifies the exact common-factor description, without giant Q multipliers.
common,common_content=primitive_integer(common);quot=[]
for R in Rlist:
    q,rem=divmod(R,common);assert not rem;q,co=primitive_integer(q)
    degree=int(q.degrees()[retained]);cs=[0]*(degree+1)
    for m,c in q.to_dict().items():cs[int(m[retained])]=int(c)
    quot.append(cs)
for prime in [1009,32003,65521,101]:
    mods=[nmod_poly([v%prime for v in cs],prime) for cs in quot]
    if any(m.degree()!=len(cs)-1 for m,cs in zip(mods,quot)):continue
    g=mods[0];multipliers=[nmod_poly([1],prime)]
    for m in mods[1:]:
        g,u,v=g.xgcd(m);multipliers=[u*z for z in multipliers]+[v]
    if g==1:break
else:raise AssertionError('No degree-preserving quotient Bezout prime')
assert sum((u*f for u,f in zip(multipliers,mods)),nmod_poly([],prime))==1
record['quotient_certificate']={'prime':prime,'quotient_degrees':[len(cs)-1 for cs in quot],
 'quotients_modulo_prime':[list(map(int,m.coeffs())) for m in mods],
 'bezout_ascending':[list(map(int,u.coeffs())) for u in multipliers],
 'common_primitive':str(common),'common_content':common_content}
# Preserve the necessary system with the exact univariate common factor.
# Reduction by its nonzero rational leading coefficient is global.
rows=[];reduction=[]
for i,f in enumerate(fs):
    q,r=divmod(f,common);assert f==q*common+r
    if r:r,co=primitive_integer(r);rows.append(str(r));reduction.append({'minor':i,'content':co,'terms':len(r)})
S=fmpq_mpoly_ctx.get(('sat','x','y'),ordering='lex');sat=S.gens()[0];guard=S.constant(1)
for g in d['guards']:guard*=fmpq_mpoly(g,S)
input_text='sat,x,y\n0\n'+',\n'.join([str(common)]+rows+[str(sat*guard-1)])+'\n'
assert len(input_text)<1900000;(base/(stem+'_reduced.ms')).write_text(input_text)
record['reduced_rows']=reduction;record['complete']=True;record['seconds']=time.time()-t;save()
print('COMPLETE',record['common_degree'],record.get('common_factorization'),time.time()-t,flush=True)
