"""Exact Q quadratic obstruction modulo ALL symmetric mixed corrections.

Three rotation modes; TN is cut out by strain through degree one, since
base strain alone misses one of the three exceptional directions.
"""
import argparse,json,sys,time
from pathlib import Path
from flint import fmpq,fmpq_mat
sys.path.insert(0,'swarm/X12')
from rational import assemble
from rotation_seed import seed_polys
from gaussian import packq

def qq(x):return fmpq(x.numerator,x.denominator)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=10);args=ap.parse_args();L=args.level;t=time.time()
    S,terms,linear=assemble(L);data=[seed_polys(L,initial=mode) for mode in [(1,0),(0,1),'third']]
    x=list(map(qq,packq(S,data[0][0],data[0][1])));vs=[list(map(qq,packq(S,d[2],d[3]))) for d in data]
    A=fmpq_mat(S.neq,S.nunk);D=[fmpq_mat(S.neq,S.nunk) for _ in vs]
    for (r,j,k),val in terms.items():
        a=qq(val);A[r,j]+=a*x[k];A[r,k]+=a*x[j]
        for i,v in enumerate(vs):D[i][r,j]+=a*v[k];D[i][r,k]+=a*v[j]
    for r,j,a in linear:A[r,j]+=a
    for v in vs:assert A*fmpq_mat([[a] for a in v])==fmpq_mat(S.neq,1)
    print('assembled and verified modes',L,round(time.time()-t,3),flush=True)
    # All Cartesian symmetric-gradient coefficients of degree <=1.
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
    AT=fmpq_mat([[A[i,j] for j in range(S.nunk)] for i in range(S.neq)]+strain)
    rr,r=AT.rref();piv=[next(j for j in range(S.nunk) if rr[i,j]) for i in range(r)];free=[j for j in range(S.nunk) if j not in piv]
    T=fmpq_mat(S.nunk,len(free))
    for k,j in enumerate(free):
        T[j,k]=1
        for i,jp in enumerate(piv):T[jp,k]=-rr[i,j]
    assert len(free)==3*L+14 and A*T==fmpq_mat(S.neq,len(free))
    expected=S.nunk-(3*L+17)
    rankA=A.rref()[1];assert rankA==expected
    mixed=[d*T for d in D];pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)];Qs=[]
    for i,j in pairs:
        value=D[i]*fmpq_mat([[a] for a in vs[j]])
        if i==j:value=value*fmpq(1,2)
        Qs.append(value)
    basecols=S.nunk+3*len(free)
    M=fmpq_mat([[A[i,j] for j in range(S.nunk)]+[m[i,j] for m in mixed for j in range(len(free))]+[q[i,0] for q in Qs] for i in range(S.neq)])
    rr,rank=M.rref();piv2=[next(j for j in range(M.ncols()) if rr[i,j]) for i in range(rank)]
    quadrows=[[str(rr[i,basecols+j]) for j in range(6)] for i,p in enumerate(piv2) if p>=basecols]
    rankbase=rank-len(quadrows)
    rec=dict(L=L,arithmetic='exact Q fmpq_mat',jacobian_rank=rankA,nullity=S.nunk-rankA,
             TN_dimension=len(free),mixed_union_rank=rankbase-rankA,quadratic_quotient_rank=len(quadrows),
             quadratic_monomials=['a^2','a*b','a*c','b^2','b*c','c^2'],quadratic_conditions=quadrows,seconds=time.time()-t)
    Path(f'swarm/X17/runs/rotation_quadratic_L{L}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
