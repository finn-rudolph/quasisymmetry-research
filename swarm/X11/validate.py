"""Check normalized derivative and physical similarity at a saved X11 point."""
from search import *
import argparse
p=argparse.ArgumentParser();p.add_argument('start');p.add_argument('tag')
p.add_argument('--input-rho',type=float,default=.3);p.add_argument('--rho',type=float,default=.3)
p.add_argument('--fd',action='store_true');args=p.parse_args()
S=mk(11,args.rho,free=True);S.chunk=64
So=mk(11,args.input_rho,free=True)
y=rescale(So,load_vec(args.start),S);Bk=Blocks(NormalizedStage(S));EH=ExactHessian(Bk)
y,nc,D=feasible_optimal(Bk,y,tol=1e-12,its=6)
r=all_metrics(Bk,y,D);g,H,hi=EH(y,D);w,V=np.linalg.eigh(H)
print('POINT',json.dumps(dict(metrics=r,constraint=nc,gradient=g.tolist(),eigenvalues=w.tolist(),hessian=hi),default=lambda x:np.asarray(x).tolist()),flush=True)
if args.fd:
    for j in [0,7]:
        v=V[:,j]
        for h in [.001,.0003]:
            grads=[];vals=[];cs=[]
            for sg in [1,-1]:
                yp,cn,Dp=feasible_optimal(Bk,y+EH.optimal_lift@(sg*h*v),tol=1e-12,its=6)
                grads.append(D['B6'].T@Dp['B6']@(Dp['Abt'].T@Dp['bt']))
                vals.append(.5*Dp['obj']**2);cs.append(cn)
            hv=(grads[0]-grads[1])/(2*h)
            print('FD',j,h,'constraint',max(cs),'curvature',v@hv,'AD',w[j],
                  'hvp_relative',np.linalg.norm(hv-H@v)/max(np.linalg.norm(H@v),1e-30),
                  'grad_FD',(vals[0]-vals[1])/(2*h),'AD',g@v,flush=True)
# Physical similarity must adjust the fixed es gauge; no correction needed for identities.
F=Bk.St.F(y);original=all_metrics(Bk,y,D)
for k in [.8,1.4]:
    T=mk(11,args.rho,free=True,es=1/k**4);T.chunk=64
    yt=y.copy()
    for i in range(3):yt[S.off[i]:S.off[i+1]]*=k**(1-2*S.A.monos[S.xfree[i],2])
    yt[S.off[3]:]/=k
    Bt=Blocks(NormalizedStage(T));Dt=structure(Bt,yt,base_dim=8)
    # All invariants below computed directly at the physically scaled jet.
    Dt['fiber_residual']=np.linalg.norm(Dt['Uf'].T@Dt['f'])
    rr=all_metrics(Bt,yt,Dt)
    keys=['normal_objective','invariant_cross','G_normal','rank_angle','K4','C_over_u','es_over_u4','normal_growth_low']
    print('SCALE',k,json.dumps({key:dict(original=original[key],scaled=rr[key],relative=abs(rr[key]-original[key])/max(abs(original[key]),1e-30)) for key in keys}),flush=True)
print('DONE',flush=True)
