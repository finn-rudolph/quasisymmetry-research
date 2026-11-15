"""Structured stage-11/12 tangent comparison at the analytic coincidence locus."""
import argparse,time
from chart_seed import *
from m15lib import gap_rank

ap=argparse.ArgumentParser();ap.add_argument('--sign',type=int,default=-1);args=ap.parse_args()
t0=time.time()
for N in [11,12]:
    S=mk(N,.3,free=True);S.chunk=64
    y,T,info=build(S,sign=args.sign)
    St=Stage(S);Bk=Blocks(St)
    # Generic affine high ranks are known, but low compatibility rank is measured here.
    J=St.J(y);F=St.F(y)
    ulo,slo,vlo=np.linalg.svd(J[np.ix_(Bk.rlo,Bk.cL)],full_matrices=True)
    T6=vlo[198:].T
    uh,sh,vh=np.linalg.svd(J[np.ix_(Bk.rhi,Bk.cH)],full_matrices=True)
    kh=572 if N==11 else 805
    Uperp=uh[:,kh:];Nc=vh[kh:].T
    Bc=Uperp.T@J[np.ix_(Bk.rhi,Bk.cL)]@T6
    uc,sc,vc=np.linalg.svd(Bc,full_matrices=True)
    kc,gap=gap_rank(sc,40,min(54,len(sc)))
    nb=T6.shape[1]-kc
    Af=np.concatenate([J[np.ix_(Bk.rnew,Bk.cH)]@Nc,J[np.ix_(Bk.rnew,Bk.cZ)]],axis=1)
    uf,sf,vf=np.linalg.svd(Af,full_matrices=False)
    kf,gf=gap_rank(sf,220 if N==11 else 255,245 if N==11 else 295)
    D=structure(Bk,y,base_dim=nb,ranks=dict(lo=198,m10=kh,f=kf))
    sa=np.linalg.svd(D['Abt'],compute_uv=False)
    print('N',N,'F',np.linalg.norm(F),'high rank',kh,'gap',np.log10(sh[kh-1]/sh[kh]),
          'condition rank',kc,'gap',gap,'base',nb,'fiber rank',kf,'gap',gf,flush=True)
    print('new base singular values',sa,'objective',D['obj'],flush=True)
    params=np.array([args.sign*.75,1.,1.]);df=[]
    for k in range(3):
        pp=params.copy();pm=params.copy();pp[k]+=1e-5;pm[k]-=1e-5
        yp,_,_=build(S,parameters=pp);ym,_,_=build(S,parameters=pm)
        df.append((yp[Bk.cL]-ym[Bk.cL])/(2e-5))
    P=np.array(df).T
    print('analytic family low singular values',np.linalg.svd(P,compute_uv=False),
          'off base relative',np.linalg.norm(P-D['B6']@(D['B6'].T@P))/np.linalg.norm(P),
          'new residual derivative on family',np.linalg.norm(D['Abt']@(D['B6'].T@P)),flush=True)
    print('elapsed',time.time()-t0,flush=True)
