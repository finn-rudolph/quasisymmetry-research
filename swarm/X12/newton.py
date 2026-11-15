"""Exact variable projection and guarded Newton search; all output remains in X12.
Read-only imports from X3/M16; stage convention and affine cutoff from X3.
"""
import sys, json, time, math
from pathlib import Path
sys.path.insert(0,'swarm/X3')
from reduced import SparseStage, LowMetrics, normalize
from cont import embed
import numpy as np
from scipy.linalg import svd, null_space

class Model:
    def __init__(self, file, stage=10, rowpower=1.):
        data=json.loads(Path(file).read_text()); X=np.array(data['coefficients'],float)
        old=int(data['stage']); self.Q=Q=SparseStage(stage); self.S=S=Q.S
        if old!=stage:
            So=SparseStage(old).S
            X=embed(So,X,S) if old<stage else X[:S.nunk]
        X=normalize(S,X); self.high=S.collev>(stage+1)//2
        if rowpower!=1:
            # A fixed, level-dependent change of equation weights, NOT a moving divisor.
            w=rowpower**(S.rowlev-1); Q.val*=w[Q.ri]; Q.lv*=w[Q.lr]; Q.rs*=w; Q.constant*=w
        self.M=LowMetrics(Q); z=X/Q.cs
        b=self.M.b@z; u0=np.array([z[i]*Q.cs[i] for i,c in enumerate(S.cols) if c[0]=='u' and c[1]==1])
        a=u0-b*(b@u0)/(b@b); self.aperp=np.linalg.norm(a); a/=self.aperp
        low=np.flatnonzero((S.collev>1)&~self.high)
        self.T=np.zeros((S.nunk,len(low)+1)); self.T[low,np.arange(1,len(low)+1)]=1
        self.z0=z.copy(); self.z0[S.collev>1]=0
        for i,c in enumerate(S.cols):
            if c[0]=='u' and c[1]==1:
                self.z0[i]=b[c[2]]/(b@b)/Q.cs[i]; self.T[i,0]=a[c[2]]/Q.cs[i]
        self.y0=np.r_[self.aperp,z[low]]; self.cache=None; self.calls=0
        self.Hmap=self.M.h@self.T; self.Hoffset=self.M.h@self.z0
        self.Kmap=self.killing_map(3)

    def killing_map(self,degree):
        S=self.S; R=S.R; idx=np.flatnonzero(R.deg<=degree)
        weights=np.array([math.sqrt(math.prod(math.factorial(v) for v in R.mons[i])/math.factorial(sum(R.mons[i]))) for i in idx])
        coords=[]
        for i in range(3):
            x=R.zero(); m=[0,0,0];m[i]=1; x[R.idx[tuple(m)]]=1;coords.append(x)
        def cross(a,b):return [R.mul(a[1],b[2])-R.mul(a[2],b[1]),R.mul(a[2],b[0])-R.mul(a[0],b[2]),R.mul(a[0],b[1])-R.mul(a[1],b[0])]
        T=np.zeros((len(idx)*3,6,S.nunk))
        for j in S.chi_cols:
            if S.collev[j]>degree+2:continue
            chi=S.H[:,S.cols[j][2]]*self.Q.cs[j]; B=[R.d(chi,i) for i in range(3)]
            db=[[R.d(B[k],i) for i in range(3)] for k in range(3)]
            columns=[np.array([db[k][i] for k in range(3)]) for i in range(3)]
            for i in range(3):
                w=[R.zero() for _ in range(3)];w[i][0]=1;K=cross(w,coords);wb=cross(w,B)
                columns.append(np.array([sum(R.mul(K[l],db[k][l]) for l in range(3))-wb[k] for k in range(3)]))
            T[:,:,j]=np.column_stack([(col[:,idx]*weights).ravel() for col in columns])
        return T

    def evaluate(self,y):
        if self.cache is not None and np.array_equal(y,self.cache['y']):return self.cache
        Q=self.Q; z=self.z0+self.T@y; A=Q.jacobian(z)[:,self.high]; b=Q.residual(z)
        U,s,Vt=svd(A,full_matrices=False,check_finite=False,lapack_driver='gesdd')
        k=int(np.count_nonzero(s>1e-11*s[0])); gap=float(s[k-1]/s[0]); gap0=float(s[k]/s[0]) if k<len(s) else 0.
        U=U[:,:k]; Vt=Vt[:k]; s=s[:k]; z[self.high]=-Vt.T@((U.T@b)/s)
        r=Q.residual(z); J=Q.jacobian(z)@self.T; R=Q.hessian(r)
        Rll=self.T.T@R@self.T; Rhl=R[self.high]@self.T
        Pj=J-U@(U.T@J); M=(Vt@Rhl)/s[:,None]
        D=Pj-U@M
        # Stable Schur form: cancel J^T U U^T J analytically.
        Uj=U.T@J
        H=Pj.T@Pj+Rll-Uj.T@M-M.T@Uj-M.T@M
        self.calls+=1
        c=dict(y=y.copy(),z=z,r=r,phi=.5*float(r@r),g=J.T@r,H=(H+H.T)/2,D=D,
               rank=k,gap=gap,gap0=gap0,orth=float(np.linalg.norm(A.T@r)),null_cross=float(np.linalg.norm(Rhl-Vt.T@(Vt@Rhl))))
        self.cache=c; return c

    def retract(self,y):
        z=self.z0+self.T@y; h=np.linalg.norm(self.M.h@z)
        zz=z*h**(1-self.S.collev)
        return np.r_[y[0],zz[np.flatnonzero((self.S.collev>1)&~self.high)]]

class Guards:
    """Low-jet exact derivatives, including spectral derivative of the Killing guard."""
    def __init__(self,E,fraction=.25,thresholds=None):
        import jax
        jax.config.update('jax_enable_x64',True)
        import jax.numpy as jnp
        self.E=E; z=E.z0+E.T@E.y0; init=E.M.values(z)
        K=E.Kmap@z; eig=np.linalg.eigvalsh(K.T@K); kr=np.sqrt(max(0,eig[0])/eig[-1])
        self.initial=np.r_[init,kr]; self.sign=1 if init[2]>0 else -1
        self.thresholds=np.array(thresholds if thresholds is not None else [init[1]*fraction,abs(init[2])*fraction,init[3]*fraction,kr*fraction])
        if np.any(self.thresholds<=0):raise ValueError('nonpositive guard threshold')
        T=jnp.array(E.T); off=jnp.array(E.z0); bmap=jnp.array(E.M.b); hmap=jnp.array(E.M.h); tmap=jnp.array(E.M.t); umap=jnp.array(E.M.g); kmap=jnp.array(E.Kmap)
        th=jnp.array(self.thresholds); sign=self.sign
        def core(y):
            z=off+T@y;b=bmap@z;H=(hmap@z).reshape(3,3);T3=(tmap@z).reshape(3,3,3);U=(umap@z).reshape(3,3); St=(U+U.T)/2
            f=2*H@b;G=b@f;g=4*H@H@b+2*jnp.einsum('ijk,j,k->i',T3,b,b);cross=jnp.cross(f,g)
            K=kmap@z;ev=jnp.linalg.eigvalsh(K.T@K)
            # Constraint zero is Hessian normalization; remaining constraints >=0.
            return jnp.array([jnp.sum(H*H)-1,jnp.sum(St*St)/th[0]**2-1,sign*G/th[1]-1,
                              (cross@cross)/th[2]**2-1,(ev[0]-th[3]**2*ev[-1])/(th[3]**2*eig[-1])])
        self._value=jax.jit(core); self._jac=jax.jit(jax.jacfwd(core)); self._hess=jax.jit(jax.hessian(lambda y,v:jnp.dot(core(y),v),argnums=0))
    def value(self,y):return np.array(self._value(y))
    def jac(self,y):return np.array(self._jac(y))
    def hess(self,y,v):return np.array(self._hess(y,v))
    def metrics(self,y):
        z=self.E.z0+self.E.T@y;v=self.E.M.values(z);K=self.E.Kmap@z;s=np.linalg.svd(K,compute_uv=False)
        return np.r_[v,s[-1]/s[0]]

def record(E,G,y,extra):
    c=E.evaluate(y); X=c['z']*E.Q.cs;g=G.value(y);DJ=G.jac(y)
    # Constrained Hessian on normalization tangent, and active-guard tangent for diagnosis.
    active=np.r_[True,g[1:]<1e-4]; A=DJ[active];lm=np.linalg.lstsq(A.T,-c['g'],rcond=1e-12)[0];T=null_space(A)
    lag=c['H']+G.hess(y,np.where(active,0.,0.))
    vv=np.zeros(5);vv[active]=lm;lag=c['H']+G.hess(y,vv)
    ev=np.linalg.eigvalsh(T.T@lag@T)
    return dict(**extra,stage=E.S.L,weighted_residual=float(np.linalg.norm(c['r'])),max_raw_residual=float(np.max(np.abs(c['r']/E.Q.rs))),
                metrics=G.metrics(y).tolist(),thresholds=G.thresholds.tolist(),guard_values=g.tolist(),active=active.tolist(),
                gradient_norm=float(np.linalg.norm(c['g'])),projected_gradient=float(np.linalg.norm(T.T@c['g'])),
                lagrange_hessian_eigenvalues=ev.tolist(),rank=c['rank'],gap=c['gap'],null_cross=c['null_cross'],
                max_coefficient=float(np.max(np.abs(X))),coefficients=X.tolist())

def run(args):
    from scipy.optimize import minimize,NonlinearConstraint
    source,tag=args[0],args[1];budget=int(args[2]) if len(args)>2 else 300;frac=float(args[3]) if len(args)>3 else .25
    stage=int(args[4]) if len(args)>4 else 10; rowpower=float(args[5]) if len(args)>5 else 1.
    t=time.time();E=Model(source,stage,rowpower);G=Guards(E,frac);initial=E.evaluate(E.y0)['phi'];scale=max(initial,1e-20)
    out=Path('swarm/X12/runs')/tag;history=[]
    def cb(y,state):
        c=E.evaluate(y); gv=G.value(y);m=G.metrics(y)
        h=dict(it=int(state.nit),res=float(np.linalg.norm(c['r'])),optimality=float(state.optimality),cv=float(state.constr_violation),
               barrier=float(state.barrier_parameter),cg_stop=int(state.cg_stop_cond),metrics=m.tolist(),guards=gv.tolist(),
               min_hessian=float(np.linalg.eigvalsh(c['H'])[0]),seconds=time.time()-t)
        history.append(h)
        if state.nit==1 or state.nit%10==0:
            print(json.dumps(h),flush=True)
            data=dict(stage=stage,coefficients=(c['z']*E.Q.cs).tolist(),thresholds=G.thresholds.tolist(),metrics=m.tolist(),history=history)
            out.with_suffix('.checkpoint.json').write_text(json.dumps(data,indent=2))
    con=NonlinearConstraint(G.value,[0,0,0,0,0],[0,np.inf,np.inf,np.inf,np.inf],jac=G.jac,hess=G.hess,keep_feasible=[False,True,True,True,True])
    print('START',tag,'n',len(E.y0),'phi',initial,'initial',G.initial,'thresholds',G.thresholds,'rank',E.cache['rank'],flush=True)
    res=minimize(lambda y:E.evaluate(y)['phi']/scale,E.y0,jac=lambda y:E.evaluate(y)['g']/scale,
                 hess=lambda y:E.evaluate(y)['H']/scale,method='trust-constr',constraints=[con],callback=cb,
                 options=dict(maxiter=budget,gtol=1e-11,xtol=1e-13,barrier_tol=1e-12,initial_barrier_parameter=1e-5,initial_barrier_tolerance=1e-6,
                              initial_tr_radius=.1,verbose=0))
    data=record(E,G,res.x,dict(source=source,tag=tag,rowpower=rowpower,initial_residual=float(np.sqrt(2*initial)),status=int(res.status),message=res.message,
              iterations=int(res.nit),calls=E.calls,seconds=time.time()-t,history=history,optimality=float(res.optimality),constraint_violation=float(res.constr_violation)))
    out.with_suffix('.json').write_text(json.dumps(data,indent=2));print('FINAL',json.dumps({k:v for k,v in data.items() if k not in ['coefficients','history','lagrange_hessian_eigenvalues']}),flush=True)
    print('HESSIAN LOW',data['lagrange_hessian_eigenvalues'][:10],flush=True)

if __name__=='__main__':run(sys.argv[1:])
