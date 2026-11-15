import sys,time
import numpy as np
from reduced import SparseStage,Reduced,normalize
from cont import embed
rng=np.random.default_rng(45)
for L in [5,9,10]:
    t=time.time(); Q=SparseStage(L); S=Q.S
    z=rng.normal(size=S.nunk)*.3**(S.collev-1)
    F=Q.residual(z); J=Q.jacobian(z)
    print('L',L,'shape',S.neq,S.nunk,'terms',len(Q.val),'F err',np.max(np.abs(F-Q.rs*S.residual(Q.cs*z))),
          'J err',np.max(np.abs(J-Q.rs[:,None]*S.jacobian(Q.cs*z)*Q.cs)),flush=True)
    v=rng.normal(size=S.nunk); r=rng.normal(size=S.neq)
    print('H err',np.max(np.abs(Q.hessian(r)@v-(Q.jacobian(v)-Q.jacobian(np.zeros(S.nunk))).T@r)),flush=True)
    X=np.load('swarm/M16/runs/d27_L9.npy'); S9=SparseStage(9).S
    if L<9: X=X[:S.nunk]
    elif L>9:X=embed(S9,X,S)
    X=normalize(S,X)
    E=Reduced(L,X); y=E.z0[E.low]; r,D=E.evaluate(y)
    v=rng.normal(size=len(y)); v/=np.linalg.norm(v); eps=1e-5
    rp,_=E.evaluate(y+eps*v,False); rm,_=E.evaluate(y-eps*v,False)
    print('reduced',len(y),'rank',E.last[3],'res',np.linalg.norm(r),'FD rel',np.linalg.norm((rp-rm)/(2*eps)-D@v)/np.linalg.norm(D@v),'seconds',time.time()-t,flush=True)
