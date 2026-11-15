"""Dense exact-Hessian trust-region solver with hard guards and sphere retraction.
A small log barrier provides a smooth interior path; all steps are checked feasible.
No Gauss-Newton replacement: negative eigendirections enter the trust solution.
"""
from newton import *
from scipy.linalg import eigh

def trust_step(H,g,delta):
    ev,V=eigh(H,check_finite=False); v=V.T@g
    floor=max(1e-15,abs(ev[-1])*1e-14)
    lo=max(0.,-ev[0]+floor)
    def step(l):return -v/(ev+l)
    p=step(lo)
    if np.linalg.norm(p)<=delta:
        if lo>0:
            p[0]+=(-1 if v[0]>0 else 1)*math.sqrt(max(0.,delta**2-p@p))
        return V@p,float(ev[0]),lo
    hi=max(1.,lo*2)
    while np.linalg.norm(step(hi))>delta:hi=hi*2+1
    for _ in range(60):
        mid=(hi+lo)/2
        if np.linalg.norm(step(mid))>delta:lo=mid
        else:hi=mid
    return V@step(hi),float(ev[0]),hi

def main(args):
    source,tag=args[:2];budget=int(args[2]) if len(args)>2 else 300;frac=float(args[3]) if len(args)>3 else .25
    stage=int(args[4]) if len(args)>4 else 10;rowpower=float(args[5]) if len(args)>5 else 1.
    t=time.time();E=Model(source,stage,rowpower);G=Guards(E,frac)
    if len(args)>6:
        old=json.loads(Path(args[6]).read_text());G=Guards(E,thresholds=old['thresholds'])
    y=E.retract(E.y0);initial=E.evaluate(y)['phi'];delta=.1;hist=[];out=Path('swarm/X12/runs')/tag
    status='budget';reject=0;negative=0
    print('START',tag,'phi',initial,'metrics',G.metrics(y),'thresholds',G.thresholds,flush=True)
    for it in range(budget):
        c=E.evaluate(y);v=G.value(y);J=G.jac(y);mu=max(1e-24,c['phi']*1e-3)
        if np.min(v[1:])<=0:raise RuntimeError('infeasible accepted point')
        weights=np.r_[0.,-mu/v[1:]]
        grad=c['g']+J.T@weights
        lam=grad@J[0]/(J[0]@J[0]);weights[0]-=lam
        H=c['H']+G.hess(y,weights)+mu*(J[1:]/v[1:,None]).T@(J[1:]/v[1:,None])
        T=null_space(J[:1]);ht=T.T@H@T;gt=T.T@grad
        p,minev,shift=trust_step(ht,gt,delta);p=T@p
        if minev<0:negative+=1
        pred=-grad@p-.5*p@H@p
        yn=E.retract(y+p);vn=G.value(yn);ok=np.min(vn[1:])>0
        ratio=-np.inf
        if ok:
            cn=E.evaluate(yn)
            old=c['phi']-mu*np.log(v[1:]).sum();new=cn['phi']-mu*np.log(vn[1:]).sum()
            ratio=(old-new)/pred if pred>0 else -np.inf
            ok=ratio>.05 and cn['rank']==c['rank']
        if ok:
            y=yn;reject=0
            if ratio>.75 and np.linalg.norm(p)>.8*delta:delta=min(delta*1.8,2.)
            elif ratio<.25:delta*=.5
        else:delta*=.35;reject+=1
        h=dict(it=it,res=float(np.sqrt(2*c['phi'])),delta=delta,accepted=bool(ok),ratio=float(ratio) if np.isfinite(ratio) else None,projected_barrier_gradient=float(np.linalg.norm(gt)),
               min_hessian=minev,shift=float(shift),metrics=G.metrics(c['y']).tolist(),guards=v.tolist(),mu=float(mu),gap=c['gap'],seconds=time.time()-t)
        hist.append(h)
        if it%10==0:
            print(json.dumps(h),flush=True)
            z=E.evaluate(y)['z'];out.with_suffix('.checkpoint.json').write_text(json.dumps(dict(stage=stage,coefficients=(z*E.Q.cs).tolist(),thresholds=G.thresholds.tolist(),history=hist),indent=2))
        if np.sqrt(2*c['phi'])<1e-11:status='small residual';break
        if delta<1e-10 or reject>=20:status='trust radius collapsed';break
    data=record(E,G,y,dict(source=source,tag=tag,rowpower=rowpower,initial_residual=float(np.sqrt(2*initial)),status=status,iterations=it+1,calls=E.calls,
                          negative_curvature_iterations=negative,seconds=time.time()-t,history=hist))
    out.with_suffix('.json').write_text(json.dumps(data,indent=2));print('FINAL',json.dumps({k:v for k,v in data.items() if k not in ['coefficients','history','lagrange_hessian_eigenvalues']}),flush=True)
    print('HESSIAN LOW',data['lagrange_hessian_eigenvalues'][:10],flush=True)
if __name__=='__main__':main(sys.argv[1:])
