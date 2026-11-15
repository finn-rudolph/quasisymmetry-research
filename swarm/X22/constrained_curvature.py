"""Exact Q second incidence curvature with the actual correction space.

Only writes X22. Reference imports are read-only. Run via swarm/sw run X22.
"""
import argparse
import json
import sys
import time
import hashlib
from pathlib import Path
from flint import fmpq, fmpq_mat

sys.path.insert(0, 'swarm/X19')
from directional import assemble, seed_polys, packq, qq, kernel, arrays


def readmat(data):
    return fmpq_mat([[fmpq(v) for v in row] for row in data])


def join(*matrices):
    return fmpq_mat([[a[i,j] for a in matrices for j in range(a.ncols())]
                     for i in range(matrices[0].nrows())])


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--level',type=int,default=11)
    ap.add_argument('--case',choices=['pitch','p2'],default='pitch')
    ap.add_argument('--audit',action='store_true')
    args=ap.parse_args(); L=args.level; start=time.time()
    record=json.loads(Path(f'swarm/X19/runs/{args.case}_curvature_L{L}.json').read_text())
    t,e1,s2,R=[readmat(record[k]) for k in ['tangent','mode_first_correction','symmetric_second','forcing']]
    S,terms,linear=assemble(L)
    data=[seed_polys(L,initial=i) for i in [(1,0),(0,1),'third']]
    x=list(map(qq,packq(S,data[0][0],data[0][1])))
    modes=[fmpq_mat([[qq(v)] for v in packq(S,d[2],d[3])]) for d in data]
    e=modes[2] if args.case=='pitch' else modes[0]*fmpq(23,120)+modes[1]
    A=fmpq_mat(S.neq,S.nunk)
    def hessian(v):
        M=fmpq_mat(S.neq,S.nunk)
        for (r,j,k),a in terms.items():
            a=qq(a);M[r,j]+=a*v[k,0];M[r,k]+=a*v[j,0]
        return M
    residual=[fmpq(0)]*S.neq; residual[0]=-1
    for (r,j,k),a in terms.items():
        a=qq(a); A[r,j]+=a*x[k]; A[r,k]+=a*x[j]
        residual[r]+=a*x[j]*x[k]
    for r,j,a in linear:
        A[r,j]+=a; residual[r]+=a*x[j]
    assert not any(residual)
    De=hessian(e);Dt=hessian(t)
    assert A*e==fmpq_mat(S.neq,1)
    assert A*t==fmpq_mat(S.neq,1)
    assert A*e1+De*t==fmpq_mat(S.neq,1)
    assert A*s2+Dt*t*fmpq(1,2)==fmpq_mat(S.neq,1)
    assert R==Dt*e1+De*s2
    for j,col in enumerate(S.cols):
        if col[0]=='u':assert not s2[j,0]
    strain=[]
    for comp in range(3):
      for other in range(comp,3):
       for mon in [m for m in S.R.mons if sum(m)<=1]:
        row=[fmpq(0)]*S.nunk
        for j,col in enumerate(S.cols):
         if col[0]!='u':continue
         mm=S.R.mons[col[3]]
         for cc,dd in [(comp,other),(other,comp)]:
          target=list(mon);target[dd]+=1
          if col[2]==cc and mm==tuple(target):row[j]+=fmpq(target[dd],2)
        strain.append(row)
    TN,rankT=kernel(fmpq_mat(arrays(A)+strain))
    assert TN.ncols()==3*L+14
    print('assembled and verified inputs',args.case,L,round(time.time()-start,2),flush=True)
    # ker J = TN plus the three explicit modes (accepted exact rank).
    # H(t,TN) is in im J, so three H(t,e_i) suffice.
    mixed=De*TN
    drift=join(*[Dt*v for v in modes])
    Q=De*e*fmpq(1,2)
    M=join(A,mixed,drift,Q,R)
    rr,rank=M.rref()
    piv=[next(j for j in range(M.ncols()) if rr[i,j]) for i in range(rank)]
    cut=[S.nunk,S.nunk+TN.ncols(),S.nunk+TN.ncols()+3,M.ncols()-1,M.ncols()]
    ranks=[sum(j<c for j in piv) for c in cut]
    rows=[i for i,p in enumerate(piv) if p>=S.nunk]
    rec=dict(arithmetic='exact Q',case=args.case,L=L,nunk=S.nunk,neq=S.neq,
             ranks=dict(zip(['J','J_plus_mode_mixed','actual_correction_space','plus_pure','plus_curvature'],ranks)),
             quotient_rows=[[str(rr[i,j]) for j in range(S.nunk,M.ncols())] for i in rows],
             verified_saved_linear_solves=True,seconds=time.time()-start)
    if args.audit:
        import numpy as np
        from vj import Stage
        from gaussian_certificate import cert
        audits=[]
        for p in [32009,40009]:
            def mod(M):
                return np.array([[int(M[i,j].p)%p*pow(int(M[i,j].q)%p,-1,p)%p
                                  for j in range(M.ncols())] for i in range(M.nrows())],dtype=np.int64)
            def vec(v):return mod(v)[:,0]
            Sm=Stage(L,p)
            xmod=vec(fmpq_mat([[a] for a in x]))
            zero=np.zeros(S.nunk,dtype=np.int64)
            linear_mod=Sm.jacobian(zero)
            assert np.array_equal(mod(A),Sm.jacobian(xmod))
            assert np.array_equal(mod(De),(Sm.jacobian(vec(e))-linear_mod)%p)
            assert np.array_equal(mod(Dt),(Sm.jacobian(vec(t))-linear_mod)%p)
            # The independent series-convolution assembly has integer sums
            # below 2^53 and matrix products below 2^63 at these sizes/primes.
            MM=mod(M)
            certificates=[cert(MM[:,:c],p) for c in cut]
            assert [q['rank'] for q in certificates]==ranks
            audits.append(dict(prime=p,all_J_and_two_Hessians_agree=True,certificates=certificates))
        rec['independent_modular_audits']=audits
        rec['seconds']=time.time()-start
    Path(f'swarm/X22/runs/constrained_{args.case}_L{L}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps({k:v for k,v in rec.items() if k not in ['quotient_rows','independent_modular_audits']}
                     |dict(audit_primes=[q['prime'] for q in rec.get('independent_modular_audits',[])])),flush=True)


if __name__=='__main__':main()
