# Last updated 2026-11-22 17:27 by X41 (Codex), parameter-input assistant
"""Exact univariate determinant pencils of the small conditional containers.
No GB. Bareiss determinant over Z[t], one exact line at a time; light RSS guard.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpz_poly,fmpq_mpoly_ctx,Ordering
from scipy.optimize import linear_sum_assignment
from schur import parse_generic

HERE=Path(__file__).resolve().parent


def determinant(matrix):
    M=[row[:] for row in matrix];n=len(M);prev=fmpz_poly([1]);sign=1
    for k in range(n-1):
        candidates=[(int(M[i][j].degree()),i,j) for i in range(k,n) for j in range(k,n) if M[i][j]]
        if not candidates:return fmpz_poly([])
        _,i,j=min(candidates)
        if i!=k:M[k],M[i]=M[i],M[k];sign=-sign
        if j!=k:
            for row in M:row[k],row[j]=row[j],row[k]
            sign=-sign
        pivot=M[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=pivot*M[i][j]-M[i][k]*M[k][j]
                value,remainder=divmod(numerator,prev);assert not remainder
                M[i][j]=value
        for i in range(k+1,n):M[i][k]=fmpz_poly([])
        prev=pivot
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('LIGHT_MEMORY_LIMIT')
    return sign*M[-1][-1]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',choices=('r','z'),default='r');ap.add_argument('--value',type=int,default=6)
    a=ap.parse_args();start=time.monotonic();source=HERE/'runs'/'conditional_macaulay.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    names=['r','z'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);fixed=names.index(a.fixed);free=1-fixed
    cache={}
    def convert(text):
        if text in cache:return cache[text]
        f=parse_generic(text,ctx,names);coeffs={};global_degree=int(f.degrees()[free]) if f else -100000
        for m,c in f.to_dict().items():
            assert int(c.q)==1;value=int(c.p)*a.value**m[fixed]
            coeffs[int(m[free])]=coeffs.get(int(m[free]),0)+value
        p=fmpz_poly([coeffs.get(i,0) for i in range(max(coeffs,default=0)+1)])
        cache[text]=(p,global_degree);return cache[text]
    records=[];common=None
    for family in data['certificates']:
        for item in family['selections']:
            matrix=[];weights=[]
            for row in item['matrix']:
                values=[convert(s) for s in row];matrix.append([v[0] for v in values]);weights.append([v[1] for v in values])
            ri,ci=linear_sum_assignment(weights,maximize=True);bound=sum(weights[i][j] for i,j in zip(ri,ci))
            det=determinant(matrix);assert det
            common=det if common is None else common.gcd(det)
            record={'family':family['kind'],'variant':item['variant'],'degree':int(det.degree()),
                    'global_degree_upper_bound':int(bound),'degree_bound_attained':int(det.degree())==int(bound),
                    'coefficients_ascending':list(map(str,det.coeffs()))}
            records.append(record)
            print('PENCIL',a.fixed,a.value,family['kind'],item['variant'],'DEGREE',det.degree(),'BOUND',bound,
                  'GCD_DEGREE',common.degree(),'SECONDS',round(time.monotonic()-start,3),
                  'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    assert common
    primitive=common/common.content();power=0
    while primitive and primitive[0]==0:primitive=primitive/fmpz_poly([0,1]);power+=1
    print('GCD_AFTER_VARIABLE_POWER',power,'DEGREE',primitive.degree(),'POLY',str(primitive) if primitive.degree()<10 else 'saved',flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'fixed_parameter':a.fixed,
      'fixed_value':a.value,'free_parameter':names[free],'pencils':records,'gcd_coefficients_ascending':list(map(str,common.coeffs())),
      'gcd_variable_power':power,'gcd_remaining_degree':int(primitive.degree()),
      'scope':'Exact one-line polynomial determinants. A gcd specialization rules out nonvertical common factors only with global degree preservation; upper bounds and attainment are recorded separately.'}
    path=HERE/'runs'/f'macaulay_pencil_{a.fixed}{a.value}.json.gz';encoded=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(encoded)<1900000;path.write_bytes(encoded)
    print('DONE SECONDS',round(time.monotonic()-start,3),'BYTES',len(encoded),'SHA256',hashlib.sha256(encoded).hexdigest(),flush=True)


if __name__=='__main__':main()
