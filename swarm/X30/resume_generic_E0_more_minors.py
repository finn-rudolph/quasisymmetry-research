"""Varied E0 4x4 minors, exact-Q determinant audit and modular forecast.

Each new minor omits the first two matrix rows. Original data is read-only.
"""
import gzip,itertools,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mod_mpoly_ctx,nmod_poly
t=time.time();base=Path('swarm/X30/runs');prime=32003
d=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex')
D=fmpz_mod_mpoly_ctx.get(('x','y'),prime,ordering='lex')
matrix=[[fmpq_mpoly(z,C) for z in row] for row in d['matrix']]
guards=[fmpq_mpoly(z,C) for z in d['guards']]
old=[fmpq_mpoly(r['poly'],C) for r in d['minors']]
projection=json.loads((base/'resume_generic_E0_mod_projection.json').read_text())
common=nmod_poly(projection['common_normalized_mod_ascending'],prime)
def determinant(A):
    A=[list(r) for r in A];prev=C.constant(1);sign=1
    for k in range(3):
        if not A[k][k]:
            possible=[i for i in range(k+1,4) if A[i][k]]
            if not possible:return C.constant(0)
            j=possible[0];A[k],A[j]=A[j],A[k];sign=-sign
        pv=A[k][k]
        for i in range(k+1,4):
            for j in range(k+1,4):
                A[i][j],r=divmod(pv*A[i][j]-A[i][k]*A[k][j],prev);assert not r
            A[i][k]=C.constant(0)
        prev=pv
    return sign*A[-1][-1]
def permutation_sum(A):
    total=C.constant(0)
    for perm in itertools.permutations(range(4)):
        s=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        term=C.constant(s)
        for i,j in enumerate(perm):term*=A[i][j]
        total+=term
    return total
def clean(f):
    original=f;powers=[]
    for g in guards:
        k=0
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q;k+=1
        powers.append(k)
    if not f:return f,powers,'1'
    den=math.lcm(*(int(c.q) for c in f.coeffs()))
    content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()))
    scale=C.constant(content)/C.constant(den);f/=scale
    restored=f*scale
    for g,k in zip(guards,powers):restored*=g**k
    assert restored==original
    return f,powers,str(scale)
def modular(f):
    return D.from_dict({m:int(c.p)%prime*pow(int(c.q),-1,prime)%prime for m,c in f.to_dict().items()})
records=[]
for ids in [(2,3,4,5),(2,3,6,7),(4,5,6,7)]:
    A=[matrix[i] for i in ids];raw=determinant(A);assert raw==permutation_sum(A)
    f,powers,content=clean(raw)
    rec={'rows':ids,'poly':str(f),'guard_powers':powers,'content':content,
         'degrees':list(map(int,f.degrees())),'terms':len(f),
         'determinant_verified_by_permutation_sum':True,'projection_records':[]}
    records.append(rec)
    print('EXACT_MINOR',ids,'degrees',f.degrees(),'terms',len(f),'seconds',time.time()-t,flush=True)
    blob=gzip.compress(json.dumps({'source':'resume_generic_E0module.json.gz','minors':records}).encode(),mtime=0)
    assert len(blob)<1900000;(base/'resume_generic_E0_more_minors.json.gz').write_bytes(blob)
    for old_idx in [1,2]:
        R=modular(old[old_idx]).resultant(modular(f),'x')
        if not R:
            print('ZERO_MOD_RESULTANT',old_idx,ids,flush=True);continue
        degree=int(R.degrees()[1]);valuation=int(min(m[1] for m in R.to_dict()))
        cs=[0]*(degree+1)
        for m,c in R.to_dict().items():assert not m[0];cs[m[1]]=int(c)
        H=nmod_poly(cs[valuation:],prime);common=common.gcd(H)
        rec['projection_records'].append({'old_minor':old_idx,'degree':degree,'valuation':valuation,
             'raw_mod_ascending':cs,'common_degree':common.degree()})
        print('PROJECT',old_idx,ids,'degree',degree,'valuation',valuation,'common',common.degree(),'seconds',time.time()-t,flush=True)
    out={'source':'resume_generic_E0module.json.gz','minors':records,'prime':prime,
         'common_normalized_mod_ascending':list(map(int,common.coeffs())),
         'evidence':'exact Q necessary minors and independent determinant audit; exact modular projection forecast only'}
    residual=common;removed=[]
    for g in [nmod_poly([-1,1],prime),nmod_poly([-2,5],prime)]:
        n=0
        while residual:
            q,r=divmod(residual,g)
            if r:break
            residual=q;n+=1
        removed.append(n)
    out.update(guard_multiplicities_y1_y2over5=removed,remaining_degree=residual.degree(),
               remaining_ascending=list(map(int,residual.coeffs())),seconds=time.time()-t)
    blob=gzip.compress(json.dumps(out).encode(),mtime=0)
    assert len(blob)<1900000;(base/'resume_generic_E0_more_minors.json.gz').write_bytes(blob)
    print('GUARD_STRIPPED_COMMON',residual.degree(),flush=True)
print('COMPLETE',time.time()-t,flush=True)
