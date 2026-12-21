"""Explore the D=0 locus and the next derivative on isodynamic rotational joins."""
import numpy as np
from scipy.optimize import brentq
N=2048
th=np.arange(N)*2*np.pi/N
c=np.cos(th)
s=np.sin(th)
def solve(e,k=1,b=0,m=3,pr=False,a=None):
    R=1+e*c
    dR=-e*s
    ddR=-e*c
    dz=k*e*(c+b*m*np.cos(m*th))
    ddz=k*e*(-s-b*m*m*np.sin(m*th))
    dl=np.hypot(dR,dz)
    n=dz/dl
    T=dR/dl
    K=(dR*ddz-dz*ddR)/dl**3
    L=n/R
    def avg(f): return np.mean(f*dl)
    def D(a):
        return 2*avg((K+L*a/(R**2-a))/R)
    if a is None:
        a=brentq(D,0,(1-e)**2-1.e-10,xtol=1.e-15)
    h=R**2-a
    w=h**(-.5)
    C=avg((K-L)*w**2/R)
    E=avg(n*w**4)
    V=avg(R*w**3)
    J=-2*a*C/V
    q=np.sqrt(a)*avg(w/R)
    A=2*avg(w/R*(2*K**2+(-1+5*a/h)*K*L-4*a*L*L/h + R**2*T*T/h**2))
    B=2*J*(C+3*E)
    gd=A+B
    if pr:
        print("e=%g k=%g b=%g a=%.10g q=%.8g D=%.3g GD=%10.4g local %.5g mean %.5g"%(e,k,b,a,q,D(a),gd,A,B))
    return q,gd,a
def derivatives(e,k,a):
    # Complex step, varying action integrals before imposing isodynamic data.
    def diff(f):
        K=np.fft.fftfreq(len(f),1/len(f))
        return np.fft.ifft(1j*K*np.fft.fft(f)).real
    def ds(f):
        return diff(f.real)+1j*diff(f.imag)
    def action(r,z,u,a):
        x,y=ds(r),ds(z)
        dl=np.sqrt(x*x+y*y)
        curvature=(x*ds(y)-y*ds(x))/dl**3
        tor=y/(dl*r)
        def A(f):
            return np.mean(f*dl)
        j=-2*a*A((curvature-tor)*u**2/r)/A(u*(1+a*u**2)/r)
        first=2*A(curvature*r*u**2)+j*A(r*u**3)
        return first, np.array((y*u/dl,-x*u/dl,(curvature-tor)*u**2+j*u**3)),2*j
    start=np.array((1+e*c,k*e*s,1/np.sqrt((1+e*c)**2-a)))
    first,vel,ap=action(*start,a)
    h=1e-14j
    second,_,_=action(*(start+h*vel),a+h*ap)
    return first.real,second.imag/h.imag

if __name__=="__main__":
    from scipy.optimize import root
    def fun(z):
        e,k=z
        q,gd,a=solve(e,k)
        return [q-1,gd/20]
    res=root(fun,[.783,4.27],tol=1e-12)
    print("q=1 root",repr(res.x),res.fun,flush=True)
    if np.max(np.abs(res.fun))>1.e-10:
        print("Root not resolved, unfinished.")
        raise SystemExit(3)
    for e,k in [(.5,1.3),(.89,1),(.95,1),(.78,4.25),(.79,4.25),tuple(res.x)]:
        q,gd,a=solve(e,k,pr=True)
        first,second=derivatives(e,k,a)
        print("    direct T', T''",first,second, "difference",second-gd,flush=True)
        if abs(second-gd)>1e-7*max(1,abs(gd)) or abs(first)>1e-8:
            print("Derivative disagreement, unfinished.")
            raise SystemExit(3)
    print("PASS action derivatives and numerical root")

