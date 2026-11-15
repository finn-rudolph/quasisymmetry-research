"""Exact modular minor certificates at chi=phi+k asinh(z/R), k^2=1/11.

No writes outside X19. Run only through swarm/sw run X19. The hand proof
in axis_profiles.md gives characteristic-zero rank upper bound n-(3L+15).
A nonzero modular maximal minor therefore certifies the exact Jacobian
rank over Q(k). Mixed ranks are modular measurements unless an independent
geometric upper bound is supplied. Imports do not execute other lanes.
"""
import argparse,hashlib,json,sys,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/X17');sys.path.insert(0,'swarm/M16')
from vj import Stage
from rotation_seed import (ONE,add,scale,mul,power,derivative,integrate_gradient,
                           seed_polys,nullspace)
from gaussian import packq
from profile_scan import modq


def algebraic_data(L):
    """Pairs of rational vectors representing a+k*b; k²=1/11."""
    N=L-1
    xx={(0,0,0):Q(3,5),(1,0,0):Q(1)}
    yy={(0,1,0):Q(1)}
    zz={(0,0,0):Q(4,5),(0,0,1):Q(1)}
    rr2=add(mul(xx,xx,L),mul(yy,yy,L));zz2=mul(zz,zz,L)
    rad2=add(rr2,zz2);iR2=power(rr2,-1,N);ir=power(rad2,Q(-1,2),N)
    phi=integrate_gradient([scale(mul(yy,iR2,N),-1),mul(xx,iR2,N),{}],L)
    chi0,K,_,_=seed_polys(L)
    t=add(chi0,scale(phi,-1))
    radial=scale(mul(mul(rr2,zz,N),ir,N),Q(-1,5))
    toroidal=scale(add(scale(zz2,4),scale(rr2,-7)),Q(1,5))
    v_a=[mul(radial,xx,N),mul(radial,yy,N),
         scale(mul(mul(rr2,add(scale(rr2,5),scale(zz2,4)),N),ir,N),Q(1,5))]
    v_b=[scale(mul(toroidal,yy,N),-1),mul(toroidal,xx,N),{}]
    h_b=scale(add(scale(zz2,2),scale(rr2,-1)),Q(2,5))
    f_b=scale(mul(phi,h_b,L),-1)
    for p0 in [phi,t,f_b]:
        assert not add(*(derivative(derivative(p0,i),i) for i in range(3)))
    return ((phi,K),(t,[{}, {}, {}])),(({},v_a),(f_b,v_b))


def at_prime(S,pairs,k):
    out=[]
    for pair in pairs:
        a=packq(S,*pair[0]);b=packq(S,*pair[1])
        out.append(np.array([(modq(aa,S.p)+k*modq(bb,S.p))%S.p for aa,bb in zip(a,b)],dtype=np.int64))
    return out


def roots11(p):
    if pow(11,(p-1)//2,p)!=1:return []
    root=next(i for i in range(1,p) if i*i%p==11)
    k=pow(root,-1,p)
    assert 11*k*k%p==1
    return [k,(-k)%p]


def certify_minor(A,p,expected=None):
    M=nmod_mat(A.tolist(),p);rr,r=M.rref()
    if expected is not None:assert r==expected,(r,expected)
    cols=[next(j for j in range(A.shape[1]) if rr[i,j]) for i in range(r)]
    selected=A[:,cols]
    rt,rt_rank=nmod_mat(selected.T.tolist(),p).rref();assert rt_rank==r
    rows=[next(j for j in range(A.shape[0]) if rt[i,j]) for i in range(r)]
    det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det());assert det
    return {'rank':r,'rows':rows,'cols':cols,'determinant_mod_p':det,
            'matrix_sha256':hashlib.sha256(np.asarray(A,dtype='<i8').tobytes()).hexdigest()}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='10,11')
    ap.add_argument('--primes',default='32003,32009,65521,65537,100003')
    ap.add_argument('--count-primes',type=int,default=2);ap.add_argument('--both-roots',action='store_true')
    ap.add_argument('--out',default='profiles_resonance_ranks');args=ap.parse_args()
    primes=[]
    for p in map(int,args.primes.split(',')):
        roots=roots11(p)
        if roots:primes.append((p,roots))
        if len(primes)==args.count_primes:break
    assert len(primes)>=args.count_primes,'Provide more primes split in Q(sqrt11).'
    output=[];dest=Path('swarm/X19/runs')/(args.out+'.json');dest.parent.mkdir(exist_ok=True)
    for L in map(int,args.levels.split(',')):
        data=algebraic_data(L)
        for p,roots in primes:
            for k in roots if args.both_roots else roots[:1]:
                started=time.time();S=Stage(L,p);X,e=at_prime(S,data,k)
                assert not np.any(S.residual(X)), 'background equations'
                J=S.jacobian(X);assert not np.any((J@e)%p),'linear mode equations'
                expected=S.nunk-(3*L+15)
                jc=certify_minor(J,p,expected)
                V=nullspace(J,p);assert V.shape[1]==3*L+15
                # The new mode has nonzero base strain, and its sole extra
                # direction is certified by the exact Jacobian rank.
                strain=np.array([np.asarray(S.strain(V[:,j]))[:,0] for j in range(V.shape[1])],dtype=np.int64).T
                C=nullspace(strain,p);T=(V@C)%p;assert T.shape[1]==3*L+14
                assert not np.any((J@T)%p)
                D=(S.jacobian(e)-S.jacobian(np.zeros_like(e)))%p
                mixed=(D@T)%p;quad=((D@e)%p)*pow(2,-1,p)%p
                pure=certify_minor(np.column_stack((J,quad)),p)
                mc=certify_minor(np.column_stack((J,mixed)),p)
                allc=certify_minor(np.column_stack((J,mixed,quad)),p)
                rec={'L':L,'prime':p,'k_mod_p':k,'k_relation':'11*k^2=1',
                     'arithmetic':'exact mod p; analytic upper bound certifies J rank over Q(sqrt11)',
                     'nunk':S.nunk,'neq':S.neq,'jacobian_rank':jc['rank'],
                     'nullity':S.nunk-jc['rank'],'TN_dimension':T.shape[1],
                     'pure_increment':pure['rank']-jc['rank'],
                     'mixed_increment':mc['rank']-jc['rank'],
                     'mixed_plus_pure_increment':allc['rank']-jc['rank'],
                     'pure_outside_mixed':allc['rank']>mc['rank'],
                     'expected_family_dim':L+16,
                     'division_expected_increment':2*L-1,
                     'certificates':{'jacobian':jc,'pure':pure,'mixed':mc,'mixed_plus_pure':allc},
                     'seconds':round(time.time()-started,3)}
                output.append(rec);dest.write_text(json.dumps(output,indent=2)+'\n')
                print(json.dumps({a:b for a,b in rec.items() if a!='certificates'}),flush=True)
if __name__=='__main__':main()
