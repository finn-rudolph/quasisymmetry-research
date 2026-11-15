"""Independent factorial assembly audit of the k²=1/11 rank certificates."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/X12')
from rational import assemble
from profiles_resonance_ranks import algebraic_data,at_prime,roots11,Stage,nullspace,modq

def main():
    t=time.time();L=11;p=65521;k=roots11(p)[0]
    S=Stage(L,p);X,e=at_prime(S,algebraic_data(L),k)
    layout,terms,linear=assemble(L)
    assert layout.cols==S.cols and layout.rows==S.rows
    J=np.zeros((S.neq,S.nunk),dtype=np.int64);D=J.copy();R=np.zeros(S.neq,dtype=np.int64);Q=R.copy()
    for (r,i,j),value in terms.items():
        a=modq(value,p)
        J[r,i]=(int(J[r,i])+a*int(X[j]))%p
        J[r,j]=(int(J[r,j])+a*int(X[i]))%p
        D[r,i]=(int(D[r,i])+a*int(e[j]))%p
        D[r,j]=(int(D[r,j])+a*int(e[i]))%p
        R[r]=(int(R[r])+a*int(X[i])*int(X[j]))%p
        Q[r]=(int(Q[r])+a*int(e[i])*int(e[j]))%p
    for r,j,a in linear:
        J[r,j]=(int(J[r,j])+a)%p;R[r]=(int(R[r])+a*int(X[j]))%p
    R[0]=(R[0]-1)%p
    assert not np.any(R)
    assert not np.any((J@e)%p)
    assert np.array_equal(J,S.jacobian(X))
    assert np.array_equal(D,(S.jacobian(e)-S.jacobian(np.zeros_like(e)))%p)
    assert np.array_equal(Q,((D@e)%p)*pow(2,-1,p)%p)
    print('independent all-column J/H and residual check passed',len(terms),flush=True)
    V=nullspace(J,p)
    strain=np.array([np.asarray(S.strain(V[:,j]))[:,0] for j in range(V.shape[1])],dtype=np.int64).T
    T=(V@nullspace(strain,p))%p
    mixed=(D@T)%p
    mats={'jacobian':J,'pure':np.column_stack((J,Q)),
          'mixed':np.column_stack((J,mixed)),
          'mixed_plus_pure':np.column_stack((J,mixed,Q))}
    records=json.loads(Path('swarm/X19/runs/profiles_resonance_ranks.json').read_text())
    rec=next(v for v in records if v['L']==L and v['prime']==p and v['k_mod_p']==k)
    minors={}
    for name,A in mats.items():
        cert=rec['certificates'][name]
        assert hashlib.sha256(np.asarray(A,dtype='<i8').tobytes()).hexdigest()==cert['matrix_sha256']
        det=int(nmod_mat(A[np.ix_(cert['rows'],cert['cols'])].tolist(),p).det())
        assert det==cert['determinant_mod_p'] and det!=0
        minors[name]={'rank_lower_bound':len(cert['rows']),'determinant_mod_p':det}
    out={'L':L,'prime':p,'k_mod_p':k,'independent_bilinear_terms':len(terms),
         'independent_linear_terms':len(linear),'all_jacobian_columns_agree':True,
         'all_mode_hessian_columns_agree':True,'seed_residual_zero':True,
         'mode_residual_zero':True,'pure_quadratic_forcing_agrees':True,
         'saved_matrix_hashes_and_minors_reproduced':minors,'seconds':round(time.time()-t,3)}
    Path('swarm/X19/runs/profiles_resonance_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)
if __name__=='__main__':main()
