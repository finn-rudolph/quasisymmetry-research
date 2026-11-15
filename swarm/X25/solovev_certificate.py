"""Exact modular rank certificates for toroidal constant-I Solovev fields.
All writes in X25. Imported research implementations are read-only.
"""
from fractions import Fraction
from pathlib import Path
import argparse, hashlib, json, sys, time
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X18')
from seeds import Cart, scalar, diagnostics
from linearize import jacobian, directional


def seed(L, prime, *, a=1, c=2, I=1, R0=1, Rc=1, zc='1/2'):
    """psi=a(R^2-R0^2)^2+c R^2 z^2, P'=-(8a+2c), I constant."""
    S=Cart(L,p=prime); T=S.R; red,mul=T.red,T.mul
    one=T.zero();one[0]=1
    x=scalar(Rc,prime)*one;x[T.idx[(1,0,0)]]=1
    y=T.zero();y[T.idx[(0,1,0)]]=1
    z=scalar(zc,prime)*one;z[T.idx[(0,0,1)]]=1
    aa,cc,ii,r0sq,pp=(scalar(v,prime) for v in (a,c,I,Fraction(R0)**2,-8*Fraction(a)-2*Fraction(c)))
    q=red(mul(x,x)+mul(y,y));qi=T.inverse(q)
    radial=red(2*cc*z);azimuthal=red(ii*qi)
    B=[red(mul(radial,x)-mul(azimuthal,y)),red(mul(radial,y)+mul(azimuthal,x)),red(-4*aa*red(q-r0sq*one)-2*cc*mul(z,z))]
    psi=red(aa*mul(red(q-r0sq*one),red(q-r0sq*one))+cc*mul(q,mul(z,z)))
    pressure=red(pp*psi);pressure[0]=0
    cv=np.zeros(L+1,dtype=S.dt);cv[0]=int(pp)*int(ii)%prime
    dv=np.zeros(L+1,dtype=S.dt)
    return S,S.pack(pressure,B,cv,dv)


def pivots(M):
    A,r=M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--primes',default='40009,40031');ap.add_argument('--L',type=int,default=9)
    ap.add_argument('--c',default='2');ap.add_argument('--a',default='1');ap.add_argument('--I',default='1')
    ap.add_argument('--Rc',default='1');ap.add_argument('--zc',default='1/2');ap.add_argument('--output',default='solovev_rank')
    ap.add_argument('--replay',action='store_true');args=ap.parse_args()
    out=Path('swarm/X25/runs')/(args.output+'.json')
    records=[];parameters={k:getattr(args,k) for k in ('a','c','I','Rc','zc')}
    if args.replay:
        for rec in json.loads(out.read_text()):
            S,X=seed(rec['L'],rec['prime'],**rec['parameters']);A=jacobian(S,X)
            assert hashlib.sha256(A.astype('<i8').tobytes()).hexdigest()==rec['matrix_sha256']
            assert int(nmod_mat(A[np.ix_(rec['rows'],rec['columns'])].tolist(),rec['prime']).det())==rec['determinant_residue']
            print('REPLAY PASSED',rec['L'],rec['prime'],flush=True)
        return
    for p in map(int,args.primes.split(',')):
        t=time.time();S,X=seed(args.L,p,**parameters);dg=diagnostics(S,X)
        assert dg['residual_max']==0 and dg['G'] and any(dg['invariant_cross']) and dg['C0'] and any(dg['gradp0']),dg
        A=jacobian(S,X);rng=np.random.default_rng(25009)
        for _ in range(3):
            v=rng.integers(0,p,S.nunk,dtype=np.int64)
            assert np.array_equal(A@v%p,directional(S,X,v))
        cols=pivots(nmod_mat(A.tolist(),p));rows=pivots(nmod_mat(A[:,cols].T.tolist(),p))
        det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det());assert det
        rec=dict(L=args.L,prime=p,parameters=parameters,rank=len(cols),nullity=S.nunk-len(cols),rows_count=S.neq,columns_count=S.nunk,
                 determinant_residue=det,rows=rows,columns=cols,matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                 seed_checks=dg,dual_derivative_checks=3,seconds=round(time.time()-t,3))
        records.append(rec);out.write_text(json.dumps(records,indent=2)+'\n')
        print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns')}),flush=True)

if __name__=='__main__':main()
