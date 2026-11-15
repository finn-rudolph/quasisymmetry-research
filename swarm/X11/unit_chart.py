"""Alternative gauge: |u0|=1, e_s0 free. Same physical normalized family.
This avoids very uneven row weights when original |u0| grows. It is an
independent coordinate/conditioning check, not a different field equation.
"""
from search import *
import search
from m2lib import sfix_chart

def unit_mk(N,rho=.3):
    S=sfix_chart(N,rho=rho,fix_Xe=rho,fix_C=None,fix_es=None)
    S.free=False;S.chunk=64
    return S

def reflect_unit(S,y):
    """Exact e_s sign involution for a unit-u, free-e_s chart; see proof."""
    assert S.fix_es is None and S.fix_C is None
    z=y.copy()
    for k in range(3):
        z[S.off[k]:S.off[k+1]]*=(-1.)**(S.A.monos[S.xfree[k],2]+int(k==2))
    z[S.off[4]:]*=-1
    return z

def similarity(Sa,ya,k,Sb):
    if Sa.fix_Xe is not None or Sa.fix_C is not None:
        Sf=mk(Sa.N,Sa.A.rho,free=True,es=Sa.fix_es)
        ya=rescale(Sa,ya,Sf);Sa=Sf
    z=ya.copy();A=Sa.A
    for i in range(3):z[Sa.off[i]:Sa.off[i+1]]*=k**(1-2*A.monos[Sa.xfree[i],2])
    z[Sa.off[3]:]/=k
    # Sa in this conversion has free u0 so the scaled coefficient is present.
    return rescale(Sa,z,Sb)

class InvariantFace(Stage):
    """An exact extra low constraint beta0 beta_p=signed_E, in unit-u gauge.
    At feasible chart points |grad F cross grad G|=|beta0 beta_p|.
    Including the row in ExactHessian includes its full Lagrange curvature.
    """
    def __init__(self,S,signed_E,base=None):
        super().__init__(S)
        if base is None:base=Stage(S)
        self.keep=base.keep;self.lv=base.lv
        keep=np.where(self.keep)[0]
        base_residual=getattr(base,'residual_ad',lambda y:S.residual(y)[keep])
        self.keep=np.r_[self.keep,True];self.lv=np.r_[self.lv,1]
        def residual(y):
            X,beta,_,_=S.unpack(y)
            un=X[2][S.ie]/S.A.rho
            face=beta[0]*S.A.d(beta,0)[0]/un**2-signed_E
            return jnp.r_[base_residual(y),face]
        self.residual_ad=residual;self._F=jax.jit(residual)
        self._J=jax.jit(lambda y,V:jax.vmap(lambda v:jax.jvp(residual,(y,),(v,))[1])(V))
    def F(self,y):return np.asarray(self._F(jnp.asarray(y)))
    def J(self,y):
        cols=[];S=self.S
        for a in range(0,S.ny,S.chunk):
            n=min(S.chunk,S.ny-a);V=np.zeros((S.chunk,S.ny));V[np.arange(n),a+np.arange(n)]=1
            cols.append(np.asarray(self._J(jnp.asarray(y),jnp.asarray(V)))[:n])
        return np.concatenate(cols).T

def unit_metrics(Bk,y,D):
    S=Bk.S;A=S.A;d=S.parts(jnp.asarray(y));X,be,C,dd=S.unpack(jnp.asarray(y));X=np.asarray(X)
    xq=np.asarray(d['Xq'])[:,:,0].T;inv=np.linalg.inv(xq);u=xq[:,2];un=np.linalg.norm(u)
    Uq=np.array([[float(A.d(A.d(jnp.asarray(X[k]),2),i)[0]) for i in range(3)] for k in range(3)])
    ux=Uq@inv;strain=(ux+ux.T)/2;gp=inv[0];gauge=(np.outer(u,gp)+np.outer(gp,u))/2
    sg=strain-gauge*np.sum(strain*gauge)/np.sum(gauge*gauge)
    ee=S.e_series(d);es=float(A.d(ee,2)[0])
    T=np.zeros((A.n,A.n));T[0,0]=1;P=inv/(un*A.rho)
    for j in range(1,A.n):
        m=A.monos[j].copy();ax=int(np.where(m>0)[0][0]);m[ax]-=1;prior=T[:,A.index[tuple(m)]]
        for k in range(3):T[A.dsrc[k],j]+=P[ax,k]*prior[A.dtgt[k]]
    normal=un*(X@T.T)
    growth=[float(np.max(np.abs(normal[:,A.deg==k]))) for k in range(1,S.N+1)]
    m=magnetic_metrics(y,S)
    rec=dict(beta0=float(be[0]),C0=float(C[0]),D0=float(dd[0]),u0=float(un),C_over_u=float(C[0]/un),
             Cprime_over_u=float(A.d(C,0)[0]/un),D_over_u=float(dd[0]/un),
             es_over_u4=es/un**4,beta_over_u=float(be[0]/un),strain=float(np.linalg.norm(strain)),
             strain_normal=float(np.linalg.norm(strain)/un**2),strain_mod_flux=float(np.linalg.norm(sg)/un**2),
             Xq_condition=float(np.linalg.cond(xq)),normal_growth=(growth[9]/growth[3])**(1/6),
             normal_growth_low=(growth[5]/growth[2])**(1/3),normal_coefficients=growth,
             normal_objective=float(D['obj']),raw_objective=float(D['obj']),gradp_margin=float(1-(C[0]/un)**2),
             s46=float(D['gaps']['cond'][2]),s46_relative=float(D['cond_sv'][45]/D['cond_sv'][0]),
             condition_gap=float(D['gaps']['cond'][1]),gap_m10=float(D['gaps']['m10'][1]),
             m10_relative=float(D['gaps']['m10'][2]),gap_fiber=float(D['gaps']['f'][1]),
             multiplier_fiber_residual=float(D['fiber_residual']),K4=float(m['physical'][4]['ratio']),
             K2=float(m['physical'][2]['ratio']),killing_singular_values=m['physical'][4]['sv'])
    rec.update(low_metrics(S,y))
    rec['column_equilibration']='scaling' in D
    if 'scaling' in D:rec['scaling']=D['scaling']
    if 'canonical_fiber' in D:rec['canonical_fiber']=D['canonical_fiber']
    if 'minimum_high_norm' in D:rec['minimum_high_norm']=D['minimum_high_norm']
    return rec

def main():
    p=argparse.ArgumentParser();p.add_argument('start');p.add_argument('tag')
    p.add_argument('--its',type=int,default=30);p.add_argument('--tr',type=float,default=.02)
    p.add_argument('--tr-max',type=float,default=.2);p.add_argument('--unit-input',action='store_true')
    p.add_argument('--rho',type=float,default=.3);p.add_argument('--input-rho',type=float,default=.3)
    p.add_argument('--E-face',type=float)
    p.add_argument('--es-gauge',action='store_true')
    p.add_argument('--reflect-negative-es',action='store_true')
    p.add_argument('--k-min',type=float,default=.001)
    p.add_argument('--k-absolute-min',type=float,default=0.)
    p.add_argument('--C-min',type=float,default=.02)
    p.add_argument('--E-min',type=float,default=.003)
    p.add_argument('--hold-signs',action='store_true')
    p.add_argument('--condition-min',type=float,default=1e-11)
    p.add_argument('--strain-min',type=float,default=.005)
    p.add_argument('--predict-correction',action='store_true')
    p.add_argument('--equilibrate',action='store_true')
    p.add_argument('--equilibrate-rows',action='store_true')
    p.add_argument('--orthonormal-null',action='store_true')
    p.add_argument('--fiber-block-scale',action='store_true')
    p.add_argument('--canonical-fiber',action='store_true')
    p.add_argument('--minimize-high-norm',action='store_true')
    p.add_argument('--repair-high',type=int,default=0)
    p.add_argument('--tol',type=float,default=3e-12);p.add_argument('--accept-tol',type=float,default=1e-10)
    p.add_argument('--polish-strong',type=int,default=0)
    p.add_argument('--polish-rounds',type=int,default=2)
    p.add_argument('--retract-iterations',type=int,default=6)
    p.add_argument('--seconds',type=float,default=0)
    p.add_argument('--check',action='store_true');p.add_argument('--fd',action='store_true')
    p.add_argument('--fd-step',type=float,default=.002)
    p.add_argument('--fd-adaptive',action='store_true');args=p.parse_args()
    S=mk(11,args.rho,free=True) if args.es_gauge else unit_mk(11,args.rho)
    S.chunk=64
    z=load_vec(args.start)
    if args.unit_input:
        So=unit_mk(11,args.input_rho)
        if args.es_gauge:
            es=float(So.A.d(So.e_series(So.parts(jnp.asarray(z))),2)[0])
            y=similarity(So,z,es**.25,S)
        else:y=rescale(So,z,S)
    else:
        So=mk(11,args.input_rho,free=True);un=np.linalg.norm(np.asarray(So.parts(jnp.asarray(z))['Xq'])[2,:,0])
        y=rescale(So,z,S) if args.es_gauge else similarity(So,z,un,S)
    if args.reflect_negative_es:
        if args.es_gauge:raise ValueError('reflection requires the unit-u chart')
        es=float(S.A.d(S.e_series(S.parts(jnp.asarray(y))),2)[0])
        if es<0:
            y=reflect_unit(S,y)
            print('REFLECTED negative e_s',es,'with C,D signs reversed',flush=True)
    base=NormalizedStage(S) if args.es_gauge else Stage(S)
    if args.E_face is not None:
        beta=S.unpack(jnp.asarray(y))[1];sgn=np.sign(float(beta[0]*S.A.d(beta,0)[0]))
        St=InvariantFace(S,sgn*args.E_face,base)
    else:St=base
    Bk=Blocks(St);Bk.ranks=dict(lo=197+int(args.es_gauge)+int(args.E_face is not None),m10=572,f=233)
    Bk.base_dim=7 if args.E_face is not None else 8;EH=ExactHessian(Bk)
    if args.canonical_fiber:
        from canonical_fiber import feasible_optimal as cf_feasible
        search._original_feasible=cf_feasible
        print('CANONICAL_FIBER enabled; zero-high particular solution then active-fiber optimum',flush=True)
    if args.minimize_high_norm:
        if args.canonical_fiber:raise ValueError('Choose one high-representative variant')
        from minimum_high_norm import feasible_optimal as mh_feasible
        search._original_feasible=functools.partial(mh_feasible,repair_high=args.repair_high)
        print('MINIMUM_HIGH_NORM enabled; orthogonal joint-nullspace projection',flush=True)
    if args.equilibrate or args.equilibrate_rows or args.orthonormal_null or args.fiber_block_scale:
        from scaled_structure import structure as eq_structure
        search._eh_module.structure=functools.partial(eq_structure,row_equilibrate=args.equilibrate_rows,
                                                     orthonormal_null=args.orthonormal_null,
                                                     fiber_block_scale=args.fiber_block_scale)
        print('COLUMN_EQUILIBRATION enabled; internal row scaling',args.equilibrate_rows,
              '; original residual norms and physical guards unchanged',flush=True)
    search.all_metrics=unit_metrics
    original_guards=search.guards
    initial_rank=low_metrics(S,y)
    rank_sign=np.sign(initial_rank['signed_rank_cross'])
    G_sign=np.sign(float(S.unpack(jnp.asarray(y))[1][0]))
    def run_guards(rec):
        out=original_guards(rec)
        out.update(es_chart=rec['es_over_u4']/1e-5,killing=rec['K4']/args.k_min,
                   rank_cross=rec['invariant_cross']/args.E_min,
                   conditioning=rec['s46_relative']/args.condition_min,
                   strain=rec['strain_mod_flux']/args.strain_min)
        if args.hold_signs:
            out.update(signed_rank=rank_sign*rec['signed_rank_cross']/args.E_min,
                       signed_G=G_sign*rec['beta_over_u']/.05)
        if args.k_absolute_min>0:
            out['killing_absolute']=rec['killing_singular_values'][-1]/args.k_absolute_min
        if args.C_min>0:out['C']=abs(rec['C_over_u'])/args.C_min
        else:out.pop('C',None)
        return out
    search.guards=run_guards
    if args.check:
        y,nc,D=feasible_optimal(Bk,y,tol=min(args.tol,1e-12),its=args.retract_iterations)
        rec=unit_metrics(Bk,y,D);g,H,hi=EH(y,D)
        rec.update(constraint=nc,gradient=float(np.linalg.norm(g)),hessian_eigenvalues=np.linalg.eigvalsh(H).tolist())
        print('UNIT_CHECK',json.dumps(rec),flush=True)
        if args.fd:
            w,V=np.linalg.eigh(H)
            for j in [0,len(w)-1]:
                v=V[:,j]
                hs=min(1.,.05*D['obj']/(args.fd_step*np.sqrt(max(abs(w[j]),1e-300)))) if args.fd_adaptive else 1.
                for h in [args.fd_step*hs,args.fd_step*hs/4]:
                    grads=[];vals=[];cs=[]
                    for sg in [1,-1]:
                        yp,cn,Dp=feasible_optimal(Bk,y+EH.optimal_lift@(sg*h*v),tol=3e-14,its=args.retract_iterations)
                        grads.append(D['B6'].T@Dp['B6']@(Dp['Abt'].T@Dp['bt']))
                        vals.append(.5*Dp['obj']**2);cs.append(cn)
                    hv=(grads[0]-grads[1])/(2*h)
                    print('UNIT_FD',j,h,'constraint',max(cs),'curvature',v@hv,'AD',w[j],
                          'energy_curvature',(vals[0]+vals[1]-D['obj']**2)/(h*h),
                          'hvp_relative',np.linalg.norm(hv-H@v)/max(np.linalg.norm(H@v),1e-30),
                          'grad_FD',(vals[0]-vals[1])/(2*h),'AD',g@v,flush=True)
        np.save(OUT/(args.tag+'.npy'),y);np.savetxt(OUT/(args.tag+'_coefficients.txt'),y,fmt='%.17e')
        (OUT/(args.tag+'.json')).write_text(json.dumps(rec,indent=2))
    else:search.run(Bk,EH,y,args.tag,args)
if __name__=='__main__':main()
