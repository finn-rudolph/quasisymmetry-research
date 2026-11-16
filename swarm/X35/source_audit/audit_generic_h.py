"""Exact independent check of the one-geometry-variable generic export.

Uses only ordinary FLINT polynomials and literal parsing of exported strings;
imports no producer/guarded algebra. All discarded factors are recorded and
multiplied back. The original two-geometry export is audited separately.
"""
import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly

start=time.time();base=Path('swarm/X30/runs')
source=json.load(open(base/'normalized_mode2_generic.json'))
out=json.load(gzip.open(base/'generic_h.json.gz','rt'))
assert source['variables']==['sat','K2','T','p','w','x','y']
assert out['variables']==['sat','h','p','w','x','y']
S=fmpq_mpoly_ctx.get(source['variables'],ordering='degrevlex')
C=fmpq_mpoly_ctx.get(out['variables'][1:],ordering='degrevlex')
h,p,w,x,y=C.gens();one=C.constant(1);zero=C.constant(0)
guards=[fmpq_mpoly(f,C) for f in out['guard_factors']]
assert guards[:5]==[fmpq_mpoly(f,C) for f in source['guards']]
assert guards[5]==x*(y-1)*(3*y-2*w)-y
assert len(guards)==6

def split(txt):
    f=fmpq_mpoly(txt,S);a={};b={};c={}
    for m,v in zip(f.monoms(),f.coeffs()):
        assert m[0]==0 and m[1]+m[2]<=1
        target=a if m[1] else b if m[2] else c
        target[(0,)+tuple(m[3:])]=v
    return tuple(C.from_dict(q) for q in (a,b,c))

aa,bb,F=split(source['equations'][0]);assert not aa and not bb
rows=[split(f) for f in source['equations'][1:7]]
a0,b0,c0=rows[0];L=a0+w*b0
assert L==96*guards[2]*guards[5]

def remove_units(f):
    original=f;unit=one;exponents=[]
    assert f
    for g in guards:
        e=0
        while True:
            q,r=divmod(f,g)
            if r:break
            f=q;unit*=g;e+=1
        exponents.append(e)
    assert original==unit*f
    return f,unit,exponents

def proportional(f,g):
    assert f and g
    scalar=f.leading_coefficient()/g.leading_coefficient()
    assert f==scalar*g
    return str(scalar)

def coefficient(f,k):
    return C.from_dict({(m[0],0,m[2],m[3],m[4]):v
                       for m,v in zip(f.monoms(),f.coeffs()) if m[1]==k})

degree=int(F.degrees()[1]);lc=coefficient(F,degree)
assert degree>0
assert lc==fmpq_mpoly(out['pressure_leading_coefficient'].replace('**','^'),C)
unit_rem,lc_unit,lc_exp=remove_units(lc)
is_unit=unit_rem.total_degree()==0
assert is_unit==out['leading_unit']
fclean,funit,fexp=remove_units(F)
fscale=proportional(fclean,fmpq_mpoly(out['equations'][0],C))
records=[]
for i,(a,b,c) in enumerate(rows[1:],1):
    a=a+w*b
    # The source substitution T=h+w*K2 changes row i to a*K2+b*h+c.
    # Eliminate K2 using L*K2+b0*h+c0=0; multiplication by L is safe.
    raw=(L*b-a*b0)*h+L*c-a*c0
    original,unit,exponents=remove_units(raw)
    r=original;q=zero;k=0
    while is_unit and r and int(r.degrees()[1])>=degree:
        d=int(r.degrees()[1]);c=coefficient(r,d)
        r=lc*r-c*p**(d-degree)*F
        q=lc*q+c*p**(d-degree);k+=1
    assert lc**k*original==q*F+r
    reduced,runits,rexp=remove_units(r)
    scalar=proportional(reduced,fmpq_mpoly(out['equations'][i],C))
    assert out['rows'][i-1]['row']==i
    assert out['rows'][i-1]['pressure_pseudopower']==k
    records.append({'row':i,'original_unit_exponents':exponents,
                    'remainder_unit_exponents':rexp,'pseudopower':k,
                    'export_scalar':scalar})

assert len(out['equations'])==7
Full=fmpq_mpoly_ctx.get(out['variables'],ordering='degrevlex')
sat=Full.gens()[0];guard=Full.constant(1)
for f in out['guard_factors']:guard*=fmpq_mpoly(f,Full)
assert fmpq_mpoly(out['equations'][-1],Full)==sat*guard-1
ms=(base/'generic_h.ms').read_text().splitlines()
assert ms[0]==','.join(out['variables']) and ms[1]=='0'
assert [v.strip() for v in '\n'.join(ms[2:]).split(',')]==out['equations']
assert all('(' not in f and ')' not in f for f in out['equations'])
result={'verified':True,'pivot':'96*(2*y-1-w)*(x*(y-1)*(3*y-2*w)-y)',
        'pressure_degree':degree,'pressure_leading_unit_exponents':lc_exp,
        'pressure_leading_is_unit':is_unit,'pressure_leading_nonunit_remainder':str(unit_rem),
        'F_unit_exponents':fexp,'F_export_scalar':fscale,'rows':records,
        'meaning':'equivalent to independently audited generic8eq system on added Z!=0 guard; no conclusion for Z=0',
        'seconds':time.time()-start}
(Path('swarm/X35/source_audit/runs')/'audit_generic_h.json').write_text(json.dumps(result,indent=2)+'\n')
print('GENERIC_ONE_GEOMETRY_AUDIT_PASS',result['seconds'],flush=True)
