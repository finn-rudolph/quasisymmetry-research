"""Numerical audit of the nonlinear surface maps on an analytic comb meridian.

The surface calculation differentiates (closed.md 1,3,4) as arrays of two
tangent vectors, without using meridian shape-derivative or commutator formulas.
Test near D=D'=0. At such a state choose P' to impose D''=0, so nu'=0.
Compare ell_k(L_k G-G') with rates.md (9)-(11) at u=1 and nonconstant u.
"""
import sys
import numpy as np
from scipy.optimize import brentq

def dot(a, b):
    return np.sum(a*b, axis=-1)

def scale(a, b):
    return a[..., None]*b

def turn(y):
    return np.stack((-y[:,2], np.zeros(len(y)), y[:,0]), axis=-1)

def parametric(n, width, tip, outer=4.5):
    # Convolve the polygon in filling.md with a periodic Gaussian.
    x=np.array([[1,0],[outer,0],[outer,5],[1,5],
                [1,4],[tip,4],[tip,3],[1,3],
                [1,2],[tip,2],[tip,1],[1,1]],float)
    j=np.arange(12)
    omega=np.fft.fftfreq(n,1/n)
    jump=(np.roll(x,1,axis=0)+np.roll(x,-1,axis=0)-2*x)*12/(2*np.pi)
    coeff=np.exp(-2j*np.pi*(omega[:,None]%12)*j[None,:]/12)@jump/(2*np.pi)
    coeff[1:]/=-(omega[1:,None]**2)
    coeff[0]=x.mean(axis=0)
    coeff*=np.exp(-0.5*(width*2*np.pi/12*omega[:,None])**2)
    X, Xt, Xtt=[np.fft.ifft(n*coeff*(1j*omega[:,None])**k,axis=0).real
                for k in range(3)]
    speed=np.sqrt(dot(Xt,Xt))
    kappa=(Xt[:,0]*Xtt[:,1]-Xt[:,1]*Xtt[:,0])/speed**3
    return X, Xt, speed, kappa

def test(n, width, ks, nonuniform=False):
    theta=2*np.pi*np.arange(n)/n
    u=np.ones(n)
    if nonuniform:
        u+=0.01*np.sin(5*theta)+0.01*np.cos(2*theta)
    def moment(tip):
        X,_,speed,kap=parametric(n,width,tip)
        return np.mean(X[:,0]*kap*u**2*speed)
    tip=brentq(moment,3.35,4.3,xtol=1e-14)
    planar, Xtheta, speed, kap=parametric(n,width,tip)
    rho=planar[:,0]
    def integrate(z):
        return np.mean(z*speed,axis=0)
    H=integrate(rho*u)
    b=1/H
    weight=rho*u*speed/H
    omega=np.fft.fftfreq(n,1/n)
    omega[n//2]=0
    def avg(x):
        return np.mean(x*weight)
    def dl(x):
        return np.fft.ifft(1j*omega*np.fft.fft(x)).real/speed
    def prim(z):
        coef=np.fft.fft(weight*(z-avg(z)))
        coef[omega==0]=0
        coef[omega!=0]/=(1j*omega[omega!=0])
        y=np.fft.ifft(coef)
        return y-avg(y)
    F1,F3,F5=[integrate(kap*rho**l*u**(l+1)) for l in (1,3,5)]
    nr=Xtheta[:,1]/speed
    a=(rho*u)**2
    P=-integrate(rho*(u*dl(u)**2+kap**2*u**3)-kap*nr*u**3/3)/F3
    if nonuniform:
        C0=integrate(rho*u*(2*P*a**2*kap*u
                     +2*u*(dl(dl(u*a))+(2*kap**2+kap*nr/rho)*u*a)))
    else:
        C0=4*integrate(rho**3*kap**2)+2*P*F5
    xi=prim(-2*b*kap*u)
    C2=avg((xi-avg(xi/rho**2)/avg(1/rho**2))**2/rho**2)/b**5
    c0,c2=b*b*P*C0,b*b*P*C2
    D, Dprime, balance, _, _, waveform, pair = surface_jets(
        planar, Xtheta, speed, kap, u, P, 0.)
    predicted_waveform = -2*b*b*integrate(kap/(rho**3*u**2))
    print(f'n={n} nonuniform={nonuniform} width={width:.3f} tip={tip:.11g} b={b:.10g} P={P:.10g}')
    print(f'weighted F1={F1:+.4g} F3={F3:+.8g} F5={F5:+.8g} C0={C0:.9g} C2={C2.real:.9g}')
    print(f'abs D={abs(D):.2e} abs E-HD={abs(balance):.2e} abs Dprime={abs(Dprime):.2e}')
    print(f'waveform derivative={waveform.real:+.9g} abs error={abs(waveform-predicted_waveform):.2e}')
    ok=F3<0<F5 and P>0 and c0>0 and c2.real>0 and abs(D)<1e-10 and abs(balance)<1e-10
    ok=ok and waveform.real < 0 and abs(waveform-predicted_waveform)<1e-9
    for k in ks:
        nu,omega_calc=pair(k)
        target=-c0-c2*k*k
        rel=abs(omega_calc-target)/abs(target)
        print(f'  k={k} |nu|={abs(nu):.2e} surface={omega_calc.real:+.10g} prediction={target.real:+.10g} rel.err={rel:.2g}')
        ok=ok and rel<1e-8 and abs(nu)<1e-8 and abs(Dprime)<1e-8
    return ok


def surface_jets(planar, Xtheta, speed, kap, u, P, advance):
    """Differentiate the surface maps, also for nonzero azimuthal advance."""
    n=len(planar)
    rho=planar[:,0]
    H=np.mean(rho*u*speed)
    b=1/H
    weight=rho*u*speed/H
    M=np.mean(u*speed/rho)
    N=np.mean(u**3*speed/rho)
    I=advance/M
    phase_t=I*H/rho**2
    nr=Xtheta[:,1]/speed
    Ms=np.mean(u*speed/rho*(2*u*(kap-nr/rho)+P*(rho*u)**2))/(1+I**2*N/M)
    Is=-I*Ms/M
    db_over_b=-np.mean(weight*(2*kap*u+(P*rho**2+I*Is)*u**2))
    omega=np.fft.fftfreq(n,1/n)
    omega[n//2]=0
    def avg(x):
        return np.mean(x*weight)
    def dt(z):
        # Physical orthonormal frame rotates by the reference azimuth.
        dy=np.fft.ifft(1j*omega[:,None]*np.fft.fft(z,axis=0),axis=0)
        return dy/weight[:,None]+scale(phase_t,turn(z))
    def prim(z):
        coef=np.fft.fft(weight*(z-avg(z)))
        coef[omega==0]=0
        coef[omega!=0]/=(1j*omega[omega!=0])
        y=np.fft.ifft(coef)
        return y-avg(y)
    # Independent construction of evolution maps by surface tensor calculus.
    X=np.column_stack((planar,np.zeros(n)))
    p=np.column_stack((Xtheta,np.zeros(n)))/weight[:,None]
    q=turn(X)
    p+=scale(phase_t,q)
    J=np.cross(p,q)
    area=np.sqrt(dot(J,J))
    normal=J/area[:,None]
    nt=dt(normal)
    gram=np.stack((np.stack((dot(p,p),dot(p,q))),
                   np.stack((dot(q,p),dot(q,q))))).transpose((2,0,1))
    inv=np.linalg.inv(gram)
    II=np.column_stack((dot(nt,p),dot(nt,q)))
    def multiply(m,v):
        return np.einsum('ijk,ik->ij',m,v)
    K=2*multiply(inv,II)/area[:,None]
    F=-P/b**2*inv[:,:,0]
    F[:,0]-=db_over_b
    L=inv[:,:,1]
    D=avg(K[:,0])-avg(L[:,0])*avg(K[:,1])/avg(L[:,1])
    E=avg(F[:,0])-avg(L[:,0])*avg(F[:,1])/avg(L[:,1])
    current=(avg(F[:,1])-H*avg(K[:,1]))/avg(L[:,1])
    Q=avg(inv[:,0,0])-avg(L[:,0])**2/avg(L[:,1])
    def lift(R):
        return scale(prim(R[:,0]),p)+scale(prim(R[:,1]),q)
    A=lift(F-avg(F[:,1])/avg(L[:,1])*L)
    G=normal/area[:,None]-lift(K-avg(K[:,1])/avg(L[:,1])*L)
    Xs=A+H*G
    def tangent(y, k):
        dp=dt(y)
        dq=turn(y)+1j*k*y
        dJ=np.cross(dp,q)+np.cross(p,dq)
        dar=dot(normal,dJ)
        dn=(dJ-scale(dar,normal))/area[:,None]
        dnt=dt(dn)
        dg=np.empty((n,2,2),complex)
        dg[:,0,0]=2*dot(p,dp)
        dg[:,0,1]=dot(p,dq)+dot(q,dp)
        dg[:,1,0]=dg[:,0,1]
        dg[:,1,1]=2*dot(q,dq)
        di=-inv@dg@inv
        dII=np.column_stack((dot(dnt,p)+dot(nt,dp),dot(dnt,q)+dot(nt,dq)))
        dK=(2*(multiply(di,II)+multiply(inv,dII))-scale(dar,K))/area[:,None]
        dF=-P/b**2*di[:,:,0]
        dL=di[:,:,1]
        def delta_scalar(base,dv):
            dbot=avg(dL[:,1])
            dalpha=(avg(dv[:,1])-avg(base[:,1])*dbot/avg(L[:,1]))/avg(L[:,1])
            return avg(dv[:,0])-avg(dL[:,0])*avg(base[:,1])/avg(L[:,1])-avg(L[:,0])*dalpha
        dd=delta_scalar(K,dK)
        de=delta_scalar(F,dF)
        def change_of_shift(vec,dvec):
            C=avg(vec[:,1])/avg(L[:,1])
            dC=(avg(dvec[:,1])-C*avg(dL[:,1]))/avg(L[:,1])
            gam=vec-C*L
            change=lift(dvec-C*dL-dC*L)
            change+=scale(prim(gam[:,0]),dp)+scale(prim(gam[:,1]),dq)
            return change
        dA=change_of_shift(F,dF)
        dG=(dn-scale(dar/area,normal))/area[:,None]-change_of_shift(K,dK)
        return dd,de-H*dd,dA+H*dG,dG
    Dprime,_,_,Gprime=tangent(Xs,0)
    waveform=4*b**4*avg(dot(p,p)*dot(p,dt(G)))
    def pair(k):
        _,nu,LG,_=tangent(G,k)
        return nu,tangent(LG-Gprime,k)[1]
    return D,Dprime,E-H*D,-Dprime+P*Q*D/b**2,current+Is/b,waveform,pair

if __name__=='__main__':
    ok=True
    for varying in (False, True):
        for n in (2048,4096,8192):
            ok=test(n,0.036,[0,1,3,12],varying) and ok
    if not ok:
        print('outside comparison tolerance')
        sys.exit(3)
    print('all comparisons passed')
