"""Exact Q quotient Hessian at X17's rotational exceptional seed.

Run only with swarm/sw run X19. Imports from reference lanes are read-only.
"""
import argparse
import json
import sys
import time
from pathlib import Path
from flint import fmpq, fmpq_mat

sys.path.insert(0, 'swarm/X17')
sys.path.insert(0, 'swarm/X12')
from rational import assemble
from rotation_seed import seed_polys
from gaussian import packq


def qq(x):
    return fmpq(x.numerator, x.denominator)


def kernel(A):
    rr, rank = A.rref()
    piv = [next(j for j in range(A.ncols()) if rr[i,j]) for i in range(rank)]
    free = [j for j in range(A.ncols()) if j not in piv]
    T = fmpq_mat(A.ncols(), len(free))
    for k,j in enumerate(free):
        T[j,k] = 1
        for i,jp in enumerate(piv):
            T[jp,k] = -rr[i,j]
    assert A*T == fmpq_mat(A.nrows(), len(free))
    return T, rank


def arrays(A):
    return [[str(A[i,j]) for j in range(A.ncols())] for i in range(A.nrows())]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--level', type=int, default=10)
    ap.add_argument('--pitch-curvature', action='store_true')
    ap.add_argument('--p2', action='store_true', help='Use P2 instead of log in final curvature test')
    args = ap.parse_args()
    L = args.level
    name='p2' if args.p2 else 'pitch'
    start = time.time()
    S, terms, linear = assemble(L)
    data = [seed_polys(L, initial=i) for i in [(1,0),(0,1),'third']]
    x = list(map(qq, packq(S,data[0][0],data[0][1])))
    vs = [list(map(qq,packq(S,d[2],d[3]))) for d in data]
    A = fmpq_mat(S.neq, S.nunk)
    D = [fmpq_mat(S.neq,S.nunk) for _ in vs]
    residual = [fmpq(0) for _ in range(S.neq)]
    residual[0] = -1
    for (r,j,k),val in terms.items():
        a = qq(val)
        residual[r] += a*x[j]*x[k]
        A[r,j] += a*x[k]
        A[r,k] += a*x[j]
        for i,v in enumerate(vs):
            D[i][r,j] += a*v[k]
            D[i][r,k] += a*v[j]
    for r,j,a in linear:
        A[r,j] += a
        residual[r] += a*x[j]
    assert not any(residual)
    for v in vs:
        assert A*fmpq_mat([[a] for a in v]) == fmpq_mat(S.neq,1)
    strain = []
    for comp in range(3):
        for other in range(comp,3):
            for mon in [m for m in S.R.mons if sum(m)<=1]:
                row = [fmpq(0)]*S.nunk
                for j,col in enumerate(S.cols):
                    if col[0] != 'u':
                        continue
                    mm = S.R.mons[col[3]]
                    for cc,dd in [(comp,other),(other,comp)]:
                        target = list(mon)
                        target[dd] += 1
                        if col[2] == cc and mm == tuple(target):
                            row[j] += fmpq(target[dd],2)
                strain.append(row)
    AT = fmpq_mat(arrays(A)+strain)
    T, rankT = kernel(AT)
    assert T.ncols() == 3*L+14
    rankA = A.rref()[1]
    assert rankA == S.nunk-(3*L+17)
    mixed = [d*T for d in D]
    pairs = [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
    qs = []
    for i,j in pairs:
        value = D[i]*fmpq_mat([[a] for a in vs[j]])
        if i == j:
            value = value*fmpq(1,2)
        qs.append(value)
    print('assembled modes and TN',L,round(time.time()-start,3),flush=True)
    nc = T.ncols()
    M = fmpq_mat([[A[i,j] for j in range(S.nunk)]+
                 [h[i,j] for h in mixed for j in range(nc)]+
                 [q[i,0] for q in qs] for i in range(S.neq)])
    rr, rank = M.rref()
    piv = [next(j for j in range(M.ncols()) if rr[i,j]) for i in range(rank)]
    quadratic_rank=sum(p>=S.nunk+3*nc for p in piv)
    assert quadratic_rank==6
    rows = [i for i,p in enumerate(piv) if p>=S.nunk]
    assert len(rows)==rank-rankA
    blocks = [fmpq_mat([[rr[i,S.nunk+k*nc+j] for j in range(nc)] for i in rows]) for k in range(3)]
    quadratic = fmpq_mat([[rr[i,S.nunk+3*nc+j] for j in range(6)] for i in rows])
    # Restriction of mode strain at the base to find its unique zero direction.
    base_strain = fmpq_mat([[sum(row[j]*v[j] for j in range(S.nunk)) for v in vs]
                           for row in strain[::4]])
    ks, rs = kernel(base_strain)
    assert rs==2 and ks.ncols()==1
    wz = [ks[i,0] for i in range(3)]
    directions = [[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1],[1,1,1],[2,-3,5],wz]
    tests=[]
    for w in directions:
        C = sum((blocks[i]*w[i] for i in range(3)),fmpq_mat(len(rows),nc))
        q = fmpq_mat([[sum(quadratic[i,j]*w[a]*w[b] for j,(a,b) in enumerate(pairs))] for i in range(len(rows))])
        augmented=fmpq_mat([[C[i,j] for j in range(nc)]+[q[i,0]] for i in range(len(rows))])
        r=C.rref()[1]
        tests.append(dict(direction=list(map(str,w)),mixed_rank=r,augmented_rank=augmented.rref()[1],
                          required_incidence_dimension=nc+2-r))
    common=fmpq_mat([row for B in blocks for row in arrays(B)])
    commonrank=common.rref()[1]
    # Pure-profile symmetric tangents persisting in the logarithmic direction.
    # Impose delta u=0 in every retained degree, then find which survive the
    # logarithmic mixed map but not all three mixed maps.
    urows=[j for j,col in enumerate(S.cols) if col[0]=='u']
    focus_block=blocks[0]*fmpq(23,120)+blocks[1] if args.p2 else blocks[2]
    focus_D=D[0]*fmpq(23,120)+D[1] if args.p2 else D[2]
    constraints=fmpq_mat(arrays(focus_block)+[[T[i,j] for j in range(nc)] for i in urows])
    PC,_=kernel(constraints)
    profile_candidates=[]
    extra_coeff=None
    for kk in range(PC.ncols()):
        coeff=fmpq_mat([[PC[i,kk]] for i in range(nc)])
        if common*coeff==fmpq_mat(common.nrows(),1):
            continue
        if extra_coeff is None:
            extra_coeff=coeff
        tangent=T*coeff
        low=[dict(column=j,level=col[1],free_index=col[2],value=str(tangent[j,0]))
             for j,col in enumerate(S.cols) if col[0]=='c' and col[1]<=4 and tangent[j,0]]
        # Stage uses 'chi', not always the same tag as reference packers.
        if not low:
            low=[dict(column=j,tag=col[0],level=col[1],free_index=col[2],value=str(tangent[j,0]))
                 for j,col in enumerate(S.cols) if col[0]!='u' and col[1]<=4 and tangent[j,0]]
        profile_candidates.append(dict(kernel_index=kk,low=low))
    pitch_rhs=[fmpq(0)]*blocks[2].nrows()+[
        fmpq(int(S.cols[i][1]==1 and S.cols[i][2]==2)) for i in urows]
    pitch_aug=fmpq_mat([[constraints[i,j] for j in range(nc)]+[pitch_rhs[i]]
                        for i in range(constraints.nrows())])
    pr,rankpr=pitch_aug.rref()
    pivpr=[next(j for j in range(nc+1) if pr[i,j]) for i in range(rankpr)]
    pitch=dict(solvable=(nc not in pivpr))
    if args.p2:
        pitch['solvable']=extra_coeff is not None
    if pitch['solvable']:
        coeff=fmpq_mat(nc,1)
        for i,j in enumerate(pivpr):
            if j<nc:
                coeff[j,0]=pr[i,nc]
        if args.p2:
            coeff=extra_coeff
            assert constraints*coeff==fmpq_mat(constraints.nrows(),1)
        else:
            assert constraints*coeff==fmpq_mat([[a] for a in pitch_rhs])
        tangent=T*coeff
        free_mons=S.R.harmonic_basis()[2]
        pitch['potential_low']=[dict(monomial=list(free_mons[col[2]]),value=str(tangent[j,0]))
                                for j,col in enumerate(S.cols) if col[0]!='u' and col[1]<=5 and tangent[j,0]]
        if args.pitch_curvature:
            def solve(C,rhs):
                aug=fmpq_mat([[C[i,j] for j in range(C.ncols())]+[rhs[i,0]] for i in range(C.nrows())])
                rra,ra=aug.rref()
                pa=[next(j for j in range(aug.ncols()) if rra[i,j]) for i in range(ra)]
                assert C.ncols() not in pa, 'inconsistent exact solve'
                sol=fmpq_mat(C.ncols(),1)
                for i,j in enumerate(pa):
                    sol[j,0]=rra[i,C.ncols()]
                assert C*sol==rhs
                return sol
            Dt=fmpq_mat(S.neq,S.nunk)
            for (r,j,k),val in terms.items():
                aa=qq(val)
                Dt[r,j]+=aa*tangent[k,0]
                Dt[r,k]+=aa*tangent[j,0]
            # e(h)=e+h*e1+... along the symmetric pitch curve
            e1=solve(A,-focus_D*tangent)
            # s(h)=s+h*t+h^2*s2+...; keep the Killing generator affine in h.
            Au=fmpq_mat(arrays(A)+[[fmpq(int(j==i)) for j in range(S.nunk)] for i in urows])
            qt=(Dt*tangent)*fmpq(-1,2)
            s2=solve(Au,fmpq_mat([[qt[i,0]] for i in range(S.neq)]+[[fmpq(0)] for _ in urows]))
            forcing=Dt*e1+focus_D*s2
            MR=fmpq_mat([[M[i,j] for j in range(M.ncols())]+[forcing[i,0]] for i in range(S.neq)])
            rrf,rankR=MR.rref()
            pp=[next(j for j in range(MR.ncols()) if rrf[i,j]) for i in range(rankR)]
            qcoordinates=[fmpq(0)]*6
            for i,pivot in enumerate(pp):
                if S.nunk+3*nc<=pivot<S.nunk+3*nc+6:
                    qcoordinates[pivot-(S.nunk+3*nc)]=rrf[i,MR.ncols()-1]
            pitch['curvature']=dict(augmented_total_rank=rankR,rank_without_curvature=rank,
                                   outside_all_mixed_and_quadratic=(rankR>rank),
                                   quadratic_quotient_coordinates=list(map(str,qcoordinates)),
                                   outside_all_mixed=any(qcoordinates) or rankR>rank)
            Path(f'swarm/X19/runs/{name}_curvature_L{L}.json').write_text(json.dumps(dict(
                arithmetic='exact Q',L=L,summary=pitch['curvature'],
                tangent=arrays(tangent),mode_first_correction=arrays(e1),symmetric_second=arrays(s2),forcing=arrays(forcing)),indent=2)+'\n')
    rec=dict(L=L,arithmetic='exact Q',nunk=S.nunk,neq=S.neq,jacobian_rank=rankA,TN_dimension=nc,
             mixed_union_rank=rank-rankA-quadratic_rank,quadratic_quotient_rank=quadratic_rank,common_mixed_kernel_dim=nc-commonrank,
             zero_base_strain_direction=list(map(str,wz)),directional_tests=tests,
             pure_profile_log_kernel_dim=PC.ncols(),extra_profile_candidates=profile_candidates,
             pitch_tangent=pitch,
             mixed_blocks=[arrays(B) for B in blocks],quadratic_block=arrays(quadratic),
             seconds=time.time()-start)
    suffix='_p2' if args.p2 else ''
    Path(f'swarm/X19/runs/directional{suffix}_L{L}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps({k:v for k,v in rec.items() if k not in ['mixed_blocks','quadratic_block']}),flush=True)


if __name__=='__main__':
    main()
