"""Experimental M19 Phi compatibility in the X11 unit-u chart.

Objective: the Euclidean symmetric-tensor norm of Phi_7/|u0|^11,
after stage-10 and affine-fiber elimination. This is NOT the old chart norm.
Read-only imports; all outputs live in X11. See phi_method.md for scope.
"""
from unit_chart import *
from pjets import PAlg
from itertools import product
from math import factorial


class PhiStage(Stage):
    def __init__(self,S):
        super().__init__(S)
        basekeep=np.where(self.keep)[0][self.lv<11]
        self.lv=np.r_[self.lv[self.lv<11],np.full(36,11)]
        # ExactHessian uses residual_ad; keep is only a compatibility attribute.
        self.keep=np.ones(len(self.lv),bool)
        A=PAlg(9,S.A.rho);self.Aphi=A
        deg7=np.where(A.deg==7)[0];self.deg7=deg7
        tuples=np.array(list(product(range(3),repeat=7)))
        counts=np.array([[np.sum(t==i) for i in range(3)] for t in tuples])
        index=np.array([A.index[tuple(m)] for m in counts])
        weights=np.array([np.prod([factorial(int(k)) for k in m])/factorial(7) for m in counts])
        canonical=np.array([[i for i,k in enumerate(m) for _ in range(k)] for m in A.monos[deg7]])
        take=tuple(canonical[:,i] for i in range(7))
        rootmult=np.sqrt(np.array([factorial(7)/np.prod([factorial(int(k)) for k in m]) for m in A.monos[deg7]]))

        def fields(y):
            X,beta,C,D=S.unpack(y)
            beta,C,D=[z[:A.n] for z in [beta,C,D]]
            Xq=[[S.A.d(X[k],a)[:A.n] for k in range(3)] for a in range(3)]
            Xp,Xb,Xs=Xq;cross=A.cross
            delta=A.dot(Xp,cross(Xb,Xs));idelta=A.inv(delta)
            mu=A.inv(A.mul(beta,delta))
            nu=A.mul(A.mul(beta,A.mul(C,delta)-A.dot(Xb,Xs)),A.inv(A.dot(Xs,Xs)))
            B=[A.mul(beta,Xb[k])+A.mul(nu,Xs[k]) for k in range(3)]
            u=[A.mul(mu,Xs[k]) for k in range(3)]
            gq=[[A.mul(v,idelta) for v in row] for row in [cross(Xb,Xs),cross(Xs,Xp),cross(Xp,Xb)]]
            dx=lambda z,i:sum(A.mul(A.d(z,a),gq[a][i]) for a in range(3))
            F=A.dot(B,B);dF=[dx(F,i) for i in range(3)]
            dB=[[dx(B[j],i) for j in range(3)] for i in range(3)]
            du=[[dx(u[j],i) for j in range(3)] for i in range(3)]
            curl=lambda dv:[dv[1][2]-dv[2][1],dv[2][0]-dv[0][2],dv[0][1]-dv[1][0]]
            W=sum(A.mul(v,v) for row in dB for v in row)+A.mul(D,A.dot(B,curl(dB)))+A.dot(B,curl(du))
            t1=sum(A.mul(sum(dx(du[i][j],i) for i in range(3)),dF[j]) for j in range(3))
            t2=sum(A.mul(du[i][j],dx(dF[i],j)) for i in range(3) for j in range(3))
            phi=t1+2*t2+2*sum(A.mul(u[i],dx(W,i)) for i in range(3))
            Ji=jnp.asarray(gq)[:,:,0];un=jnp.linalg.norm(jnp.asarray(u)[:,0])
            return phi,Ji,un

        def phi_rows(y):
            phi,Ji,un=fields(y)
            T=(phi[index]*weights).reshape((3,)*7)
            P=Ji/(S.A.rho*un)
            for axis in range(7):
                T=jnp.moveaxis(jnp.tensordot(T,P,axes=([axis],[0])),-1,axis)
            return T[take]*rootmult/un**4

        self.phi_rows=jax.jit(phi_rows)
        self.phi_fields=jax.jit(fields)
        def residual(y):return jnp.r_[S.residual(y)[basekeep],phi_rows(y)]
        self.residual_ad=residual;self._F=jax.jit(residual)
        self._J=jax.jit(lambda y,V:jax.vmap(lambda v:jax.jvp(residual,(y,),(v,))[1])(V))

    def F(self,y):return np.asarray(self._F(jnp.asarray(y)))
    def J(self,y):
        cols=[];S=self.S
        for start in range(0,S.ny,S.chunk):
            n=min(S.chunk,S.ny-start);V=np.zeros((S.chunk,S.ny));V[np.arange(n),start+np.arange(n)]=1
            cols.append(np.asarray(self._J(jnp.asarray(y),jnp.asarray(V)))[:n])
        return np.concatenate(cols).T


def audit(S,St,y,tag):
    t0=time.time();v=np.asarray(St.phi_rows(jnp.asarray(y)))
    ph,Ji,un=St.phi_fields(jnp.asarray(y));un=float(un)
    print('PHI',dict(norm=float(np.linalg.norm(v)),max_lower_q=float(np.max(np.abs(np.asarray(ph)[St.Aphi.deg<7]))),seconds=time.time()-t0),flush=True)
    # Independent NumPy Cartesian conversion and manifest formula, at fixed
    # dilation k=4 to control coefficient growth. Multiply Phi_7 by k^11.
    sys.path.insert(0,'swarm/M19')
    from convert import chart_to_cart,to_cart,Cart
    Sf=mk(11,.3,free=True,es=None)
    yy=similarity(S,y,4.,Sf)
    q,B,u,cv,dv,A,err=chart_to_cart(Sf,yy,10)
    Sc=Cart(10,p=None);xc=to_cart(Sc,A,q,B,cv,dv);phc=Sc.phi(xc)
    vc=[]
    for m in St.Aphi.monos[St.deg7]:
        alpha_fac=np.prod([factorial(int(k)) for k in m])
        vc.append(phc[Sc.R.idx[tuple(m)]]*np.sqrt(alpha_fac/factorial(7))*4.**11/un**11)
    vc=np.asarray(vc)
    rng=np.random.default_rng(111);d=np.zeros(S.ny)
    hi=(S.degy>=7)&(S.degy<=10);d[hi]=rng.normal(size=sum(hi))*.001
    vp=np.asarray(St.phi_rows(jnp.asarray(y+d)));vm=np.asarray(St.phi_rows(jnp.asarray(y-d)))
    dz=np.zeros(S.ny);dz[S.degy==11]=rng.normal(size=sum(S.degy==11))
    top=np.asarray(St.phi_rows(jnp.asarray(y+dz)))
    rec=dict(chart_tensor_norm=float(np.linalg.norm(v)),cart_tensor_norm=float(np.linalg.norm(vc)),
             cart_difference=float(np.linalg.norm(v-vc)),cart_relative=float(np.linalg.norm(v-vc)/max(np.linalg.norm(vc),1e-300)),
             max_cart_stage10=float(np.max(np.abs(Sc.residual(xc)))),inverse_check=err,
             affine_second_difference=float(np.linalg.norm(vp+vm-2*v)),
             affine_relative=float(np.linalg.norm(vp+vm-2*v)/max(np.linalg.norm(vp-vm),1e-300)),
             top11_dependence=float(np.linalg.norm(top-v)),seconds=time.time()-t0)
    print('PHI_AUDIT',json.dumps(rec),flush=True)
    (OUT/(tag+'.json')).write_text(json.dumps(rec,indent=2))


def main():
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag')
    p.add_argument('--audit',action='store_true');p.add_argument('--check',action='store_true')
    p.add_argument('--fd',action='store_true');p.add_argument('--chunk',type=int,default=8)
    p.add_argument('--equilibrate',action='store_true')
    p.add_argument('--equilibrate-rows',action='store_true')
    p.add_argument('--orthonormal-null',action='store_true')
    p.add_argument('--fiber-block-scale',action='store_true')
    p.add_argument('--hold-signs',action='store_true')
    p.add_argument('--its',type=int,default=30);p.add_argument('--seconds',type=float,default=420.)
    p.add_argument('--tr',type=float,default=.01);p.add_argument('--tr-max',type=float,default=.2)
    p.add_argument('--tol',type=float,default=3e-12);p.add_argument('--accept-tol',type=float,default=1e-10)
    p.add_argument('--predict-correction',action='store_true')
    p.add_argument('--retract-iterations',type=int,default=6)
    args=p.parse_args();S=unit_mk(11);S.chunk=args.chunk;y=load_vec(args.source);St=PhiStage(S)
    if args.audit:audit(S,St,y,args.tag);return
    if args.equilibrate or args.equilibrate_rows or args.orthonormal_null or args.fiber_block_scale:
        from scaled_structure import structure as eq_structure
        search._eh_module.structure=functools.partial(eq_structure,row_equilibrate=args.equilibrate_rows,
                                                     orthonormal_null=args.orthonormal_null,
                                                     fiber_block_scale=args.fiber_block_scale)
        print('COLUMN_EQUILIBRATION enabled; internal row scaling',args.equilibrate_rows,
              '; original residual norms and physical guards unchanged',flush=True)
    Bk=Blocks(St);Bk.ranks=dict(lo=197,m10=572,f=17);Bk.base_dim=8;EH=ExactHessian(Bk)
    def phi_metrics(Bk,y,D):
        rec=unit_metrics(Bk,y,D)
        rec['objective_name']='Phi_7 physical symmetric tensor / |u0|^11'
        rec['column_equilibration']=args.equilibrate or args.equilibrate_rows or args.orthonormal_null or args.fiber_block_scale
        if 'scaling' in D:rec['scaling']=D['scaling']
        return rec
    search.all_metrics=phi_metrics
    original_guards=search.guards
    initial_rank=low_metrics(S,y)
    rank_sign=np.sign(initial_rank['signed_rank_cross'])
    G_sign=np.sign(float(S.unpack(jnp.asarray(y))[1][0]))
    def phi_guards(rec):
        out=original_guards(rec);out.pop('C',None)
        out.update(es_chart=rec['es_over_u4']/1e-5,killing=rec['K4']/.0003,killing_absolute=rec['killing_singular_values'][-1]/.05)
        if args.hold_signs:
            out.update(signed_rank=rank_sign*rec['signed_rank_cross']/.003,
                       signed_G=G_sign*rec['beta_over_u']/.05)
        return out
    search.guards=phi_guards
    if args.check:
        y,nc,D=feasible_optimal(Bk,y,tol=args.tol,its=6)
        rec=phi_metrics(Bk,y,D);g,H,hi=EH(y,D);w,V=np.linalg.eigh(H)
        rec.update(constraint=nc,gradient=float(np.linalg.norm(g)),gradient_over_value=float(np.linalg.norm(g)/(.5*D['obj']**2)),
                   hessian_eigenvalues=w.tolist(),objective_name='Phi_7 physical symmetric tensor / |u0|^11',gaps=D['gaps'])
        print('PHI_CHECK',json.dumps(rec),flush=True)
        if args.fd:
            for j in [0,len(w)-1]:
                for h in [.001,.00025]:
                    grads=[];vals=[];cs=[];v=V[:,j]
                    for sg in [1,-1]:
                        yp,cn,Dp=feasible_optimal(Bk,y+EH.optimal_lift@(sg*h*v),tol=3e-14,its=6)
                        grads.append(D['B6'].T@Dp['B6']@(Dp['Abt'].T@Dp['bt']))
                        vals.append(.5*Dp['obj']**2);cs.append(cn)
                    hv=(grads[0]-grads[1])/(2*h)
                    print('PHI_FD',j,h,'constraint',max(cs),'curvature',v@hv,'AD',w[j],
                          'hvp_relative',np.linalg.norm(hv-H@v)/max(np.linalg.norm(H@v),1e-300),
                          'grad_FD',(vals[0]-vals[1])/(2*h),'AD',g@v,flush=True)
        np.savetxt(OUT/(args.tag+'_coefficients.txt'),y,fmt='%.17e')
        (OUT/(args.tag+'.json')).write_text(json.dumps(rec,indent=2))
    else:search.run(Bk,EH,y,args.tag,args)

if __name__=='__main__':main()
