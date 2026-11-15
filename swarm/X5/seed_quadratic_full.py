"""Full stage-11/12 cokernel quadratic obstruction (does not assume Z11 is smooth).

Uses affine elimination above level6, and includes inherited stage11 conditions
in the stage12 test. Expected ranks are monitored, not inferred as exact.
"""
import argparse,time
from chart_seed import *

ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,default=12);args=ap.parse_args()
N=args.N;t0=time.time();S=mk(N,.3,free=True);S.chunk=64
y,T,info=build(S);St=Stage(S);J=St.J(y)
L=np.where(S.degy<=6)[0];H=np.where(S.degy>6)[0]
lo=np.where(St.lv<=6)[0];hi=np.where(St.lv>6)[0]
u0,s0,v0=np.linalg.svd(J[np.ix_(lo,L)],full_matrices=True);T6=v0[198:].T
u1,s1,v1=np.linalg.svd(J[np.ix_(hi,H)],full_matrices=True)
k1={11:805,12:1077}[N]
Up=u1[:,k1:];Jhl=J[np.ix_(hi,L)]
u2,s2,v2=np.linalg.svd(Up.T@Jhl@T6,full_matrices=True)
k2=49;B=T6@v2[k2:].T
print('N',N,'high gap',np.log10(s1[k1-1]/s1[k1]),'condition gap',np.log10(s2[k2-1]/s2[k2]),'base',B.shape[1],flush=True)
V=np.zeros((S.ny,B.shape[1]));V[L]=B
V[H]=-v1[:k1].T@((u1[:,:k1].T@(Jhl@B))/s1[:k1,None])
Qhi=Up@u2[:,k2:]
W=np.zeros((len(St.lv),Qhi.shape[1]));W[hi]=Qhi
W[lo]=-u0[:,:198]@((v0[:198]@(Jhl.T@Qhi))/s0[:198,None])
W,_=np.linalg.qr(W)
print('full coker dim',W.shape[1],'defect',np.linalg.norm(W.T@J),'tangent defect',np.linalg.norm(J@V),flush=True)
params=np.array([-.75,1.,1.]);P=[]
for i in range(3):
    pp=params.copy();pm=params.copy();pp[i]+=1e-5;pm[i]-=1e-5
    yp,_,_=build(S,parameters=pp);ym,_,_=build(S,parameters=pm)
    P.append((yp[L]-ym[L])/(2e-5))
P=np.array(P).T
uf,sf,vf=np.linalg.svd(B.T@P,full_matrices=True);TV=V@uf
keep=np.where(St.keep)[0]
def F(x):return S.residual(x)[keep]
second=jax.jit(lambda x,v,w:jax.jvp(lambda z:jax.jvp(F,(z,),(v,))[1],(x,),(w,))[1])
qq={}
for i,j in [(0,0),(0,3),(0,4),(1,1),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4),(4,4)]:
    zz=np.asarray(second(jnp.asarray(y),jnp.asarray(TV[:,i]),jnp.asarray(TV[:,j])))
    qq[i,j]=W.T@zz
    print('pair',i,j,'norm',np.linalg.norm(qq[i,j]),flush=True)
Q3=np.column_stack([qq[3,3],2*qq[3,4],qq[4,4]])
U,sv,VT=np.linalg.svd(Q3,full_matrices=False)
print('quadratic singular values',sv,flush=True)
a,b,c=VT[0];print('leading quadratic',VT[0],'eigen',np.linalg.eigvalsh([[a,b/2],[b/2,c]]),flush=True)
for root in np.roots([c,b,a]):
    if abs(root.imag if np.iscomplexobj(root) else 0)<1e-8:
        t=float(root.real);q=np.array([1.,t,t*t])/(1+t*t)
        print('leading null slope',t,'all residual',np.linalg.norm(Q3@q),flush=True)
angles=np.linspace(0,2*np.pi,100001)
vals=np.vstack([np.cos(angles)**2,np.cos(angles)*np.sin(angles),np.sin(angles)**2])
norms=np.linalg.norm(Q3@vals,axis=0)
print('sampled quadratic unit-circle min',norms.min(),'max',norms.max(),flush=True)
out=os.path.join(os.path.dirname(__file__),'runs')
np.savetxt(os.path.join(out,f'seed_full_quadratic_N{N}.txt'),Q3,fmt='%.17e')
np.savetxt(os.path.join(out,f'seed_full_directions_N{N}.txt'),B@uf[:,3:],fmt='%.17e')
print('END elapsed',time.time()-t0,flush=True)
