"""Full rational-seed Jacobian ranks, certified by modular minors.

A nonzero minor is an exact characteristic-zero lower bound. Its equality
with any proposed geometric upper bound is asserted only in theorem.md
after that bound is proved. Writes only X18/runs.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from seeds import seed,scaled_seed,diagnostics
from linearize import jacobian,directional


def pivots(M):
    A,r=M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--levels',default='7,8,9,10,11,12')
    ap.add_argument('--primes',default='32003')
    ap.add_argument('--cases',default='rotation')
    ap.add_argument('--output',default='rank_certificates')
    args=ap.parse_args();records=[]
    cases={'rotation':dict(c=2),'screw':dict(c=2,h=1),'scaled':dict(c=1),
           'generic':dict(c=2,h='1/2',a='3/2',b='1/3',z0='1/5')}
    for L in map(int,args.levels.split(',')):
        for name in args.cases.split(','):
            for p in map(int,args.primes.split(',')):
                t0=time.time();maker=scaled_seed if name=='scaled' else seed
                S,X=maker(L,p,**cases[name]);dg=diagnostics(S,X)
                assert dg['residual_max']==0,dg
                assert dg['G'] and any(dg['invariant_cross']),dg
                A=jacobian(S,X)
                rng=np.random.default_rng(731+L)
                v=rng.integers(0,p,S.nunk,dtype=np.int64)
                assert np.array_equal(A@v%p,directional(S,X,v))
                # Top blocks admit an independent exact finite-difference test.
                for lev in [L-1,L]:
                    for col in S.level_cols(lev)[::max(1,len(S.level_cols(lev))//5)]:
                        Y=X.copy();Y[col]=(Y[col]+1)%p
                        assert np.array_equal((S.residual(Y)-S.residual(X))%p,A[:,col])
                M=nmod_mat(A.tolist(),p);cols=pivots(M)
                rows=pivots(nmod_mat(A[:,cols].T.tolist(),p))
                det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det())
                assert det and len(rows)==len(cols)
                # The two-level fiber dimension uses only exact linear blocks.
                rh=np.where(S.rowlev>=L-1)[0];ch=np.where(S.collev>=L-1)[0]
                highrank=nmod_mat(A[np.ix_(rh,ch)].tolist(),p).rank()
                fiber_dim=len(ch)-highrank
                rec=dict(L=L,case=name,parameters=cases[name],prime=p,
                         rows_count=S.neq,columns_count=S.nunk,rank=len(cols),
                         nullity=S.nunk-len(cols),predicted_nullity=5*L+13,
                         two_level_fiber_dim=fiber_dim,
                         determinant_residue=det,rows=rows,columns=cols,
                         matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                         seed_checks=dg,dual_derivative_agrees=True,
                         top_affine_checks=True,seconds=round(time.time()-t0,4))
                records.append(rec)
                Path(f'swarm/X18/runs/{args.output}.json').write_text(json.dumps(records,indent=2)+'\n')
                print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns','seed_checks')}),flush=True)


if __name__=='__main__':main()
