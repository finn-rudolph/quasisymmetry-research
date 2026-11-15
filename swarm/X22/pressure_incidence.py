"""Inspect pressure incidence tangent's normalized Killing rotation.

Exact Q. Imports reference layouts only. Writes X22 only.
"""
import argparse,json,sys,time
from pathlib import Path
from flint import fmpq_mat
from pressure_arithmetic import translation_qseed,rotation_qseed,qfields,qnull,hcat

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=11)
    ap.add_argument('--case',choices=['rotation','translation'],default='translation')
    args=ap.parse_args();start=time.time()
    S,X=(translation_qseed if args.case=='translation' else rotation_qseed)(args.level)
    W=fmpq_mat(S.nunk,S.nunk)
    for i in range(S.nunk):W[i,i]=1
    out,grad=qfields(S,X,W,full_gradient=True,verbose=True);A=out[1]
    assert out[0]==fmpq_mat(S.neq,1)
    N,rank=qnull(A)
    strain=fmpq_mat([[grad[3*i+j,k]+grad[3*j+i,k] for k in range(S.nunk)]
                     for i,j in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]])
    # For a rotational background the numerator derivative has a denominator
    # contribution; use the independently normalized strain formula instead.
    if args.case=='rotation':
        _,strain=qfields(S,X,W)
    SN=strain*N;V,srank=qnull(SN);T=N*V
    ec=next(j for j in range(N.ncols()) if any(SN[i,j] for i in range(6)))
    e=fmpq_mat([[N[i,ec]] for i in range(S.nunk)])
    out2,_=qfields(S,X,T,e,compute_strain=False,verbose=True);mixed=out2[3]
    M=hcat(A,mixed);rr,rm=M.rref()
    piv=[next(j for j in range(M.ncols()) if rr[i,j]) for i in range(rm)]
    C=fmpq_mat([[rr[i,S.nunk+j] for j in range(T.ncols())]
                for i,p in enumerate(piv) if p>=S.nunk])
    U,_=qnull(C);inc=T*U;rot=grad*inc
    rec=dict(arithmetic='exact Q',case=args.case,L=args.level,jacobian_rank=rank,
             mixed_rank=rm-rank,TN_dimension=T.ncols(),incidence_dimension=inc.ncols(),
             gradient_projection_rank=rot.rref()[1],seconds=time.time()-start)
    if args.case=='translation':
        assert all(rot[3*i+i,j]==0 for i in range(3) for j in range(rot.ncols()))
        assert all(rot[3*i+j,k]+rot[3*j+i,k]==0 for i in range(3) for j in range(3) for k in range(rot.ncols()))
        rec['skew_rows']=[[str(rot[k,j]) for j in range(rot.ncols())] for k in [7,2,3]]
    Path(f'swarm/X22/runs/pressure_incidence_{args.case}_L{args.level}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
