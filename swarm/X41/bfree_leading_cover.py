# Last updated 2026-11-22 22:20 by X41 (Codex)
"""Leading-matrix rank certificates for implicit background resultants."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,fmpq_mat,Ordering
from affine_reduce import parse
from macaulay_degree import kernel_polynomials
from rur_newton import write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',choices=('r','z'),required=True);a=ap.parse_args();start=time.monotonic()
    value=6 if a.fixed=='r' else 1
    src=HERE/'runs/scaled_offset_bmodule_support.json.gz';d=json.loads(gzip.decompress(src.read_bytes()));names=d['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);G=parse(d['gcd'],c,names)
    pp=[parse(v['determinant'],c,names)/G for v in d['determinants'][:2]]
    pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
    def coeffs(f):return [pc.from_dict({ex[1:]:co for ex,co in f.to_dict().items() if int(ex[0])==j}) for j in range(int(f.degrees()[0])+1)]
    aa,bb=map(coeffs,pp);m,n=len(aa)-1,len(bb)-1;zero=pc.constant(0)
    rows=[[zero]*i+aa+[zero]*(n-i-1) for i in range(n)]+[[zero]*i+bb+[zero]*(m-i-1) for i in range(m)]
    pencilpath=HERE/'runs'/f'scaled_offset_resultant_bfree_{a.fixed}{value}.json.gz';pd=json.loads(gzip.decompress(pencilpath.read_bytes()))
    p=next(x for x in pd['pencils'] if x['pair']==[0,1]);u,v=p['row_dual'],p['column_dual'];size=len(rows)
    fixed=['r','z'].index(a.fixed);free=1-fixed;leading=[]
    for i,row in enumerate(rows):
        out=[]
        for j,f in enumerate(row):
            cs={int(ex[fixed]):co for ex,co in f.to_dict().items() if int(ex[free])==u[i]+v[j]}
            assert all(int(ex[free])<=u[i]+v[j] for ex in f.to_dict())
            out.append(fmpq_poly([cs.get(k,0) for k in range(max(cs,default=-1)+1)]))
        leading.append(out)
    target=p['global_degree_upper_bound']-p['degree'];assert target>0;selected=[];trials=[]
    points=[]
    for probe in (1,2,3,5,6,7):
        mm=fmpq_mat([[f(probe) for f in row] for row in leading]);rr,rank=mm.rref();det=mm.det() if rank==size else 0
        points.append({'value':probe,'rank':rank,'determinant':str(det)})
        print('LEADING_POINT',a.fixed,probe,'rank',rank,'size',size,flush=True)
    for degree in range(5):
        vectors,nrows,ncols,rank=kernel_polynomials(leading,degree)
        if vectors:
            M=fmpq_mat([[f(value) for f in vector] for vector in vectors]);red,rk=M.transpose().rref()
            indices=[next(j for j in range(red.ncols()) if red[i,j]) for i in range(rk)]
            selected=[vectors[j] for j in indices]
        trial={'degree':degree,'linear_rows':nrows,'linear_columns':ncols,'linear_rank':rank,'polynomial_kernel_vectors':len(vectors),'independent_at_point':len(selected)}
        trials.append(trial);print('KERNEL_TRIAL',a.fixed,trial,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if len(selected)>=target:break
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
    selected=selected[:target]
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':{q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in (src,pencilpath)},'fixed':a.fixed,'value':value,
      'source_pair':[0,1],'row_dual':u,'column_dual':v,'assignment_bound':p['global_degree_upper_bound'],'pencil_degree':p['degree'],
      'required_drop':target,'proven_drop':len(selected),'degree_bound_attained':len(selected)>=target,'trials':trials,
      'leading_matrix_point_ranks':points,
      'leading_kernel_vectors':[[list(map(str,f.coeffs())) for f in row] for row in selected],
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact polynomial right kernels imply determinant degree drop by nullity. Equality with a rational pencil certifies a unit leading coefficient over the corresponding local parameter ring; no full incidence finiteness alone.'}
    write_checkpoint(HERE/'runs'/f'bfree_leading_cover_{a.fixed}{value}.json.gz',out)
    print('COMPLETE',a.fixed,'attained',out['degree_bound_attained'],'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
