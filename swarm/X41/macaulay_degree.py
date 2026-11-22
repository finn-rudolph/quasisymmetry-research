# Last updated 2026-11-22 17:31 by X41 (Codex), parameter-input assistant
"""Exact degree-drop witnesses for polynomial Macaulay determinants; no GB.

Hungarian dual weights expose the leading coefficient matrix. Polynomial
right-kernel vectors are found by small rational coefficient linear systems.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,fmpq_poly,Ordering
from scipy.optimize import linear_sum_assignment
from schur import parse_generic

HERE=Path(__file__).resolve().parent

def dual(weights):
    ri,ci=linear_sum_assignment(weights,maximize=True); n=len(weights)
    match=dict(zip(map(int,ri),map(int,ci)));v=[0]*n
    for _ in range(n):
        changed=False
        for i in range(n):
            j0=match[i];w0=weights[i][j0]
            for j in range(n):
                if weights[i][j]<0:continue
                lower=v[j0]+weights[i][j]-w0
                if lower>v[j]:v[j]=lower;changed=True
        if not changed:break
    u=[weights[i][match[i]]-v[match[i]] for i in range(n)]
    assert all(u[i]+v[j]>=weights[i][j] for i in range(n) for j in range(n) if weights[i][j]>=0)
    assert sum(u)+sum(v)==sum(weights[i][match[i]] for i in range(n))
    return u,v

def kernel_polynomials(matrix,degree):
    n=len(matrix);maxdeg=max(int(p.degree()) for row in matrix for p in row)
    rows=n*(maxdeg+degree+1); cols=n*(degree+1)
    M=fmpq_mat(rows,cols)
    for i,row in enumerate(matrix):
        for j,p in enumerate(row):
            for k,c in enumerate(p.coeffs()):
                if not c:continue
                for d in range(degree+1):M[i*(maxdeg+degree+1)+k+d,j*(degree+1)+d]=c
    red,rank=M.rref();pivots=[next(j for j in range(cols) if red[i,j]) for i in range(rank)]
    vectors=[]
    for free in sorted(set(range(cols))-set(pivots)):
        vec=[fmpq(0)]*cols;vec[free]=fmpq(1)
        for i,piv in enumerate(pivots):vec[piv]=-red[i,free]
        polys=[fmpq_poly(vec[j*(degree+1):(j+1)*(degree+1)]) for j in range(n)]
        assert all(not sum((p*q for p,q in zip(row,polys)),fmpq_poly([])) for row in matrix)
        vectors.append(polys)
    return vectors,rows,cols,rank

def main():
    start=time.monotonic();source=HERE/'runs'/'conditional_macaulay.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);cache={};reports=[]
    for family in data['certificates']:
        for item in family['selections']:
            matrix=[]
            for row in item['matrix']:
                values=[]
                for text in row:
                    if text not in cache:cache[text]=parse_generic(text,ctx,['r','z'])
                    values.append(cache[text])
                matrix.append(values)
            weights=[[int(p.degrees()[1]) if p else -100000 for p in row] for row in matrix]
            u,v=dual(weights);n=len(matrix);leading=[]
            for i,row in enumerate(matrix):
                target=[]
                for j,p in enumerate(row):
                    coeff={int(m[0]):c for m,c in p.to_dict().items() if m[1]==u[i]+v[j]}
                    target.append(fmpq_poly([coeff.get(k,0) for k in range(max(coeff,default=-1)+1)]))
                leading.append(target)
            selected=[]
            for degree in range(5):
                vectors,nrows,ncols,rank=kernel_polynomials(leading,degree)
                if vectors:
                    point=fmpq_mat([[p(6) for p in vec] for vec in vectors]);rr,rk=point.transpose().rref()
                    indices=[next(j for j in range(rr.ncols()) if rr[i,j]) for i in range(rk)]
                    selected=[vectors[j] for j in indices]
                print('LEADING_KERNEL',family['kind'],item['variant'],'DEGREE',degree,'LINEAR_SIZE',nrows,ncols,
                      'RANK',rank,'POLY_VECTORS',len(vectors),'INDEPENDENT_AT_6',len(selected),flush=True)
                if len(selected)>=2:break
                if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('LIGHT_MEMORY_LIMIT')
            assert len(selected)>=2,'No degree-drop certificate within tested polynomial degree'
            selected=selected[:2]
            reports.append({'family':family['kind'],'variant':item['variant'],'row_weights':u,'column_weights':v,
                'assignment_bound':sum(u)+sum(v),'proven_bound':sum(u)+sum(v)-2,
                'kernel_coefficients_ascending':[[list(map(str,p.coeffs())) for p in vec] for vec in selected],
                'independence_specialization':{'r':'6','rank':2}})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'certificates':reports,
       'proof':'N(t)=diag(t^u) M(r,1/t) diag(t^v) is polynomial, det N=t^(sum u+sum v) det M(r,1/t). Its constant matrix has two independent polynomial right-kernel vectors over Q(r), hence rank at most n-2. Multilinearity of determinant gives t^2|det N, so deg_z det M <= sum u+sum v-2.'}
    encoded=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    path=HERE/'runs'/'macaulay_degree.json.gz';path.write_bytes(encoded)
    print('DONE',len(encoded),'SHA256',hashlib.sha256(encoded).hexdigest(),'SECONDS',round(time.monotonic()-start,3),
          'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
