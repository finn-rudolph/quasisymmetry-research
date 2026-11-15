"""Pin four low coordinates to follow one quadratic-null direction off the exact family.

No claim that a finite-amplitude residual is a zero; report all corrections/gaps.
Usage: pinned.py tag --amplitude .05 --cone 0 --its 12
"""
import argparse,time,json
from chart_seed import *

class AnchoredStage(Stage):
    def __init__(self,S,L,anchor,target):
        super().__init__(S);keep=np.where(self.keep)[0]
        self.lv=np.r_[self.lv,np.ones(len(target),dtype=int)]
        def residual(y):
            return jnp.concatenate([S.residual(y)[keep],jnp.asarray(anchor)@y[L]-target])
        self.residual_ad=residual
        self._F=jax.jit(residual)
        self._J=jax.jit(lambda y,V:jax.vmap(lambda v:jax.jvp(residual,(y,),(v,))[1])(V))
    def F(self,y):return np.asarray(self._F(jnp.asarray(y)))
    def J(self,y):
        cols=[]
        for s in range(0,self.S.ny,self.S.chunk):
            n=min(self.S.chunk,self.S.ny-s);V=np.zeros((self.S.chunk,self.S.ny))
            V[np.arange(n),s+np.arange(n)]=1
            cols.append(np.asarray(self._J(jnp.asarray(y),jnp.asarray(V)))[:n])
        return np.concatenate(cols).T

ap=argparse.ArgumentParser();ap.add_argument('tag');ap.add_argument('--amplitude',type=float,default=.05)
ap.add_argument('--cone',type=int,default=0);ap.add_argument('--its',type=int,default=12)
ap.add_argument('--start');ap.add_argument('--tol',type=float,default=1e-14)
args=ap.parse_args();out=os.path.join(os.path.dirname(__file__),'runs');t0=time.time()
S=mk(11,.3,free=True);S.chunk=64;y0,T,info=build(S)
B0=Blocks(Stage(S));D0=structure(B0,y0,base_dim=8);L=B0.cL
E=np.loadtxt(os.path.join(out,'seed_full_directions_N12.txt'))
Q3=np.loadtxt(os.path.join(out,'seed_full_quadratic_N12.txt'))
_,_,vt=np.linalg.svd(Q3,full_matrices=False);a,b,c=vt[0];roots=np.roots([c,b,a])
t=float(roots[args.cone]);direction=(E[:,0]+t*E[:,1])/np.sqrt(1+t*t)
params=np.array([-.75,1.,1.]);P=[]
for i in range(3):
    pp=params.copy();pm=params.copy();pp[i]+=1e-5;pm[i]-=1e-5
    yp,_,_=build(S,parameters=pp);ym,_,_=build(S,parameters=pm)
    P.append((yp[L]-ym[L])/(2e-5))
Q,_=np.linalg.qr(np.column_stack(P));anchor=np.vstack([Q.T,direction])
target=anchor@y0[L];target[-1]+=args.amplitude
St=AnchoredStage(S,L,anchor,target);Bk=Blocks(St);Bk.ranks=dict(lo=202,m10=572,f=233)
V,W=lifts(B0,D0);y=y0+args.amplitude*V@(D0['B6'].T@direction)
if args.start:y=load_vec(args.start)
y,nc,D=feasible_optimal(Bk,y,nb=4,its=10,tol=args.tol)
EH=ExactHessian(Bk);tr=.02
trace=open(os.path.join(out,args.tag+'.jsonl'),'w',buffering=1)
np.savetxt(os.path.join(out,args.tag+'_anchor.txt'),np.column_stack([anchor,target]),fmt='%.17e')
for it in range(args.its+1):
    rec=dict(it=it,amplitude=args.amplitude,cone=args.cone,obj=float(D['obj']),constraint=float(nc),
             low_displacement=float(np.linalg.norm(y[L]-y0[L])),seconds=time.time()-t0)
    print(args.tag,it,rec,flush=True)
    np.save(os.path.join(out,args.tag+'.npy'),y)
    np.savetxt(os.path.join(out,args.tag+'_coefficients.txt'),y,fmt='%.17e')
    if it==args.its or D['obj']<3e-14 or nc>1e-8:
        trace.write(json.dumps(rec)+'\n');break
    g,H,hi=EH(y,D);w=np.linalg.eigvalsh(H);ok=False
    for attempt in range(8):
        step=trust_step(g,H,tr);pred=-(g@step+.5*step@H@step)
        yt,nct,Dt=feasible_optimal(Bk,y+EH.optimal_lift@step,nb=4,its=8,tol=args.tol)
        act=.5*(D['obj']**2-Dt['obj']**2);ratio=act/pred if pred>0 else -1
        if nct<1e-10 and act>0 and ratio>.02:ok=True;break
        tr/=2
    rec.update(gradient=float(np.linalg.norm(g)),eigenvalues=w.tolist(),ratio=float(ratio),accepted=ok)
    trace.write(json.dumps(rec)+'\n')
    print('  step',ok,'ratio',ratio,'tr',tr,'eig',w,flush=True)
    if not ok:break
    y,nc,D=yt,nct,Dt
    if ratio>.7:tr=min(.1,tr*2)
    elif ratio<.2:tr/=2
trace.close();np.save(os.path.join(out,args.tag+'.npy'),y)
print('END',args.tag,'obj',D['obj'],'constraint',nc,'seconds',time.time()-t0,flush=True)
