"""Exact rational mixed-Hessian rank audit at the Gaussian stage-10 jet."""
import json,sys,time
from pathlib import Path
from flint import fmpq,fmpq_mat
sys.path.insert(0,'swarm/X12')
from rational import assemble
from gaussian import seed_polys,packq

def qq(x):return fmpq(x.numerator,x.denominator)
def main():
    t=time.time();L=10;S,terms,linear=assemble(L);chi,K,f,v=seed_polys(L)
    x=list(map(qq,packq(S,chi,K)));vv=list(map(qq,packq(S,f,v)))
    A=fmpq_mat(S.neq,S.nunk);D=fmpq_mat(S.neq,S.nunk);c=fmpq_mat(S.neq,1)
    for (r,j,k),val in terms.items():
        a=qq(val);A[r,j]+=a*x[k];A[r,k]+=a*x[j];D[r,j]+=a*vv[k];D[r,k]+=a*vv[j];c[r,0]+=a*vv[j]*vv[k]
    for r,j,a in linear:A[r,j]+=a
    print('assembled',S.neq,S.nunk,round(time.time()-t,3),flush=True)
    # The base xy strain vanishes exactly on T N_L inside ker J_L.
    strain=[fmpq(0)]*S.nunk
    for j,col in enumerate(S.cols):
        if col[0]=='u' and col[1]==2:
            m=S.R.mons[col[3]]
            if (col[2]==0 and m==(0,1,0)) or (col[2]==1 and m==(1,0,0)):strain[j]=fmpq(1,2)
    AT=fmpq_mat([[A[i,j] for j in range(S.nunk)] for i in range(S.neq)]+[strain])
    rr,r=AT.rref();print('TN rational rref rank',r,round(time.time()-t,3),flush=True)
    piv=[next(j for j in range(S.nunk) if rr[i,j]) for i in range(r)];free=[j for j in range(S.nunk) if j not in piv]
    T=fmpq_mat(S.nunk,len(free))
    for k,j in enumerate(free):
        T[j,k]=1
        for i,jp in enumerate(piv):T[jp,k]=-rr[i,j]
    assert A*T==fmpq_mat(S.neq,len(free));assert len(free)==44
    DT=D*T
    M=fmpq_mat([[A[i,j] for j in range(S.nunk)]+[DT[i,j] for j in range(len(free))]+[c[i,0]] for i in range(S.neq)])
    rr,rank=M.rref();print('mixed augmented rational rref rank',rank,round(time.time()-t,3),flush=True)
    piv2=[next(j for j in range(M.ncols()) if rr[i,j]) for i in range(rank)]
    rc=rank-(M.ncols()-1 in piv2);assert rc==749 and rank==750
    rec=dict(L=L,jacobian_rank=735,TN_augmented_rank=r,TN_dimension=len(free),mixed_rank=rc-735,
             mixed_augmented_rank=rank-735,pure_forcing_outside_mixed=True,arithmetic='exact Q fmpq_mat',seconds=time.time()-t)
    Path('swarm/X17/runs/mixed_rational.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
