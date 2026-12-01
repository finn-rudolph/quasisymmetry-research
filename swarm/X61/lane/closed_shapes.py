"""Search directly on spatially closed toroidal curves. No frame shooting in this chart.
The formulas use a rotating orthonormal cylindrical basis and arclength primitives.
"""
import argparse,json,warnings
import numpy as np
from scipy.optimize import least_squares

class Closed:
    def __init__(self,case,turn,N,n=None,identity_contrast=None):
        self.case=case;self.turn=turn;self.N=N;self.n=n or max(128,16*N)
        self.t=2*np.pi*np.arange(self.n)/self.n
        rt=np.outer(np.arange(1,N+1),self.t)
        cs=np.cos(rt);sn=np.sin(rt)
        self.rb=cs if case=='A' else np.vstack([cs,sn])
        self.zb=sn if case=='A' else np.vstack([sn,cs])
        self.ncoef=len(self.rb)
        k=np.fft.fftfreq(self.n,1/self.n);k[self.n//2]=0
        self.iw=1j*k;self.P=np.zeros(self.n,dtype=complex)
        np.divide(1,self.iw,out=self.P,where=self.iw!=0)
        self.weights=np.ones(4)
        self.identity_contrast=identity_contrast
    def diff(self,f,j=1):
        return np.fft.ifft(self.iw**j*np.fft.fft(f,axis=-1),axis=-1).real
    def prim(self,f):
        return np.fft.ifft(self.P*np.fft.fft(f,axis=-1),axis=-1).real
    def calc(self,v,diagnose=False):
        v=np.atleast_2d(v);j=self.ncoef
        C=self.turn
        lograd=v[:,:j]@self.rb;Z=v[:,j:2*j]@self.zb
        rad=np.exp(lograd)
        rad1=self.diff(rad);rad2=self.diff(rad,2);rad3=self.diff(rad,3)
        V1=np.stack((rad1,C*rad,self.diff(Z)),axis=-1)
        V2=np.stack((rad2-C*C*rad,2*C*rad1,self.diff(Z,2)),axis=-1)
        V3=np.stack((rad3-3*C*C*rad1,3*C*rad2-C**3*rad,self.diff(Z,3)),axis=-1)
        speed=np.sqrt(np.sum(V1**2,axis=2))
        cross=np.cross(V1,V2);cross2=np.sum(cross**2,axis=2)
        w=cross2/speed**6;u=1/w;y=np.sum(cross*V3,axis=2)/cross2
        def Ds(f):return self.diff(f)/speed
        def mean(f):return np.mean(speed*f,axis=1,keepdims=True)/speed.mean(axis=1,keepdims=True)
        def center(f):return f-mean(f)
        def P(f):return center(self.prim(speed*center(f)))
        x=Ds(np.log(w))/2;dx=Ds(x);dy=Ds(y)
        mprime=2*u*y;m=self.prim(speed*mprime)
        # With A parity the t-primitive is odd. In B translate to weighted center.
        if self.case=='B':m-=mean(w*m)/mean(w)
        R=x*x+y*y;E=R+w/4;q=m*m+u*u
        S=x*dy-y*dx+(R+E)*y
        H=2*E**2+w*w/16-(dx-2*y*y)**2-(dy+2*x*y)**2
        r0=mean(mprime)
        if self.case=='A':
            a=v[:,-2,None];g=v[:,-1,None];V=a*m
            term=w*(-g*q/2+3*V*(dy+2*x*y))-a*(3*dx+(x*x-11*y*y)/2)
            c=-mean(term)/mean(w);phi=w*c+term
            r1=center(E)-P(w*V)
            r2=center(S)-P(P(phi))
            F=3*V**2+1.5*a*a*q+3*a*u*u*(S+2*E*y)
            B0=u*u*(H-2*y*S)
            B1=(2*x*u*u*H+2*u*u*(dy-4*x*y)*S+g*m*q/2-3*c*m
                 +u*V*(2*dx-4*x*x+2*y*y+6*E)+a*u*u*(2*dy-6*x*y)-25*V/8)
            r3=center(B0)+P(B1)-P(P(F))
            d=np.zeros((len(v),1));ff=2*mean(F)
        else:
            r1=center(E);rho2=mean(w*q)/mean(w);rho=np.sqrt(rho2)
            X=m*w;Y=(q-rho2)*w/2
            def basis(F,G):
                A=P(F)
                return P(A),center(m*A+P(G))/rho
            ds,dt=basis(-X,-Y);gs,gt=basis(-Y,rho2*X)
            tar1=center(S);tar2=center(u*H)/rho
            W=np.sqrt(speed/speed.mean(axis=1,keepdims=True))
            tar=np.concatenate((W*tar1/self.weights[2],W*tar2/self.weights[3]),axis=1)
            mat=np.stack([np.concatenate((W*ds/self.weights[2],W*dt/self.weights[3]),axis=1),
                          np.concatenate((W*gs/self.weights[2],W*gt/self.weights[3]),axis=1)],axis=-1)
            coef=np.linalg.pinv(mat,rcond=1e-12)@tar[:,:,None];d=coef[:,0];g=coef[:,1]
            r2=tar1-d*ds-g*gs;r3=tar2-d*dt-g*gt
            c=g*rho2/2;ff=np.zeros((len(v),1));a=ff
        W=np.sqrt(speed/speed.mean(axis=1,keepdims=True)/self.n)
        residual=np.concatenate((r0/self.weights[0],W*r1/self.weights[1],W*r2/self.weights[2],W*r3/self.weights[3]),axis=1)
        extra={}
        if self.identity_contrast is not None:
            # Spatial height by itself could be the inclination of a circle.
            spread=np.sqrt(mean(center(np.log(w))**2))
            yrms=np.sqrt(mean(y*y))
            residual=np.concatenate((residual,3*(spread-self.identity_contrast),3*np.maximum(0,.08-yrms)),axis=1)
            if diagnose:extra=dict(contrast=spread.item(),torsion_rms=yrms.item())
        if not diagnose:return residual
        if self.case=='A':
            force_error=max(abs(((Ds(Ds(S))-phi)*u)[0]))
            real_error=max(abs((Ds(Ds(B0))+Ds(B1)-center(F))[0]))
        else:
            A=Ds(S);T=u*H-m*A
            force_error=np.max(abs(Ds(A)+d*X+g*Y))
            real_error=np.max(abs(Ds(T)+d*Y-g*rho2*X))
        return dict(norm=np.linalg.norm(residual),raw=[abs(r0.item())]+[np.sqrt(mean(r*r)).item() for r in [r1,r2,r3]],
               mdrift=(2*np.pi*np.mean(speed*mprime)).item(),regularity=cross2.min(),wmin=w.min(),wmax=w.max(),
               Rmin=R.min(),Rmax=R.max(),Eosc=np.ptp(E),a=a.item(),d=d.item(),g=g.item(),c=c.item(),f=ff.item(),
               f_error=force_error,r_error=real_error,period=2*np.pi*np.mean(speed),
               eq1=np.max(abs(Ds(E)-w*a*m)),**extra)
    def solve(self,v0,freeze,maxeval):
        ids=np.delete(np.arange(len(v0)),freeze)
        def expand(v):
            Z=np.broadcast_to(v0,(*v.shape[:-1],len(v0))).copy();Z[...,ids]=v
            return Z
        def fun(v):return self.calc(expand(v))[0]
        def jac(v):
            eps=8e-7*np.maximum(.02,abs(v))
            vals=self.calc(expand(np.vstack([v,v[None,:]+np.diag(eps)])))
            return ((vals[1:]-vals[0])/eps[:,None]).T
        size=2*self.ncoef
        lo=np.full(len(v0),-.9);hi=-lo.copy()
        if self.case=='A':
            lo[size:]=[-60,-500];hi[size:]=[60,500]
        res=least_squares(fun,v0[ids],jac=jac,bounds=(lo[ids],hi[ids]),x_scale='jac',max_nfev=maxeval,
                          ftol=1e-10,xtol=1e-10,gtol=1e-10)
        return expand(res.x),res
def longer(v,old,new):
    n,m=old.N,new.N;groups=2 if old.case=='A' else 4
    vv=np.zeros(groups*m+(2 if old.case=='A' else 0))
    for j in range(groups):vv[j*m:j*m+n]=v[j*n:(j+1)*n]
    if old.case=='A':vv[-2:]=v[-2:]
    return vv
def one(case,i,fp):
    rng=np.random.default_rng((69400 if case=='A' else 71200)+i)
    num,den=[(1,2),(1,3),(1,4),(2,5),(2,7),(3,7),(3,8),(4,9)][i%8]
    C=num/den
    old=Closed(case,C,3)
    size=2*old.ncoef;v=np.zeros(size+2*(case=='A'))
    v[:size]=rng.normal(size=size)*C**2*.32/np.tile(np.arange(1,4)**2,size//3)
    v[0]=rng.uniform(.15,.93)*C**2
    v[old.ncoef]=rng.choice([-1,1])*rng.uniform(.38,1.35)*C**2
    if case=='B':v[old.N]=0.
    if case=='A':v[-2:]=rng.uniform(-.4,.4,2)
    for N in [3,6,10]:
        ins=Closed(case,C,N)
        if N!=old.N:v=longer(v,old,ins)
        if N==3:
            weights=np.clip(ins.calc(v,True)['raw'],[.25,.4,.4,.6],[5.,10.,20.,30.])
        ins.weights=weights
        # These harmonics maintain finite spatial modulation on every trial.
        fix=[ins.ncoef] if i%3 else [0,ins.ncoef]
        if case=='B':fix.append(N)
        v,r=ins.solve(v,fix,100)
        fine=Closed(case,C,N,384);fine.weights=weights
        fp.write(json.dumps(dict(case=case,i=i,N=N,n=num,den=den,v=v.tolist(),freeze=fix,weights=weights.tolist(),
                     cost=np.linalg.norm(r.fun),nfev=r.nfev,**fine.calc(v,True)))+'\n');fp.flush()
        old=ins
if __name__=='__main__':
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('case',choices=['A','B'])
    ap.add_argument('shard',type=int);ap.add_argument('shards',type=int);a=ap.parse_args()
    with open(f'runs/torus_{a.case}_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,32,a.shards):
            try:one(a.case,i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
