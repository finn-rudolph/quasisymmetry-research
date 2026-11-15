"""Independent exact all-eta pure-torsion exclusion audit.

Checks raw amplitude extraction, ordinary-polynomial rational substitution,
selected augmented determinants, independent FLINT rational resultants of
the producer's SymPy polynomials, and both degree-preserving modular Bezout
certificates. No producer module or guarded algebra is imported.
"""
import gzip,json,itertools,time,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq,fmpq_poly,nmod_poly

start=time.time();base=Path('swarm/X30/runs')
load=lambda p:json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
cert=load(base/'scope_torsion_global_certificate.json');prime=cert['prime'];assert prime==101
state=load(base/'scope_torsion_reduced_stage4.json.gz')
reduced=load(base/'scope_torsion_reduced_system.json.gz')
source=load(state['source']);raw=load(source['source'])
assert reduced['guards']==state['guards']==['x','y']
assert reduced['guard']=='sat*x*y-1'
O=fmpq_mpoly_ctx.get(raw['variables'],ordering='lex')
V=fmpq_mpoly_ctx.get(source['variables'],ordering='lex')
wi=raw['variables'].index('w');ki=raw['variables'].index('K2');ti=raw['variables'].index('T')
assert raw['variables'][:wi]+raw['variables'][wi+1:]==source['variables']
sx,sy=[V.gens()[source['variables'].index(v)] for v in ('x','y')]
assert len(raw['equations'])==len(source['equations'])==17
original=[]
for rr,ss in zip(raw['equations'],source['equations']):
    f=fmpq_mpoly(rr['equation'].replace('**','^'),O)
    assert rr['order']==ss['source_order'] and rr['key']==ss['source_key']
    ep=rr['key'][3];dd={}
    for m,c in zip(f.monoms(),f.coeffs()):
        geometry=m[ki]+m[ti]
        if ep==0:
            assert m[wi]==0 and geometry==0;keep=True
        elif ep==1:
            assert m[wi]<=1 and geometry==0;keep=m[wi]==1
        else:
            assert ep==2 and geometry<=1
            assert (geometry==0 and m[wi]<=2) or (geometry==1 and m[wi]==0)
            keep=m[wi]==2 or geometry==1
        if keep:
            mm=tuple(m[:wi])+tuple(m[wi+1:]);dd[mm]=dd.get(mm,fmpq(0))+c
    projected=V.from_dict(dd);fnew=fmpq_mpoly(ss['equation'],V)
    ex,ey=ss['removed_xy_powers']
    assert projected==fnew*ss['integer_content']*sx**ex*sy**ey
    terms=V.from_dict({tuple(m):fmpq(c) for c,m in ss['terms']})
    assert terms==fnew
    original.append((ss,fnew))
print('RAW_TORSION_EXTRACTION_PASS',len(original),flush=True)

C=fmpq_mpoly_ctx.get(state['variables'],ordering='lex')
assert state['variables']==['x','y','K2','T']
x,y,K2,T=C.gens();one=C.constant(1);zero=C.constant(0)
env={}
for name,record in state['substitutions'].items():
    ex,ey=record['denominator_powers'];assert ex>=0 and ey>=0
    env[name]=(fmpq_mpoly(record['numerator'],C),x**ex*y**ey)
powers={}
def evaluate(f):
    work=[];common=one
    for mon,co in zip(f.monoms(),f.coeffs()):
        nn=one;dd=one
        for name,k in zip(source['variables'],mon):
            if not k:continue
            if (name,k) not in powers:
                sn,sd=env[name];powers[name,k]=(sn**k,sd**k)
            sn,sd=powers[name,k];nn*=sn;dd*=sd
        common*=dd/common.gcd(dd);work.append((nn,dd,co))
    total=zero
    for nn,dd,co in work:
        qq,rr=divmod(common,dd);assert not rr;total+=co*nn*qq
    return total,common
quadratics=[];first=0
for record,f in original:
    nn,dd=evaluate(f)
    if record['source_key'][3]<2:
        assert not nn;first+=1
    else:quadratics.append((record,nn,dd))
assert first==11 and len(quadratics)==len(reduced['equations'])==6
for (source_record,nn,dd),record in zip(quadratics,reduced['equations']):
    assert source_record['source_order']==record['source_order'] and source_record['source_key']==record['source_key']
    q=fmpq_mpoly(record['equation'],C);a,b=record['denominator_powers']
    assert nn*x**a*y**b==dd*q*fmpq(record['rational_scale'])
print('RAW_PROFILE_SUBSTITUTION_PASS first11 quadratic6',flush=True)

B=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');bx,by=B.gens();rows=[]
assert reduced['term_variables']==state['variables']
for record in reduced['equations']:
    f=fmpq_mpoly(record['equation'],C);parts=[{}, {}, {}]
    for m,c in zip(f.monoms(),f.coeffs()):
        assert m[2]+m[3]<=1
        i=0 if m[2] else 1 if m[3] else 2
        key=(m[0],m[1]);parts[i][key]=parts[i].get(key,fmpq(0))+c
    rows.append([B.from_dict(d) for d in parts])
saved=load(base/'scope_torsion_minors.json')
assert rows==[[fmpq_mpoly(f,B) for f in row] for row in saved['rows']]
minors={}
for index in (0,1,2,4):
    record=saved['minors'][index];ids=record['rows'];assert len(ids)==3 and len(set(ids))==3
    det=B.constant(0)
    for perm in itertools.permutations(range(3)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        term=B.constant(sign)
        for i,j in enumerate(perm):term*=rows[ids[i]][j]
        det+=term
    g=fmpq_mpoly(record['polynomial'],B);ex,ey=record['removed_xy_powers']
    assert det==fmpq(record['rational_content'])*bx**ex*by**ey*g
    assert g and min(m[0] for m in g.monoms())==min(m[1] for m in g.monoms())==0
    minors[index]=g
print('AUGMENTED_MINORS_PASS',[saved['minors'][i]['rows'] for i in minors],flush=True)

def from_ascending(values,variable):
    return sum((B.constant(c)*variable**i for i,c in enumerate(values)),B.constant(0))
def sylvester_determinant(f,g):
    def coefficients(h):
        terms=h.to_dict();m=int(h.degrees()[0]);d=int(h.degrees()[1])
        return [fmpq_poly([terms.get((j,i),0) for i in range(d+1)]) for j in range(m,-1,-1)]
    fc,gc=coefficients(f),coefficients(g);m,n=len(fc)-1,len(gc)-1
    z=fmpq_poly([])
    matrix=[[z]*i+fc+[z]*(n-i-1) for i in range(n)]
    matrix += [[z]*i+gc+[z]*(m-i-1) for i in range(m)]
    previous=fmpq_poly([1]);sign=1;N=m+n
    for k in range(N-1):
        if not matrix[k][k]:
            j=next(i for i in range(k+1,N) if matrix[i][k])
            matrix[k],matrix[j]=matrix[j],matrix[k];sign=-sign
        pivot=matrix[k][k]
        for i in range(k+1,N):
            for j in range(k+1,N):
                q,r=divmod(pivot*matrix[i][j]-matrix[i][k]*matrix[k][j],previous)
                assert not r;matrix[i][j]=q
        for i in range(k+1,N):matrix[i][k]=z
        previous=pivot
    return from_ascending(list(sign*matrix[-1][-1]),by)
guard=by**18*(by-1)**4
assert fmpq_mpoly(cert['resultant_guard'].replace('**','^'),B)==guard
quotients=[];resultants=[]
for meta,(i,j) in zip(cert['resultants'],((0,1),(0,2),(0,4))):
    record=load(meta['source']);assert record['pairs']==[i,j] and record['eliminated']=='x'
    # This backend is FLINT; the producer used SymPy's QQ[y] resultant.
    actual=minors[i].resultant(minors[j],'x')
    expected=fmpq_mpoly(record['resultant'].replace('**','^'),B)
    assert (actual==expected or actual==-expected) and all(m[0]==0 for m in actual.monoms())
    resultant_sign=1 if actual==expected else -1
    determinant=sylvester_determinant(minors[i],minors[j])
    assert determinant==expected or determinant==-expected
    determinant_sign=1 if determinant==expected else -1
    quotient=from_ascending(meta['quotient_ascending'],by)
    assert expected==fmpq(meta['removed_content'])*guard*quotient
    assert actual and fmpq(meta['removed_content'])!=0
    q=nmod_poly(meta['quotient_ascending'],prime)
    assert q==nmod_poly(meta['mod_ascending'],prime)
    assert q.degree()==quotient.degrees()[1]==meta['quotient_degree']
    quotients.append(q);resultants.append({'pair':[i,j],'exact_degree':int(actual.degrees()[1]),'quotient_degree':q.degree(),
                                          'flint_to_stored_resultant_sign':resultant_sign,
                                          'sylvester_to_stored_resultant_sign':determinant_sign})
    print('EXACT_RESULTANT_PASS',i,j,'seconds',time.time()-start,flush=True)
assert len(cert['resultants'])==3
bezout=[nmod_poly(v,prime) for v in cert['resultant_bezout_ascending']]
assert len(bezout)==3
assert sum((u*v for u,v in zip(bezout,quotients)),nmod_poly([],prime))==nmod_poly([1],prime)

special=[];special_data=[]
for meta in cert['special_y1']:
    index=meta['minor'];f=minors[index];dd={}
    for m,c in zip(f.monoms(),f.coeffs()):
        key=(m[0],0);dd[key]=dd.get(key,fmpq(0))+c
    value=B.from_dict(dd);primitive=from_ascending(meta['integer_ascending'],bx)
    assert value==fmpq(meta['removed_content'])*bx**meta['removed_x_power']*primitive
    assert fmpq(meta['removed_content'])!=0 and meta['removed_x_power']>=0
    p=nmod_poly(meta['integer_ascending'],prime)
    assert p==nmod_poly(meta['mod_ascending'],prime) and p.degree()==primitive.degrees()[0]
    special.append(p);special_data.append({'minor':index,'degree':p.degree(),'removed_x_power':meta['removed_x_power']})
assert [v['minor'] for v in cert['special_y1']]==[0,1]
bezout=[nmod_poly(v,prime) for v in cert['special_y1_bezout_ascending']]
assert len(bezout)==2
assert sum((u*v for u,v in zip(bezout,special)),nmod_poly([],prime))==nmod_poly([1],prime)
result={'verified':True,'prime':prime,'raw_extraction_rows':17,'first_profile_identities':11,'quadratic_profile_identities':6,
        'minor_indices':list(minors),'resultants':resultants,'y1_specializations':special_data,
        'conclusion':'exact characteristic-zero exclusion of reduced pure-torsion chart on x*y!=0',
        'source_reduction_scope':'first-order uniqueness uses proved determinant chain in scope_chart_cover.md section3',
        'seconds':time.time()-start}
(base/'audit_torsion_global.json').write_text(json.dumps(result,indent=2)+'\n')
print('EXACT_ALL_ETA_TORSION_AUDIT_PASS',result['seconds'],'seconds',flush=True)
