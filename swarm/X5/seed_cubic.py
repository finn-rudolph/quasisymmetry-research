"""Third-order formal compatibility along the two real quadratic-null directions.

Float64 evidence only; full stage12 cokernel, analytic-family control, and
second-order correction freedom are included. No unprojected residual floor is
interpreted as an obstruction.
"""
import time
from chart_seed import *

t0=time.time();N=12;S=mk(N,.3,free=True);S.chunk=64;y,T,info=build(S)
St=Stage(S);J=St.J(y);L=np.where(S.degy<=6)[0];H=np.where(S.degy>6)[0]
lo=np.where(St.lv<=6)[0];hi=np.where(St.lv>6)[0]
u0,s0,v0=np.linalg.svd(J[np.ix_(lo,L)],full_matrices=True);T6=v0[198:].T
u1,s1,v1=np.linalg.svd(J[np.ix_(hi,H)],full_matrices=True);k1=1077
Up=u1[:,k1:];Jhl=J[np.ix_(hi,L)]
u2,s2,v2=np.linalg.svd(Up.T@Jhl@T6,full_matrices=True);k2=49
B=T6@v2[k2:].T;V=np.zeros((S.ny,5));V[L]=B
V[H]=-v1[:k1].T@((u1[:,:k1].T@(Jhl@B))/s1[:k1,None])
Qhi=Up@u2[:,k2:];W=np.zeros((len(St.lv),Qhi.shape[1]));W[hi]=Qhi
W[lo]=-u0[:,:198]@((v0[:198]@(Jhl.T@Qhi))/s0[:198,None]);W,_=np.linalg.qr(W)

def right_inverse(rhs):
    dl=v0[:198].T@((u0[:,:198].T@rhs[lo])/s0[:198])
    rr=rhs[hi]-Jhl@dl
    dl+=T6@v2[:k2].T@((u2[:,:k2].T@(Up.T@rr))/s2[:k2])
    dh=v1[:k1].T@((u1[:,:k1].T@(rhs[hi]-Jhl@dl))/s1[:k1])
    out=np.zeros(S.ny);out[L]=dl;out[H]=dh;return out

params=np.array([-.75,1.,1.]);P=[]
for i in range(3):
    pp=params.copy();pm=params.copy();pp[i]+=1e-5;pm[i]-=1e-5
    yp,_,_=build(S,parameters=pp);ym,_,_=build(S,parameters=pm)
    P.append((yp[L]-ym[L])/(2e-5))
uf,sf,vf=np.linalg.svd(B.T@np.array(P).T,full_matrices=True);TV=V@uf
keep=np.where(St.keep)[0]
def F(x):return S.residual(x)[keep]
second=jax.jit(lambda x,v,w:jax.jvp(lambda z:jax.jvp(F,(z,),(v,))[1],(x,),(w,))[1])
third=jax.jit(lambda x,v:jax.jvp(lambda z:second(z,v,v),(x,),(v,))[1])
yy=jnp.asarray(y)
f2=lambda v,w:np.asarray(second(yy,jnp.asarray(v),jnp.asarray(w)))
Q3=np.column_stack([W.T@f2(TV[:,3],TV[:,3]),2*W.T@f2(TV[:,3],TV[:,4]),W.T@f2(TV[:,4],TV[:,4])])
uq,sq,vq=np.linalg.svd(Q3,full_matrices=False);a,b,c=vq[0];roots=np.roots([c,b,a])
directions=[('family',TV[:,0])]+[(f'cone{i}',(TV[:,3]+r*TV[:,4])/np.sqrt(1+r*r)) for i,r in enumerate(roots)]
for tag,v in directions:
    ff2=f2(v,v);acc=right_inverse(-ff2)
    corr=np.linalg.norm(J@acc+ff2)
    q3=W.T@(np.asarray(third(yy,jnp.asarray(v)))+3*f2(v,acc))
    A=np.column_stack([3*W.T@f2(v,TV[:,i]) for i in range(5)])
    u,sv,vt=np.linalg.svd(A,full_matrices=False)
    rk=0 if tag=='family' else 1
    rem=q3-u[:,:rk]@(u[:,:rk].T@q3)
    print(tag,'quadratic',np.linalg.norm(W.T@ff2),'a2norm',np.linalg.norm(acc),'a2solve',corr,
          'cubic raw',np.linalg.norm(q3),'adjustment sv',sv,'cubic remainder',np.linalg.norm(rem),
          'elapsed',time.time()-t0,flush=True)
print('END',time.time()-t0,flush=True)
