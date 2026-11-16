"""Independent sparse-coefficient and sampled determinant audit.

This is explicitly NOT a full multivariate identity certificate. The
source module identities have a separate exact-Q audit.
"""
import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mod_mpoly,fmpz_mod_mpoly_ctx,nmod_mat
t=time.time();base=Path('swarm/X30/runs');prime=32003
d=json.loads(gzip.decompress((base/'resume_generic_module.json.gz').read_bytes()))
Q=fmpq_mpoly_ctx.get(('w','x','y'),ordering='lex')
C=fmpz_mod_mpoly_ctx.get(('w','x','y'),prime,ordering='lex')
def coefficient_list(text):
    f=fmpq_mpoly(text,Q);expected={}
    for m,c in f.to_dict().items():
        v=int(c.p)%prime*pow(int(c.q),-1,prime)%prime
        if v:expected[m]=v
    # The producer's FLINT modular import must agree with independent
    # arbitrary-precision rational parsing and explicit coefficient reduction.
    imported={m:int(c) for m,c in fmpz_mod_mpoly(text,C).to_dict().items() if int(c)}
    assert imported==expected
    return list(expected.items())
matrix=[[coefficient_list(s) for s in r] for r in d['matrix']]
guards=[coefficient_list(s) for s in d['guard_factors']]
sets=[[0,1,2,5,6,4],[1,2,3,6,7,4],[2,3,4,7,8,9],[0,5,10,1,6,11],[0,1,2,5,6,7]]
records=[]
for ids in sets:
    path=base/('resume_generic_minor_'+'_'.join(map(str,ids))+'_p32003.json.gz')
    rec=json.loads(gzip.decompress(path.read_bytes()));assert rec['rows']==ids and rec['prime']==prime
    rec['coefficients']=coefficient_list(rec['determinant']);records.append(rec)
allpolys=[f for row in matrix for f in row]+guards+[rec['coefficients'] for rec in records]
maxdeg=[max(m[j] for f in allpolys for m,c in f) for j in range(3)]
def evaluate(f,powers):
    return sum(c*powers[0][m[0]]*powers[1][m[1]]*powers[2][m[2]] for m,c in f)%prime
checked=[]
for k in range(1,100):
    point=[k%7-3,k+1,2*k+3]
    powers=[[pow(v,j,prime) for j in range(md+1)] for v,md in zip(point,maxdeg)]
    gv=[evaluate(f,powers) for f in guards]
    if not all(gv):continue
    M=[[evaluate(f,powers) for f in r] for r in matrix]
    for rec in records:
        actual=int(nmod_mat([M[i] for i in rec['rows']],prime).det())
        expected=evaluate(rec['coefficients'],powers)
        for g,e in zip(gv,rec['removed_guard_powers']):expected=expected*pow(g,e,prime)%prime
        assert actual==expected,(point,rec['rows'],actual,expected)
    checked.append(point)
    if len(checked)==21:break
assert len(checked)==21
out={'passed':True,'prime':prime,'source_coefficient_dictionary_checks':90,
     'minor_coefficient_dictionary_checks':5,'points_wxy':checked,
     'determinants_checked':105,'seconds':time.time()-t,
     'evidence':'independent exact finite-field point checks only, NOT full multivariate determinant identity certificate'}
(base/'resume_generic_minor_samples.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
