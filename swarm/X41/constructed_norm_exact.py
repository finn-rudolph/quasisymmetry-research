# Last updated 2026-11-22 22:59 by X41 (Codex)
"""Exact bivariate determinant of the global rank-nine obstruction pencil.

One fixed lambda per run; interpolation is a separate certified operation.
Use the heavy slot or cluster. No inference follows from a resource stop.
"""
import argparse,hashlib,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering,fmpq_mat
from affine_reduce import parse
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent

def determinant(matrix,ctx,verbose=True):
    M=[row[:] for row in matrix];n=len(M);previous=ctx.constant(1);sign=1;steps=[]
    for k in range(n-1):
        choices=[(int(M[i][j].total_degree()),len(M[i][j]),i,j) for i in range(k,n) for j in range(k,n) if M[i][j]]
        if not choices:return ctx.constant(0),steps
        _,_,i,j=min(choices)
        if i!=k:M[k],M[i]=M[i],M[k];sign=-sign
        if j!=k:
            for row in M:row[k],row[j]=row[j],row[k]
            sign=-sign
        pivot=M[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=pivot*M[i][j]-M[i][k]*M[k][j]
                value,remainder=divmod(numerator,previous);assert not remainder
                M[i][j]=value
        for i in range(k+1,n):M[i][k]=ctx.constant(0)
        previous=pivot
        record={'step':k,'pivot_degrees':list(map(int,pivot.degrees())),'pivot_terms':len(pivot),
          'maximum_entry_terms':max(len(f) for row in M for f in row),'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        steps.append(record)
        if verbose:print('BAREISS',record,flush=True)
    return sign*M[-1][-1],steps

def evaluate(f,r,z):return sum(c*r**m[0]*z**m[1] for m,c in f.to_dict().items())
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--lambda-value',type=int,default=0);ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=ctx.gens();start=time.monotonic()
    if a.self_test:
        d,_=determinant([[r,z],[r*r,z*z]],ctx,False);assert d==r*z*z-r*r*z
        d,_=determinant([[ctx.constant(0),r],[z,ctx.constant(1)]],ctx,False);assert d==-r*z
        d,_=determinant([[r,z],[2*r,2*z]],ctx,False);assert not d
        print('SELFTEST_PASS','Bareiss_with_row_column_swaps','rank_drop',flush=True);return
    src=HERE/'runs/constructed_matrix_content.json.gz';data=read_checkpoint(src)
    matrices=[[[parse(s,ctx,['r','z']) for s in row] for row in item['integer_matrix']] for item in data['matrices']]
    M=[[matrices[0][i][j]+a.lambda_value*matrices[1][i][j] for j in range(9)] for i in range(9)]
    print('BEGIN','lambda',a.lambda_value,'source_terms',sum(len(f) for row in M for f in row),flush=True)
    d,steps=determinant(M,ctx);assert d
    for j,rec in enumerate(data['degree_bounds_after']):
        assert int(d.degrees()[j])<=rec['bound']
    # Independent exact scalar determinant controls of assembly/sign.
    controls=[]
    for rv,zv in ((5,1),(6,1),(-1,2)):
        q=fmpq_mat([[evaluate(f,rv,zv) for f in row] for row in M]).det()
        assert evaluate(d,rv,zv)==q
        controls.append({'r':rv,'z':zv,'determinant':str(q)})
    rest=d;removed=[]
    for guard in (r,r+6,r-2):
        exponent=0
        while rest:
            quo,rem=divmod(rest,guard)
            if rem:break
            rest=quo;exponent+=1
        removed.append({'factor':str(guard),'exponent':exponent})
    check=rest
    for item in removed:check*=parse(item['factor'],ctx,['r','z'])**item['exponent']
    assert check==d
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'lambda_value':a.lambda_value,
      'determinant':str(d),'determinant_degrees':list(map(int,d.degrees())),'determinant_terms':len(d),
      'guard_factor_divisions':removed,'after_guard_divisions':str(rest),
      'after_guard_degrees':list(map(int,rest.degrees())),'after_guard_terms':len(rest),
      'steps':steps,'independent_scalar_controls':controls,'seconds':time.monotonic()-start,
      'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact Q determinant for one lambda; common-root parameter criterion needs all10 coefficients or equivalent evaluations, with common normalization retained. Raw determinant is preserved for interpolation; individual guard factor orders need not be uniform in lambda.'}
    tag='m'+str(-a.lambda_value) if a.lambda_value<0 else str(a.lambda_value)
    write_checkpoint(HERE/'runs'/f'constructed_norm_exact_lambda{tag}.json.gz',out)
    print('CERTIFICATE_COMPLETE','lambda',a.lambda_value,'degree',out['determinant_degrees'],'terms',len(d),'guard_factors',removed,
      'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
