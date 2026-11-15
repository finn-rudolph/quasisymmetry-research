"""Independent explicit physical rescaling; normalized-objective derivative check."""
import os,time
from exact_hessian import *

S=mk(11,.3,free=True); S.chunk=64
Bk=Blocks(Stage(S))
y=load_vec('swarm/M15/runs/nt_b1.npy')
y,nc,D=feasible_optimal(Bk,y)
X,be,C,dd=S.unpack(jnp.asarray(y))
k=float(abs(X[2][S.ie])/.3)
for k in [k,1.4]:
    T=mk(11,.3,free=True,es=1/k**4); T.chunk=64
    yt=y.copy(); a=S.A
    for i in range(3):
        yt[S.off[i]:S.off[i+1]]*=k**(1.-2*a.monos[S.xfree[i],2])
    yt[S.off[3]:]/=k
    Ft=Stage(T).F(yt); F=Bk.St.F(y)
    expected=F*k**row_scaling_powers(S)[Bk.St.keep]
    print('scale',k,'F agreement',np.linalg.norm(Ft-expected),'relative',np.linalg.norm(Ft-expected)/np.linalg.norm(expected),flush=True)
    Dt=structure(Blocks(Stage(T)),yt,base_dim=8)
    w=k**row_scaling_powers(S)[Bk.St.keep][Bk.rnew]
    U,sv,Vt=np.linalg.svd(w[:,None]*D['Af'],full_matrices=False)
    fw=w*D['f']; projected=np.linalg.norm(fw-U[:,:233]@(U[:,:233].T@fw))
    print('explicit obj',Dt['obj'],'weighted obj',projected,'relative discrepancy',abs(Dt['obj']-projected)/projected,flush=True)

Nb=Blocks(NormalizedStage(S))
y,nc,D=feasible_optimal(Nb,y)
EH=ExactHessian(Nb); g,H,info=EH(y,D)
print('normalized exact gradient',g,'eig',np.linalg.eigvalsh(H),flush=True)
rng=np.random.default_rng(4812); v=rng.normal(size=8); v/=np.linalg.norm(v)
for h in [.002,.0005]:
    grads=[]; vals=[]
    for sg in [1,-1]:
        yp,cn,Dp=feasible_optimal(Nb,y+EH.optimal_lift@(sg*h*v))
        grads.append(D['B6'].T@Dp['B6']@(Dp['Abt'].T@Dp['bt']))
        vals.append(.5*Dp['obj']**2)
    hv=(grads[0]-grads[1])/(2*h)
    print('normalized h',h,'gradient relative',abs((vals[0]-vals[1])/(2*h)-g@v)/abs(g@v),
          'Hessian-vector relative',np.linalg.norm(hv-H@v)/np.linalg.norm(H@v),flush=True)
