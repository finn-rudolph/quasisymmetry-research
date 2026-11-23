# Last updated 2026-11-22 22:30 by X41 (Codex)
"""Exact polynomial determinant identity from a proved evaluation bound.

Only the leading coefficient of an implicit Sylvester determinant is evaluated.
Vanishing at more than its polynomial degree bound is a Q identity, not a
sample-based geometric conclusion.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,fmpq_mat,Ordering
from affine_reduce import parse
from rur_newton import write_checkpoint
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();src=HERE/'runs/scaled_offset_bmodule_support.json.gz'
    pencilpath=HERE/'runs/scaled_offset_resultant_bfree_r6.json.gz'
    d=json.loads(gzip.decompress(src.read_bytes()));names=d['names']
    assert names==['A','r','z']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);G=parse(d['gcd'],c,names)
    pp=[parse(v['determinant'],c,names)/G for v in d['determinants'][:2]]
    pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
    def coeffs(f):
        return [pc.from_dict({ex[1:]:co for ex,co in f.to_dict().items() if int(ex[0])==j}) for j in range(int(f.degrees()[0])+1)]
    aa,bb=map(coeffs,pp);m,n=len(aa)-1,len(bb)-1;zero=pc.constant(0)
    rows=[[zero]*i+aa+[zero]*(n-i-1) for i in range(n)]+[[zero]*i+bb+[zero]*(m-i-1) for i in range(m)]
    pd=json.loads(gzip.decompress(pencilpath.read_bytes()))
    p=next(x for x in pd['pencils'] if x['pair']==[0,1]);u,v=p['row_dual'],p['column_dual'];size=len(rows)
    assert sum(u)+sum(v)==p['global_degree_upper_bound']==380
    leading=[]
    for i,row in enumerate(rows):
        out=[]
        for j,f in enumerate(row):
            cs={int(ex[0]):co for ex,co in f.to_dict().items() if int(ex[1])==u[i]+v[j]}
            assert all(int(ex[1])<=u[i]+v[j] for ex in f.to_dict())
            out.append(fmpq_poly([cs.get(k,0) for k in range(max(cs,default=-1)+1)]))
        leading.append(out)
    row_bounds=[max(int(f.degree()) for f in row) for row in leading]
    assert min(row_bounds)>=0
    degree_bound=sum(row_bounds);evaluations=[]
    print('DETERMINANT_IDENTITY_BOUND',degree_bound,'matrix_size',size,'sylvester_degrees',m,n,flush=True)
    for point in range(degree_bound+1):
        matrix=fmpq_mat([[f(point) for f in row] for row in leading]);det=matrix.det()
        assert not det,('NONZERO_LEADING_DETERMINANT',point,str(det))
        evaluations.append({'r':point,'determinant':'0'})
        if point%25==0:print('EXACT_ZERO',point,'of',degree_bound,'seconds',round(time.monotonic()-start,3),flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':{q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in (src,pencilpath)},
      'source_pair':[0,1],'row_dual':u,'column_dual':v,'assignment_bound':380,'sylvester_size':size,
      'leading_matrix':[[list(map(str,f.coeffs())) for f in row] for row in leading],
      'leading_determinant_degree_bound':degree_bound,'row_degree_bounds':row_bounds,
      'evaluations':evaluations,'leading_determinant_identically_zero':True,
      'corrected_global_z_degree_bound':379,'r6_pencil_degree':p['degree'],
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact Q identity det(N0(r))=0 by polynomial degree and distinct exact evaluations. Hence Res_A(primitive d0,primitive d1) has z-degree at most379; the existing r6 and r5 degree379 pencils attain this bound.'}
    assert p['degree']==379
    write_checkpoint(HERE/'runs/bfree_leading_identity.json.gz',out)
    print('CERTIFICATE_COMPLETE','global_z_degree',379,'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
