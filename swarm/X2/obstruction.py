"""Audit depth-three obstruction, exact mod M12_PRIME; no writes outside X2.

swarm/sw run X2 swarm/X2/obstruction.py N seed:A|sol:seed|random:seed
"""
import sys
import json
import time
import pickle
from pathlib import Path
import numpy as np
sys.path.insert(0, 'swarm/M12')
sys.path.insert(0, 'swarm/P1')
from m12lib import P, S3, build, rank, kernel, rref, jets_from, seed_background, random_background


def acceleration_constraint(funcs, meta0, X, m):
    """Return coefficients of a.zeta for h=S(zeta), using the polynomial homotopy.

    All calculations use the frozen metric in the original adapted coordinates.
    """
    E,F,b,W,C=(int(funcs[k].a[0,0,0]) for k in ('E','F','b','W','C'))
    inv=lambda a:pow(int(a)%P,P-2,P)
    H=(b+F*F)*inv(E)%P
    gi=np.array([[E,F,-(W*E+C*F)*inv(b)%P],
                 [F,H,-(W*F+C*H)*inv(b)%P],
                 [-(W*E+C*F)*inv(b)%P,-(W*F+C*H)*inv(b)%P,
                  (1+(W*W*E+2*W*C*F+C*C*H)*inv(b))*inv(b)%P]],dtype=np.int64)
    acov=np.array([(int(funcs['W'].a[0,0,1])-int(funcs['b'].a[1,0,0])*inv(2))%P,
                   0,int(funcs['b'].a[0,0,1])*inv(2)%P],dtype=np.int64)
    a=gi@acov%P
    aperp2=(int(acov@a)-int(acov[2])**2*inv(b))%P
    assert acov[2] and aperp2, 'normalization requires longitudinal acceleration and curvature nonzero'
    n=m+2
    q=[S3.zero(n) for _ in range(3)]
    for i in range(3):
        mo=[0,0,0];mo[i]=1;q[i].a[tuple(mo)]=1
    vals=[]
    for col in X.T:
        u={k:S3.zero(n) for k in ('E','F','L','c')}
        for val,(key,mo) in zip(col,meta0):u[key].a[mo]=val
        h=[[S3.zero(n) for _ in range(3)] for _ in range(3)]
        h[0][0]=(u['E']*(-H*inv(E)%P)+u['F']*(2*F*inv(E)%P)+u['L']*(2*W%P))*inv(b)
        h[0][1]=h[1][0]=(-u['F']+u['L']*C+u['c']*W)*inv(b)
        h[1][1]=(u['E']+u['c']*(2*C%P))*inv(b)
        h[0][2]=h[2][0]=u['L'];h[1][2]=h[2][1]=u['c']
        hq=[sum((h[i][j]*q[j] for j in range(3)),S3.zero(n)) for i in range(3)]
        qhq=sum((q[i]*hq[i] for i in range(3)),S3.zero(n))
        zcov=[hq[i]*inv(m)-qhq.d(i)*inv(2*m*(m+1)) for i in range(3)]
        for i in range(3):
            for j in range(3):
                assert (zcov[i].d(j)+zcov[j].d(i)-h[i][j]).is_zero()
        aa=sum((zcov[i]*int(a[i]) for i in range(3)),S3.zero(n))
        assert (aa.d(0).d(0)*E+aa.d(0).d(1)*(2*F%P)+aa.d(1).d(1)*H).is_zero()
        assert not aa.a[:,:,1:].any()
        vals.append([int(aa.a[i,m+1-i,0]) for i in range(m+2)])
    return np.array(vals,dtype=np.int64).T, {'B_dot_a':int(acov[2]),'a_perp_squared':int(aperp2)}

def solve(A, B):
    """Particular solution to A X=B; return None if inconsistent."""
    n = A.shape[1]
    rr, piv, R = rref(np.concatenate([A, B], axis=1))
    if any(p >= n for p in piv):
        return None
    X = np.zeros((n, B.shape[1]), dtype=np.int64)
    for i, p in enumerate(piv):
        X[p] = R[i, n:]
    assert not ((A @ X - B) % P).any()
    return X


def audit(N, mode):
    start = time.time()
    typ, name = mode.split(':')
    cache=Path(f'swarm/X2/runs/bg_{mode.replace(":","_")}_N{N}_p{P}.pkl')
    if cache.exists():
        with cache.open('rb') as f:
            funcs=pickle.load(f)
    elif typ == 'seed':
        funcs = seed_background(N, name)
    elif typ == 'sol':
        from soljets import background, residual, eq_vector
        funcs, cf = background(2, N, np.random.default_rng(int(name)), form='c')
        for lev in range(-1, 3):
            assert not eq_vector(residual(cf, 5), lev).any()
    else:
        funcs = random_background(N+3, np.random.default_rng(int(name)))
    if not cache.exists():
        with cache.open('wb') as f:
            pickle.dump(funcs,f)
    if typ=='sol':
        from soljets import load_num, eq_vector
        short={}
        for key,val in funcs.items():
            aa=val.a[:6,:6,:6].copy();aa[~S3.mask(5)]=0
            short[key]=S3(aa,5)
        sj=jets_from(short);syms,fun=load_num()
        residuals=fun(*[sj[key] for key in syms])
        for lev in range(-1,3):
            assert not eq_vector(residuals,lev).any()
        print('cached/fresh solution equations verified: Ricci through 2, Ray through 3',flush=True)
    M, meta, rows = build(jets_from(funcs), N)
    deg = np.array([sum(mo) for _, mo in meta])
    td = np.array([mo[2] for _, mo in meta])
    level = np.array([sum(mo)+(1 if eq == 5 else 2) for eq, mo in rows])
    isray = np.array([eq == 5 for eq, mo in rows])
    rtd = np.array([mo[2] for eq, mo in rows])
    m = N-2
    c0 = np.where((deg == m) & (td == 0))[0]
    c1 = np.where((deg == m+1) & (td <= 2))[0]
    c2 = np.where((deg == m+2) & (td <= 4))[0]
    r0 = np.where(level == m)[0]
    r1 = np.where(level == m+1)[0]
    r2s = np.where((level == m+2) & ~isray)[0]
    r2r = np.where((level == m+2) & isray)[0]
    X = kernel(M[np.ix_(r0,c0)]).T
    H1 = solve(M[np.ix_(r1,c1)], -(M[np.ix_(r1,c0)] @ X) % P)
    assert H1 is not None, 'D2 fails'
    H2 = solve(M[np.ix_(r2s,c2)], -(M[np.ix_(r2s,c0)] @ X + M[np.ix_(r2s,c1)] @ H1) % P)
    assert H2 is not None, 'curvature extension fails'
    R = (M[np.ix_(r2r,c0)] @ X + M[np.ix_(r2r,c1)] @ H1 + M[np.ix_(r2r,c2)] @ H2) % P
    # The freedom in the middle level, followed by a second-order extension.
    K1 = kernel(M[np.ix_(r1,c1)]).T
    r1s=[i for i in r1 if not isray[i]]
    r1r=[i for i in r1 if isray[i]]
    K1curv=kernel(M[np.ix_(r1s,c1)]).T
    middle_ray_rank=rank(M[np.ix_(r1r,c1)]@K1curv%P)
    assert middle_ray_rank==2*(N-1)-1
    K2 = solve(M[np.ix_(r2s,c2)], -(M[np.ix_(r2s,c1)] @ K1) % P)
    assert K2 is not None, 'curvature extension of symbol fails'
    O = (M[np.ix_(r2r,c1)] @ K1 + M[np.ix_(r2r,c2)] @ K2) % P
    t = rtd[r2r]
    # Homogeneous top-level curvature kernel has Raychaudhuri image all t-affine polynomials.
    Ktop = kernel(M[np.ix_(r2s,c2)]).T
    Itop = (M[np.ix_(r2r,c2)] @ Ktop) % P
    assert not Itop[t >= 2].any()
    assert rank(Itop) == 2*N-1
    out = {'prime':P,'N':N,'background':mode,'Xdim':X.shape[1],
           'full_rank':rank(M),'full_columns':M.shape[1],
           'middle_symbol_dim':K1.shape[1],'middle_ray_rank':middle_ray_rank,
           'top_ray_rank':rank(Itop),
           'top123':[int((deg>N-k).sum())-rank(M[:,deg>N-k]) for k in (1,2,3)],
           'rankR_by_t':{str(k):rank(R[t==k]) for k in sorted(set(t))},
           'rankO_by_t':{str(k):rank(O[t==k]) for k in sorted(set(t))}}
    for k in (2,3,4,5):
        A=O[t>=k]; B=R[t>=k]
        out['t_ge_'+str(k)]={'rankO':rank(A),'rankOR':rank(np.concatenate([A,B],axis=1))}
    out['survivors']=X.shape[1]-(rank(np.concatenate([O[t>=2],R[t>=2]],axis=1))-rank(O[t>=2]))
    Fmap,nondeg=acceleration_constraint(funcs,[meta[c] for c in c0],X,m)
    Kstrong=kernel(Fmap).T
    Rstrong=R@Kstrong%P
    assert not Rstrong[t>=3].any(), 'strong subspace high residual failed'
    assert Kstrong.shape[1]==m+3
    out['nondegeneracy']=nondeg
    out['strong_dim']=Kstrong.shape[1]
    out['strong_high_residual_zero']=True
    out['strong_survivors']=Kstrong.shape[1]-rank(np.concatenate([O[t>=2],Rstrong[t>=2]],axis=1))+rank(O[t>=2])
    # Identify exactly the leading subspace and its potentials, rather than only count it.
    Coef=kernel(np.concatenate([O[t>=2],Rstrong[t>=2]],axis=1))[:,O.shape[1]:]
    Lstrong=((Coef@Kstrong.T)%P@X.T)%P
    rk,_,rr=rref(Lstrong)
    Lstrong=rr[:rk]
    fullcols=np.where(deg>=m)[0]
    Kfull=kernel(M[:,fullcols])
    pos={c:i for i,c in enumerate(fullcols)}
    Lfull=Kfull[:,[pos[c] for c in c0]]
    assert rank(np.concatenate([Lstrong,Lfull]))==rk==6
    out['strong_equals_full_leading_space']=True
    phi=np.zeros((6,m+2),dtype=np.int64)
    for j,c in enumerate(c0):
        nm,(ip,js,kt)=meta[c]
        if nm=='L':phi[:,ip+1]=Lstrong[:,j]*pow(ip+1,P-2,P)%P
        if nm=='c' and ip==0:phi[:,0]=Lstrong[:,j]*pow(js+1,P-2,P)%P
    for j,c in enumerate(c0):
        nm,(ip,js,kt)=meta[c]
        if nm=='c':assert not ((phi[:,ip]*(js+1)-Lstrong[:,j])%P).any()
    out['phi_annihilator']=kernel(phi).tolist()
    assert not kernel(phi)[:,-1].any(), 'relabelling potential psi^(N-1) missing'
    # Is the t^3 coefficient harmonic for a constant binary quadratic operator?
    # Return its annihilator in the order (d_pp,d_ps,d_ss), and compare to the transverse metric.
    if N >= 6:
        rr3={mo[:2]:i for i,(eq,mo) in enumerate([rows[q] for q in r2r]) if mo[2]==3}
        d=N-4
        Ds=[]
        for ap,ass in ((2,0),(1,1),(0,2)):
            vals=[]
            for i in range(d-1):
                j=d-2-i
                fp=np.prod(range(i+1,i+ap+1),dtype=np.int64)
                fs=np.prod(range(j+1,j+ass+1),dtype=np.int64)
                vals.append(R[rr3[(i+ap,j+ass)]]*int(fp*fs)%P)
            Ds.append(np.concatenate(vals))
        Qmat=np.stack(Ds,axis=1)
        E0=int(funcs['E'].a[0,0,0]);F0=int(funcs['F'].a[0,0,0]);b0=int(funcs['b'].a[0,0,0])
        H0=(b0+F0*F0)*pow(E0,P-2,P)%P
        q=np.array([E0,2*F0%P,H0],dtype=np.int64)
        out['t3_quadratic_annihilator']=kernel(Qmat).tolist()
        out['t3_transverse_harmonic']=not bool(((Qmat@q)%P).any())
    print(json.dumps(out,sort_keys=True),flush=True)
    # Verify the advertised order of dependence directly by truncating backgrounds.
    for order in (2,3,4):
        trunc = {}
        for key, val in funcs.items():
            a = val.a.copy()
            a[np.indices(a.shape).sum(axis=0)>order] = 0
            trunc[key] = S3(a,val.n)
        Mt, _, _=build(jets_from(trunc),N)
        out['background_trunc_'+str(order)+'_same_top3']=bool(np.array_equal(M[:,deg>=m],Mt[:,deg>=m]))
    out['seconds']=round(time.time()-start,2)
    print(json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=='__main__':
    audit(int(sys.argv[1]),sys.argv[2])
