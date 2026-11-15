"""Stage9-constrained affine-fiber Newton, including exact manifold curvature.
X5 Hessian identity, independently specialized to the quadratic vacuum system.
"""
from newton import *
from trust import trust_step
from scipy.linalg import lstsq
import os

class Constrained:
    def __init__(self,source,rowpower=1.):
        self.E=E=Model(source,10,rowpower);self.Q=Q=E.Q;S=E.S
        self.cr=S.rowlev<10;self.fr=S.rowlev==10
        self.h9=(S.collev>=6)&(S.collev<10);self.h10=S.collev==10
        self.h9i=np.flatnonzero(self.h9);self.h10i=np.flatnonzero(self.h10)
        self.cache=None;self.extra=None;self.ctol=float(os.environ.get('X12_CTOL','2e-11'))
        self.rcut=float(os.environ.get('X12_LOW_CUT','1e-9'));self.ccut=float(os.environ.get('X12_CORRECT_CUT','1e-10'))
    def base(self,y):
        E=self.E;Q=self.Q;z=E.z0+E.T@y;F=Q.residual(z);J=Q.jacobian(z)
        A=J[np.ix_(self.cr,self.h9)];U,s,Vt=svd(A,full_matrices=False,check_finite=False);k=int(np.sum(s>s[0]*1e-11))
        Ua=U[:,:k];Va=Vt[:k].T;sa=s[:k];Ap=(Va/sa)@Ua.T;z[self.h9]=-Ap@F[self.cr]
        r=Q.residual(z)[self.cr];Jl=Q.jacobian(z)[self.cr]@E.T
        wr=np.zeros(Q.S.neq);wr[self.cr]=r;H=Q.hessian(wr)
        D=Jl-Ua@(Ua.T@Jl)-Ap.T@H[self.h9]@E.T
        h=E.M.h@z;c=np.r_[r,h@h-1];Dc=np.vstack([D,2*h@E.Hmap])
        if self.extra is not None:
            G,indices=self.extra;c=np.r_[c,G.value(y)[indices]];Dc=np.vstack([Dc,G.jac(y)[indices]])
        return dict(y=y.copy(),z=z,c=c,Dc=Dc,A=A,U=Ua,V=Va,s=sa,Ap=Ap,N=Vt[k:].T,rank9=k,gap9=sa[-1]/s[0])
    def correct(self,y,maxit=12,tol=None):
        if tol is None:tol=self.ctol
        y=y.copy()
        for it in range(maxit):
            c=self.base(y);err=np.linalg.norm(c['c'])
            if err<tol:return y,True,err,it
            p=lstsq(c['Dc'],-c['c'],cond=self.ccut,lapack_driver='gelsd')[0]
            for bt in range(8):
                yn=y+p*2**-bt;cn=self.base(yn)
                if np.linalg.norm(cn['c'])<err:y=yn;break
            else:return y,False,err,it
        c=self.base(y);err=np.linalg.norm(c['c']);return y,err<tol,err,maxit
    def evaluate(self,y,G=None,mu=0.):
        base=self.base(y);E=self.E;Q=self.Q;z=base['z'].copy();n=Q.S.nunk
        N=np.zeros((n,base['N'].shape[1]+len(self.h10i)));N[self.h9,:base['N'].shape[1]]=base['N'];N[self.h10i,base['N'].shape[1]+np.arange(len(self.h10i))]=1
        J=Q.jacobian(z);f=Q.residual(z)[self.fr];A=J[self.fr]@N
        U,s,Vt=svd(A,full_matrices=False,check_finite=False);k=int(np.sum(s>s[0]*1e-10));U=U[:,:k];Vt=Vt[:k];s=s[:k]
        W=(N@Vt.T)/s;z-=W@(U.T@f);F=Q.residual(z);r=F[self.fr];J=Q.jacobian(z);Jc=J[self.cr];Jf=J[self.fr];Jl=Jc@E.T
        h=E.M.h@z;normgrad=2*h@E.M.h
        # Constraint differential modulo the high variables, including scale.
        Cbar=np.vstack([Jl-base['U']@(base['U'].T@Jl),normgrad@E.T])
        if self.extra is not None:Cbar=np.vstack([Cbar,self.extra[0].jac(y)[self.extra[1]]])
        Uc,sc,Vc=svd(Cbar,full_matrices=False,check_finite=False);kc=int(np.sum(sc>sc[0]*self.rcut));T=Vc[kc:].T
        V=E.T@T;V[self.h9]-=base['Ap']@Jl@T;V-=W@(U.T@Jf@V)
        D=Jf@V;grad=D.T@r;phi=.5*float(r@r)
        low_extra=np.zeros(E.T.shape[1]);Hlow=np.zeros((len(low_extra),len(low_extra)));barrier=0.
        if G is not None and mu:
            gv=G.value(y)[1:];dg=G.jac(y)[1:]
            if np.min(gv)<=0:raise ValueError('infeasible guard')
            weights=np.r_[0.,-mu/gv];low_extra=G.jac(y).T@weights
            Hlow=G.hess(y,weights)+mu*(dg/gv[:,None]).T@(dg/gv[:,None]);barrier=-mu*np.log(gv).sum();grad+=T.T@low_extra
        fullg=Jf.T@r;gl=E.T.T@fullg+low_extra;gh=fullg[self.h9]
        lc=base['U']@((base['V'].T@gh)/base['s']);lam0=np.r_[lc,np.zeros(Cbar.shape[0]-len(lc))]
        normal=gl-Jl.T@lc-T@grad
        lam=lam0+Uc[:,:kc]@((Vc[:kc]@normal)/sc[:kc])
        nc=int(np.sum(self.cr));weights=np.zeros(Q.S.neq);weights[self.fr]=r;weights[self.cr]=-lam[:nc]
        R=Q.hessian(weights)-lam[nc]*2*E.M.h.T@E.M.h
        if self.extra is not None:
            vg=np.zeros(5);vg[self.extra[1]]=-lam[nc+1:];Hlow+=self.extra[0].hess(y,vg)
        K=V.T@R@W;H=D.T@D+V.T@R@V-K@K.T+T.T@Hlow@T
        fullc=np.r_[F[self.cr],h@h-1]
        if self.extra is not None:fullc=np.r_[fullc,self.extra[0].value(y)[self.extra[1]]]
        return dict(y=y.copy(),z=z,r=r,phi=phi,barrier=barrier,g=grad,H=(H+H.T)/2,T=T,V=V,W=W,D=D,
                    constraints=float(np.linalg.norm(fullc)),rank9=base['rank9'],rankfiber=k,ranklow=kc,gap9=float(base['gap9']),
                    gapfiber=float(s[-1]/s[0]),gaplow=float(sc[kc-1]/sc[0]),dim=T.shape[1],
                    low_singular_tail=(sc[-15:]/sc[0]).tolist(),multiplier_defect=float(np.linalg.norm(normal-Cbar.T@(lam-lam0))))

def main(args):
    source,tag=args[:2];budget=int(args[2]) if len(args)>2 else 200;frac=float(args[3]) if len(args)>3 else .25
    rowpower=float(args[4]) if len(args)>4 else 1.;M=Constrained(source,rowpower);E=M.E;G=Guards(E,frac)
    if len(args)>5:G=Guards(E,thresholds=json.loads(Path(args[5]).read_text())['thresholds'])
    fixed_k=len(args)>6 and args[6]=='fixk'
    if fixed_k:
        th=G.thresholds.copy();th[3]*=1.001;M.extra=(Guards(E,thresholds=th),[4])
    t=time.time();y,ok,err,_=M.correct(E.y0,20);assert ok,err
    c=M.evaluate(y);initial=c['phi'];delta=.1;out=Path('swarm/X12/runs')/tag;hist=[];status='budget';negative=0
    print('START',tag,'r',np.sqrt(2*initial),'dim',c['dim'],'ranks',c['rank9'],c['rankfiber'],c['ranklow'],'c',c['constraints'],'metrics',G.metrics(y),'bounds',G.thresholds,flush=True)
    for it in range(budget):
        mu=max(1e-24,c['phi']*1e-4);c=M.evaluate(y,G,mu);p,ev,shift=trust_step(c['H'],c['g'],delta);negative+=int(ev<0)
        pred=-c['g']@p-.5*p@c['H']@p;yp=y+c['T']@p;yn,feas,ce,ncorr=M.correct(yp)
        valid=feas and min(G.value(yn)[1:])>0;ratio=-np.inf;accepted=False
        if valid:
            cn=M.evaluate(yn,G,mu)
            ratio=(c['phi']+c['barrier']-cn['phi']-cn['barrier'])/pred if pred>0 else -np.inf
            accepted=ratio>.05 and cn['dim']==c['dim'] and cn['rankfiber']==c['rankfiber']
            if accepted:
                y=yn
                if ratio>.75 and np.linalg.norm(p)>.8*delta:delta=min(1.,1.8*delta)
                elif ratio<.25:delta*=.5
        if not accepted:delta*=.35
        h=dict(it=it,res=float(np.sqrt(2*c['phi'])),constraints=c['constraints'],delta=delta,accepted=bool(accepted),ratio=float(ratio) if np.isfinite(ratio) else None,
               min_hessian=ev,gradient=float(np.linalg.norm(c['g'])),metrics=G.metrics(c['y']).tolist(),guards=G.value(c['y']).tolist(),
               corrector_iterations=ncorr,seconds=time.time()-t)
        hist.append(h)
        if it%5==0:
            print(json.dumps(h),flush=True);cc=M.evaluate(y)
            out.with_suffix('.checkpoint.json').write_text(json.dumps(dict(stage=10,coefficients=(cc['z']*E.Q.cs).tolist(),thresholds=G.thresholds.tolist(),history=hist),indent=2))
        c=M.evaluate(y)
        if delta<1e-9:status='trust radius collapsed';break
        if np.linalg.norm(c['r'])<2e-11:status='small residual';break
    c=M.evaluate(y);F=E.Q.residual(c['z']);ev=np.linalg.eigvalsh(c['H'])
    data=dict(tag=tag,stage=10,source=source,status=status,iterations=it+1,rowpower=rowpower,fixed_k=fixed_k,corrector_tolerance=M.ctol,low_rank_cut=M.rcut,corrector_rank_cut=M.ccut,initial_residual=float(np.sqrt(2*initial)),weighted_residual=float(np.linalg.norm(F)),
              top_residual=float(np.linalg.norm(c['r'])),max_raw_residual=float(np.max(abs(F/E.Q.rs))),constraints=c['constraints'],gradient=float(np.linalg.norm(c['g'])),
              hessian_eigenvalues=ev.tolist(),metrics=G.metrics(y).tolist(),thresholds=G.thresholds.tolist(),guard_values=G.value(y).tolist(),negative_curvature_iterations=negative,
              gap9=c['gap9'],gapfiber=c['gapfiber'],gaplow=c['gaplow'],ranks=[c['rank9'],c['rankfiber'],c['ranklow']],history=hist,
              coefficients=(c['z']*E.Q.cs).tolist(),seconds=time.time()-t)
    out.with_suffix('.json').write_text(json.dumps(data,indent=2));print('FINAL',json.dumps({k:v for k,v in data.items() if k not in ['coefficients','history']}),flush=True)
if __name__=='__main__':main(sys.argv[1:])
