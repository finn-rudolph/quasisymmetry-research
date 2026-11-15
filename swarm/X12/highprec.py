"""Arb polynomial chart: exact equation derivatives, no SVD in evaluations.
Local free-coordinate graph of stage9+magnetic-Hessian normalization; high fiber
least squares and exact Schur Hessian. All arithmetic after chart selection uses
120-digit Arb; midpoint Newton iterates are NUMERICAL, not existence certificates.
"""
from newton import *
from rational import assemble
from scipy.linalg import qr,solve
from flint import arb,arb_mat,ctx
from trust import trust_step
import os

def sub(A,rows,cols):return arb_mat([[A[int(i),int(j)] for j in cols] for i in rows])
def acol(vals):return arb_mat([[v] for v in vals])
def floats(A):return np.array([[float(A[i,j].mid()) for j in range(A.ncols())] for i in range(A.nrows())])
def upper(A):return max(float(abs(A[i,j]).upper()) for i in range(A.nrows()) for j in range(A.ncols()))

def curvature_audit(H,g):
    """Outward LDL signs at the evaluated point, not a neighborhood theorem."""
    n=H.nrows();L=[[arb(int(i==j)) for j in range(n)] for i in range(n)];D=[]
    for j in range(n):
        dj=H[j,j]-sum(L[j][k]**2*D[k] for k in range(j));D.append(dj)
        if not dj>0:break
        for i in range(j+1,n):L[i][j]=(H[i,j]-sum(L[i][k]*L[j][k]*D[k] for k in range(j)))/dj
    try:step=upper(H.solve(-g))
    except (ValueError,ZeroDivisionError):step=None
    return dict(pointwise_ldl_positive=len(D)==n and all(d>0 for d in D),ldl_pivots=[str(d) for d in D],newton_step_infinity=step)

class PlainGuards:
    """Only hard checks are needed here; avoid loading JAX beside large Arb matrices."""
    def __init__(self,E,thresholds):
        self.E=E;self.thresholds=thresholds;self.sign=np.sign(E.M.values(E.z0+E.T@E.y0)[2])
    def metrics(self,y):
        z=self.E.z0+self.E.T@y;m=self.E.M.values(z);s=np.linalg.svd(self.E.Kmap@z,compute_uv=False)
        return np.r_[m,s[-1]/s[0]]
    def value(self,y):
        m=self.metrics(y);t=self.thresholds
        return np.array([m[0]**2-1,(m[1]/t[0])**2-1,self.sign*m[2]/t[1]-1,(m[3]/t[2])**2-1,(m[4]/t[3])**2-1])

class HP:
    def __init__(self,source,explicit=None):
        ctx.dps=int(os.environ.get('X12_DPS','120'));assert ctx.dps>=80
        self.ctol=10.**(-min(70,ctx.dps-30))
        self.source=source;self.E=E=Model(source);self.Q=Q=E.Q;self.S=S=Q.S;n=S.nunk
        data=json.loads(Path(source).read_text());X=np.array(data['coefficients'],float);self.start=[arb(str(v)) for v in data['coefficients']]
        self.cr=[i for i,r in enumerate(S.rows) if r[1]<10 and i!=0 and not(r[0]=='br' and r[2]==2 and S.R.mons[r[3]][2]>0)]
        assert len(self.cr)==560
        self.fr=np.flatnonzero(S.rowlev==10).tolist();self.n=n
        hm=E.M.h/Q.cs;assert np.max(abs(hm-np.round(hm)))<1e-12;self.hm=np.round(hm).astype(int)
        self.hids=np.flatnonzero(np.any(self.hm,axis=0)).tolist();self.Hnorm=2*self.hm[:,self.hids].T@self.hm[:,self.hids]
        self.ws=[arb(float(Q.rs[i])) for i in self.fr]
        J=Q.jacobian(X/Q.cs)/Q.rs[:,None]/Q.cs[None,:];h=self.hm@X
        C=np.vstack([J[self.cr],2*h@self.hm]);fixed=[0,1,2,4,5]
        hi=np.flatnonzero((S.collev>=6)&(S.collev<10));lo=np.array([i for i in range(n) if S.collev[i]<=5 and i not in fixed]);top=np.flatnonzero(S.collev==10)
        _,_,p=qr(C[:,hi],pivoting=True,mode='economic');self.hdep=hi[p[:435]].tolist();self.hfree=hi[p[435:]].tolist()
        _,_,p=qr(C[:,self.hdep].T,pivoting=True,mode='economic');self.hr=p[:435].tolist();rest=p[435:]
        Sch=C[:,lo]-C[:,self.hdep]@solve(C[np.ix_(self.hr,self.hdep)],C[np.ix_(self.hr,lo)])
        _,_,p=qr(Sch[rest],pivoting=True,mode='economic');self.ldep=lo[p[:126]].tolist();self.free=lo[p[126:]].tolist()
        assert len(self.free)==9 and len(self.hfree)==19
        self.dep=self.ldep+self.hdep;self.sc=[arb(float(Q.cs[i])) for i in self.free]
        explicit=bool(int(os.environ.get('X12_EXPLICIT','0'))) if explicit is None else explicit
        self.projection=None
        if explicit:
            from projection import Explicit
            assert np.array_equal(X[[0,1,2,4,5]],[0,0,1,0,1])
            self.projection=Explicit(S,Q,J)
        self.nfiber=19 if explicit else 205;self.nactive=14 if explicit else 185
        N=np.zeros((n,self.nfiber));N[self.hfree,np.arange(19)]=1;N[self.hdep,:19]=-solve(C[np.ix_(self.hr,self.hdep)],C[np.ix_(self.hr,self.hfree)])
        self.top=[] if explicit else top.tolist()
        if not explicit:N[top,19+np.arange(len(top))]=1
        FJ=self.projection.Rfloat@J[self.fr] if explicit else Q.rs[self.fr,None]*J[self.fr]
        _,_,p=qr(FJ@N,pivoting=True,mode='economic');self.factive=p[:self.nactive].tolist()
        _,terms,linear=assemble(10)
        self.terms=[(r,c,u,arb(v.numerator)/v.denominator) for (r,c,u),v in terms.items() if v];self.linear=linear
        self.crmap={r:i for i,r in enumerate(self.cr)}
        self.q0=np.array([X[i]/float(s) for i,s in zip(self.free,self.sc)])
        th=np.array(data.get('thresholds',[.01,.005,.04,.001]),float);th[0]=1e-8
        if 'Arb polynomial' not in data.get('method',''):
            th[3]=min(th[3],data.get('metrics',[0,0,0,0,.003])[4]/4)
        self.G=PlainGuards(E,th);self.calls=0
        print('CHART free',self.free,'dep',len(self.dep),'rank435+126, fiber',self.nactive,'of',self.nfiber,'guards',th,flush=True)
    def objective(self,F,J):
        if self.projection is not None:return self.projection.values(F,J)
        return acol([F[i]*w for i,w in zip(self.fr,self.ws)]),arb_mat([[J[i,j]*w for j in range(self.n)] for i,w in zip(self.fr,self.ws)])
    def equations(self,x,jac=False):
        F=[arb(0) for _ in self.S.rows];F[0]=arb(-1);J=arb_mat(self.S.neq,self.n) if jac else None
        for r,c,u,v in self.terms:
            F[r]+=v*x[c]*x[u]
            if jac:J[r,c]+=v*x[u];J[r,u]+=v*x[c]
        for r,c,v in self.linear:
            F[r]+=v*x[c]
            if jac:J[r,c]+=v
        return F,J
    def constraint(self,x,F,J=None):
        hv=[sum(int(self.hm[i,j])*x[j] for j in self.hids) for i in range(9)]
        c=acol([F[r] for r in self.cr]+[sum(v*v for v in hv)-1])
        C=None
        if J is not None:
            normrow=[2*sum(int(self.hm[i,j])*hv[i] for i in range(9)) if j in self.hids else arb(0) for j in range(self.n)]
            C=arb_mat([[J[r,j] for j in range(self.n)] for r in self.cr]+[normrow])
        return c,C
    def correct(self,q,guess):
        x=guess.copy()
        for i,s,v in zip(self.free,self.sc,q):x[i]=(s*arb(float(v))).mid()
        for it in range(12):
            F,J=self.equations(x,True);c,C=self.constraint(x,F,J);err=upper(c)
            if it==0 or it>=2:print('HP CORRECT',it,'residual',err,flush=True)
            if it==0:initial_error=err
            if it>=2 and err>max(100*initial_error,1):
                raise ArithmeticError('chart corrector diverged; shrink trial')
            if err<self.ctol:return x,F,J,C,it
            step=sub(C,range(561),self.dep).solve(-c)
            for k,i in enumerate(self.dep):x[i]=(x[i]+step[k,0]).mid()
        raise ArithmeticError('stage9 chart corrector failed: '+str(err))
    def evaluate(self,q,guess=None):
        started=time.time();x,F,J,C,ncorrect=self.correct(q,self.start if guess is None else guess)
        AR=sub(C,self.hr,self.hdep);Nh=AR.solve(-sub(C,self.hr,self.hfree));N=arb_mat(self.n,self.nfiber)
        for k,i in enumerate(self.hfree):N[i,k]=1
        for k,i in enumerate(self.hdep):
            for l in range(19):N[i,l]=Nh[k,l]
        for k,i in enumerate(self.top):N[i,19+k]=1
        W=sub(N,range(self.n),self.factive)
        f,Jf=self.objective(F,J);A=Jf*W;Gram=A.transpose()*A
        alpha=Gram.solve(-A.transpose()*f);delta=W*alpha
        x=[(v+delta[i,0]).mid() for i,v in enumerate(x)]
        F,J=self.equations(x,True);c,C=self.constraint(x,F,J);r,Jf=self.objective(F,J)
        Cdep=sub(C,range(561),self.dep);Cf=sub(C,range(561),self.free)
        for i in range(561):
            for k in range(9):Cf[i,k]*=self.sc[k]
        Vdep=Cdep.solve(-Cf);V=arb_mat(self.n,9)
        for k,i in enumerate(self.free):V[i,k]=self.sc[k]
        for k,i in enumerate(self.dep):
            for l in range(9):V[i,l]=Vdep[k,l]
        V-=W*Gram.solve(A.transpose()*Jf*V);D=Jf*V
        fullg=Jf.transpose()*r;lam=Cdep.transpose().solve(sub(fullg,self.dep,[0]))
        weights=[arb(0) for _ in self.S.rows]
        for k,i in enumerate(self.cr):weights[i]=-lam[k,0]
        fw=self.projection.rowweights(r) if self.projection is not None else acol([r[k,0]*w for k,w in enumerate(self.ws)])
        for k,i in enumerate(self.fr):weights[i]=fw[k,0]
        R=arb_mat(self.n,self.n)
        for row,i,j,v in self.terms:
            w=weights[row]*v;R[i,j]+=w;R[j,i]+=w
        for a,i in enumerate(self.hids):
            for b,j in enumerate(self.hids):R[i,j]-=lam[560,0]*int(self.Hnorm[a,b])
        K=V.transpose()*R*W;fiber_response=Gram.solve(K.transpose())
        H=D.transpose()*D+V.transpose()*R*V-K*fiber_response;g=D.transpose()*r
        tangent=V-W*fiber_response
        residual_derivative=D-A*fiber_response
        GN=residual_derivative.transpose()*residual_derivative
        phi=(r.transpose()*r)[0,0]/2
        AN=Jf*N;span=upper(AN-A*Gram.solve(A.transpose()*AN));fullorth=upper(AN.transpose()*r)
        fiber_constraint_defect=upper(C*N)
        if max(span,fullorth,fiber_constraint_defect,upper(c))>10.**(-ctx.dps/2):
            raise ArithmeticError('constraint/fiber residual exceeded precision audit tolerance')
        xf=np.array([float(v.mid()) for v in x]);z=xf/self.Q.cs;y=np.r_[z[3],z[np.flatnonzero((self.S.collev>1)&~self.E.high)]]
        guards=self.G.value(y);metrics=self.G.metrics(y)
        self.calls+=1
        return dict(q=q.copy(),x=x,phi=phi,g=g,H=H,res=arb(2*phi).sqrt(),raw=max(abs(v).upper() for v in F),constraints=upper(c),
                    orth=upper(A.transpose()*r),fiber_span_defect=span,fiber_full_orthogonality=fullorth,fiber_constraint_defect=fiber_constraint_defect,guards=guards,metrics=metrics,seconds=time.time()-started,ncorrect=ncorrect,
                    float_g=floats(g).ravel(),float_H=floats(H),float_GN=floats(GN),tangent=tangent,residual_vector=r,residual_derivative=residual_derivative)

def predict(c,p):
    """First derivative of the optimized constrained graph, modulo null fiber."""
    change=c['tangent']*acol([arb(float(v)) for v in p])
    return [(v+change[i,0]).mid() for i,v in enumerate(c['x'])]

def main(args):
    source,tag=args[:2];budget=int(args[2]) if len(args)>2 else 0;P=HP(source);t=time.time();c=P.evaluate(P.q0);q=P.q0.copy();radius=float(args[3]) if len(args)>3 else 1e-5;history=[];status='evaluation only'
    out=Path('swarm/X12/runs')/tag
    def save(c,status):
        if P.projection is not None:c=P.projection.lift(P,c)
        rec=dict(stage=10,source=source,method=f'{ctx.dps}-digit Arb polynomial graph and exact Hessian',precision_digits=ctx.dps,status=status,free_columns=P.free,step_model=os.environ.get('X12_STEP','exact'),
                 objective_representation='explicit28-equivalent-metric' if P.projection is not None else 'all235',fiber_active=P.nactive,fiber_size=P.nfiber,
                 weighted_residual=str(c['res']),max_raw_residual=str(c['raw']),constraints=c['constraints'],fiber_orthogonality=c['orth'],fiber_span_defect=c['fiber_span_defect'],fiber_full_orthogonality=c['fiber_full_orthogonality'],fiber_constraint_defect=c['fiber_constraint_defect'],
                 gradient=c['float_g'].tolist(),hessian=c['float_H'].tolist(),hessian_eigenvalues=np.linalg.eigvalsh(c['float_H']).tolist(),
                 metrics=c['metrics'].tolist(),thresholds=P.G.thresholds.tolist(),guards=c['guards'].tolist(),history=history,
                 coefficients=[str(v.mid()) for v in c['x']],max_coefficient=max(float(abs(v).upper()) for v in c['x']),u_perp=float(c['x'][3].mid()),
                 seconds=time.time()-t,curvature_audit=curvature_audit(c['H'],c['g']))
        if P.projection is not None:rec.update(lift_residual=c['lift_residual'],lift_defect=c['lift_defect'])
        # Arb midpoint strings may carry display uncertainty; exact dyadic midpoint export uses 100 decimal digits.
        rec['coefficients']=[v.mid().str(110, radius=False) for v in c['x']]
        out.with_suffix('.json').write_text(json.dumps(rec,indent=2))
        print('SAVE',json.dumps({k:v for k,v in rec.items() if k not in ['coefficients','history','hessian','gradient']}),flush=True)
    print('INITIAL',str(c['res']),'constraints',c['constraints'],'orth',c['orth'],'eval seconds',c['seconds'],flush=True);save(c,status)
    for it in range(budget):
        g=c['float_g'];hstep=c['float_GN'] if os.environ.get('X12_STEP','exact')=='gn' else c['float_H']
        H=(hstep+hstep.T)/2
        # Remove the objective magnitude from the trust eigensolver's absolute
        # regularization floor; this is the identical quadratic subproblem.
        scale=max(np.max(abs(H)),np.linalg.norm(g),1e-300)
        p,ev,shift=trust_step(H/scale,g/scale,radius);pred=-g@p-.5*p@H@p
        ok=False;ratio=None;trial_guards=None;trial_metrics=None;trial_error=None
        try:
            cn=P.evaluate(q+p,predict(c,p))
            trial_guards=cn['guards'].tolist();trial_metrics=cn['metrics'].tolist()
            if min(cn['guards'][1:])>0 and pred>0:
                ratio=float(((c['phi']-cn['phi'])/arb(float(pred))).mid());ok=ratio>.05
        except (ValueError,ZeroDivisionError,ArithmeticError) as exc:
            trial_error=type(exc).__name__+': '+str(exc)[:120];print('TRIAL FAILED',trial_error,flush=True)
        if ok:
            q=q+p;c=cn
            if ratio>.75 and np.linalg.norm(p)>.8*radius:radius=min(radius*1.8,.5)
            elif ratio<.25:radius*=.5
        else:radius*=.35
        row=dict(it=it,residual=str(c['res']),gradient=float(np.linalg.norm(c['float_g'])),min_hessian=float(np.min(np.linalg.eigvalsh(c['float_H']))),radius=radius,
                 accepted=bool(ok),ratio=ratio,metrics=c['metrics'].tolist(),trial_guards=trial_guards,trial_metrics=trial_metrics,trial_error=trial_error,seconds=time.time()-t)
        history.append(row);print(json.dumps(row),flush=True)
        if ok or it%5==0:save(c,'active checkpoint')
        if radius<1e-10:status='trust radius collapsed';break
        if float(c['res'].mid())<1e-65:status='small residual';break
    else:
        if budget:status='budget'
    save(c,status)
if __name__=='__main__':main(sys.argv[1:])
