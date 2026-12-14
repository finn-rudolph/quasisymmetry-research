"""Explore forced radial trace zeros for power profile and step-like profiles."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit
from plateau import coeffs,plateau

def test(p,gam,sharp=2,bound=100,nzeros=3,prt=False):
    C=p*(p+2); A=C**2-p**2; B=C**2-4*p**2
    d=coeffs(p,0)
    dd=coeffs(p,1)-d
    root=2*p**2/(C+np.sqrt(C*C-p*p))
    def f(x,Y):
        ll=gam*expit(sharp*x)
        z,v,hh,ii,rr,wu=Y
        # t = sin(z) norm, W = cos(z) norm, at W=0 t=1 (up to sign)
        u, w = np.sin(z),np.cos(z)
        dt=-p*u -ll*w
        dW=(p-ll)*w+(C-p)*u
        rate=u*dt+w*dW
        dp=dt*w-u*dW
        dl=4*p**2-v*v-ll*(C+v)
        lm=C-2-B/(v+C)
        lw=-2*(lm+2)+ll
        # ii = I/(m norm^2), rr accumulates integral from x1, scaling m w norm^2 by wu
        a,b,c=d+dd*ll
        fv=a*u*u+b*u*w+c*w*w
        return dp,dl,rate,fv-(lm+2*rate)*ii,wu*ii,wu*(lm+lw+2*rate)
    # use terminal event to reset
    def event(x,Y):
        return np.cos(Y[0])
    event.terminal=True
    def event2(x,Y):return -np.cos(Y[0])
    event2.terminal=True
    event.direction=-1;event2.direction=-1
    # z negative; first crossing W positive to negative
    res=[]
    x=-min(400,35/sharp)
    iv=[0,2*p,0,0,0,0]
    for ind in range(nzeros):
        ans=solve_ivp(f,(x,bound),iv,events=(event if ind%2==0 else event2),method='DOP853',rtol=1e-11,atol=1e-13,max_step=min(0.15,3/sharp))
        if not ans.success:
            raise RuntimeError(ans.message)
        if ans.status!=1:
            if prt: print(f"no further crossing through {bound}")
            break
        iv=ans.y[:,-1].copy();x=ans.t[-1]
        res.append((x,iv[1],iv[3],iv[4],iv[5]))
        iv[5]=1.;iv[4]=0.
    return res
if __name__=='__main__':
    for p in (1,2,3):
      for lam in (.51,.56,.60,.61,.62,.625,.63,.64,.65,.66):
        C=p*(p+2)
        if C*lam-p*p-lam**2/4<=0:continue
        print('p',p,'lambda',lam,'inf',plateau(p,lam)[-1] if p>1 else '-')
        for sharp in (0.2,1,2,10,100):
            xx=test(p,lam,sharp,bound=160,prt=True)
            print(' k',sharp,*[' '.join('%0.7g'%a for a in [x,z,r]) for x,v,z,r,u in xx],flush=True)
