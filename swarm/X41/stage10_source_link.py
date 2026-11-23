# Last updated 2026-11-22 23:45 by X41 (Codex), structural assistant
"""Exact full source replay for the generic stage10 completeness case split."""
import gzip,json,time,subprocess,hashlib,itertools
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,fmpq,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=65521;count=0;files=[]
def load(s):
    files.append({'file':s,'sha256':hashlib.sha256((H/'runs'/s).read_bytes()).hexdigest()});return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
src=load('scaled_offsets_full10.json.gz');mod=load('scaled_offset_module_stage10_cubic.json.gz');minor=load('stage10_linear_minors.json.gz')
names=mod['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens();old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex)
mon=[tuple(q) for q in mod['monomials']];states={}
def audit(f):
    global count
    for a in f.to_dict().values():assert Fraction(str(a)).denominator%p;count+=1
def unit(u):
    assert u and u.degrees()[:2]==(0,0)
    value=sum(Fraction(str(a))*6**int(m[2]) for m,a in u.to_dict().items());assert value and value.numerator%p and value.denominator%p
for rec in mod['initial']:
    R=[parse(s,c,names) for s in rec['coefficients']];f=parse(src['rows'][rec['source_index']]['polynomial'],old,src['names'])
    reconstructed=old.constant(0)
    for ex,q in zip(mon,R):
        for m,a in q.to_dict().items():reconstructed+=old.from_dict({ex+m:a})
    assert reconstructed==f;states[rec['id']]=R
for step in mod['steps']:
    P=states[step['pivot']];R=states[step['row']];m,n=[parse(s,c,names) for s in step['multipliers']]
    u=parse(step['removed_parameter_unit'],c,names);unit(u);new=[parse(s,c,names) for s in step['row_after']]
    assert all(m*x-n*y==u*t for x,y,t in zip(R,P,new));states[step['row']]=new
rows=[]
for row in mod['linear_consequences']:
    R=states[row['id']];assert not any(R[:-3]);small=[parse(s,c,names) for s in row['coefficients']];assert small==R[-3:];rows.append(small)
common=parse(minor['common_after_parameter_units'],c,names);T=parse(minor['T_scaled'],c,names);E=parse(minor['common_divided_by_T'],c,names);assert common==T*E
a,b,cc=[rows[i] for i in [0,1,4]];det=a[0]*(b[1]*cc[2]-b[2]*cc[1])-a[1]*(b[0]*cc[2]-b[2]*cc[0])+a[2]*(b[0]*cc[1]-b[1]*cc[0])
assert det==c.constant(fmpq(27,5))*r**2*(r+8)**2*T*E
all_minor_quotients=[]
for inds in itertools.combinations(range(len(rows)),3):
    a,b,cc=[rows[i] for i in inds]
    d0=a[0]*(b[1]*cc[2]-b[2]*cc[1])-a[1]*(b[0]*cc[2]-b[2]*cc[0])+a[2]*(b[0]*cc[1]-b[1]*cc[0])
    qq,rr=divmod(d0,E);assert not rr
    qt,rr=divmod(qq,T);assert not rr
    all_minor_quotients.append({'rows':list(inds),'quotient_by_E':str(qq),'quotient_by_TE':str(qt)})
scalar_records=[]
for filename in ['scaled_offset_scalar.json.gz','scaled_offset_scalar09.json.gz']:
    d=load(filename);direction=[parse(s,c,names) for s in d['direction']];removed=parse(d['cross_removed_parameter_unit'],c,names);unit(removed)
    a,b=rows[0],rows[1];cross=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    assert all(x==removed*y for x,y in zip(cross,direction))
    for rec in d['equations']:
        f=parse(src['rows'][rec['source_index']]['polynomial'],old,src['names']);out=[c.constant(0)]*3
        groups={}
        for m,co in f.to_dict().items():groups.setdefault(m[:3],{})[m[3:]]=co
        for ex,terms in groups.items():
            val=c.from_dict(terms)
            for q,k in zip(direction,ex):val*=q**k
            out[sum(ex)]+=val
        assert not out[0];assert out[1]==parse(rec['linear'],c,names);assert out[2]==parse(rec['quadratic'],c,names)
        u=parse(rec['common'],c,names);unit(u)
        assert out[1]==u*parse(rec['primitive_linear'],c,names);assert out[2]==u*parse(rec['primitive_quadratic'],c,names)
        for s in ['primitive_linear','primitive_quadratic']:audit(parse(rec[s],c,names))
    Hraw=parse(d['primitive_consistency'],c,names)
    ls=[parse(q['primitive_linear'],c,names) for q in d['equations']]
    qs=[parse(q['primitive_quadratic'],c,names) for q in d['equations']]
    assert Hraw==ls[0]*qs[1]-ls[1]*qs[0]
    fac=d['consistency_factorization'];prod=c.constant(fmpq(fac['unit']))
    for s,k in fac['factors']:prod*=parse(s,c,names)**k
    assert prod==Hraw
    J=next(parse(s,c,names) for s,k in fac['factors'] if len(parse(s,c,names))==574)
    other=next(parse(s,c,names) for s,k in fac['factors'] if len(parse(s,c,names)) in [3829,3258])
    uu,rem=divmod(Hraw,J*other);assert not rem;unit(uu)
    for rec in d['equations']:
        q=parse(rec['primitive_quadratic'],c,names);_,rem=divmod(q,J);assert not rem
    scalar_records.append({'file':filename,'J':str(J),'compatibility_unit':str(uu)})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'files':files,
     'initial_rows':len(mod['initial']),'module_operations':len(mod['steps']),'linear_rows':len(rows),
     'all_minor_quotients_by_E':all_minor_quotients,'all_maximal_minors_divisible_by_TE':True,
     'checked_scalar_links':scalar_records,'extra_p_integral_coefficients':count,
     'status':'PASS: original17 rows -> six linear consequences -> exact single minor TE; original cofactor scalars and JR/JS identities; all relevant row units invertible at good local base'}
packed=gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0);assert len(packed)<1900000
(H/'runs/stage10_source_link.json.gz').write_bytes(packed)
print(out['status'],'seconds',round(time.time()-start,3),flush=True)
