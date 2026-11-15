"""Independent exact D2,y=1 slice certificate and all three Bezout audits."""
import gzip,json,itertools,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq,nmod_poly
start=time.time();base=Path('swarm/X30/runs')
cert=json.load(gzip.open(base/'cert_exception2_y1.json.gz','rt'));prime=cert['prime'];assert prime==32003
lines=(base/'scope_exception2_system.ms').read_text().splitlines()
assert lines[:2]==['sat,T,K2,K,p,y,x','0']
parts=[v.strip() for v in '\n'.join(lines[2:]).split(',')];assert len(parts)==9
Full=fmpq_mpoly_ctx.get(['sat','T','K2','K','p','y','x'],ordering='lex');fg=Full.gens()
assert fmpq_mpoly(parts[-1],Full)==fg[0]*fg[-1]*fg[-2]-1
A=fmpq_mpoly_ctx.get(['T','K2','K','p','y','x'],ordering='lex')
C=fmpq_mpoly_ctx.get(['T','K2','K','p','x'],ordering='lex');T,K2,K,p,x=C.gens();one=C.constant(1);zero=C.constant(0)
raw=[]
for text in parts[:-1]:
    source=fmpq_mpoly(text,A);terms={}
    for m,c in zip(source.monoms(),source.coeffs()):
        key=tuple(m[:4])+(m[-1],);terms[key]=terms.get(key,fmpq(0))+c
    raw.append(C.from_dict(terms))
def coeff(f,iv,k):
    return C.from_dict({tuple(0 if i==iv else e for i,e in enumerate(m)):c
                       for m,c in zip(f.monoms(),f.coeffs()) if m[iv]==k})
def cleared_substitution(f,iv,num,den):
    d=int(max((m[iv] for m in f.monoms()),default=0));out=zero
    for mon,c in zip(f.monoms(),f.coeffs()):
        e=mon[iv];m=tuple(0 if j==iv else k for j,k in enumerate(mon))
        out+=C.from_dict({m:c})*num**e*den**(d-e)
    return out,d
def strip(f,units):
    original=f;factor=one;exponents=[];assert f
    for unit in units:
        e=0
        while True:
            quotient,remainder=divmod(f,unit)
            if remainder:break
            f=quotient;factor*=unit;e+=1
        exponents.append(e)
    assert original==factor*f
    return f,exponents
def proportional(f,g):
    assert f and g
    scalar=f.leading_coefficient()/g.leading_coefficient()
    assert scalar and f==scalar*g
    return str(scalar)
def univariate_from_ascending(values):
    return sum((C.constant(c)*x**i for i,c in enumerate(values)),zero)
def verify_coprime(f,g,record):
    scalars=[];modular=[];degrees=[]
    for original,values in zip((f,g),record['polynomials_ascending']):
        primitive=univariate_from_ascending(values);scalars.append(proportional(original,primitive))
        assert all(not any(m[:-1]) for m in primitive.monoms())
        polynomial=nmod_poly(values,prime);degree=int(primitive.degrees()[-1])
        assert polynomial.degree()==degree
        modular.append(polynomial);degrees.append(degree)
    assert len(record['polynomials_ascending'])==len(record['bezout_ascending'])==2
    u,v=[nmod_poly(z,prime) for z in record['bezout_ascending']]
    assert u*modular[0]+v*modular[1]==nmod_poly([1],prime)
    return {'degrees':degrees,'source_to_primitive_scalars':scalars}

F,H=raw[:2];L=coeff(F,3,1);N=coeff(F,3,0)
assert F==L*p+N
assert L==fmpq_mpoly(cert['pressure']['L'],C) and N==fmpq_mpoly(cert['pressure']['N'],C)
pressure=verify_coprime(L,N,cert['pressure_pivot_coprime'])
subH,d=cleared_substitution(H,3,-N,L);Hclean,hexponents=strip(subH,[x,L])
savedH=fmpq_mpoly(cert['profile']['H'],C);Hscalar=proportional(Hclean,savedH)
assert d==cert['profile']['pressure_denominator_power'] and hexponents==cert['profile']['removed_unit_powers']
a=fmpq_mpoly(cert['profile']['a'],C);c=fmpq_mpoly(cert['profile']['b'],C)
assert savedH==a*K+c
profile=verify_coprime(a,c,cert['profile_pivot_coprime'])

rows=[];rowdata=[]
assert len(cert['rows'])==6
for f,savedrow in zip(raw[2:],cert['rows']):
    f,dp=cleared_substitution(f,3,-N,L)
    f,dk=cleared_substitution(f,2,-c,a)
    clean,units=strip(f,[x,L,a])
    row=[fmpq_mpoly(t,C) for t in savedrow];assert len(row)==3
    assert all(all(e==0 for e in m[:-1]) for z in row for m in z.monoms())
    scalar=proportional(clean,row[0]*K2+row[1]*T+row[2])
    rows.append(row);rowdata.append({'pressure_power':dp,'profile_power':dk,'removed_unit_powers':units,'export_scalar':scalar})

minors=[];minordata=[]
for record in cert['minors']:
    ids=record['rows'];assert len(ids)==len(set(ids))==3
    determinant=zero
    for perm in itertools.permutations(range(3)):
        term=C.constant((-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3)))
        for i,j in enumerate(perm):term*=rows[ids[i]][j]
        determinant+=term
    clean,powers=strip(determinant,[x,L,a]);expected=fmpq_mpoly(record['polynomial'],C)
    assert powers==record['removed_unit_powers']
    scalar=proportional(clean,expected);minors.append(expected)
    minordata.append({'rows':ids,'removed_unit_powers':powers,'export_scalar':scalar})
assert len(minors)==2
geometry=verify_coprime(*minors,cert['geometry_coprime'])
result={'verified':True,'prime':prime,'source':'scope_exception2_system.ms','slice':{'y':1,'w':0},
        'pressure_coprimality':pressure,'profile_coprimality':profile,'geometry_coprimality':geometry,
        'H_export_scalar':Hscalar,'rows':rowdata,'minors':minordata,
        'meaning':'exact Q unit ideal on D2 divisor slice y=1 and sole x!=0 guard; L,a are forced nonzero at a solution',
        'seconds':time.time()-start}
(base/'audit_exception2_y1.json').write_text(json.dumps(result,indent=2)+'\n')
print('EXACT_D2_Y1_AUDIT_PASS',result['seconds'],'seconds',flush=True)
