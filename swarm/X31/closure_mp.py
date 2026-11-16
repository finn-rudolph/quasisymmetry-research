"""Independent high-precision Bishop closure. Run only via swarm/sw run X31.
Coordinates use t=nu*s; X=nu*x. No M23 computational imports.
"""
import json, sys, time
import mpmath as mp
from pathlib import Path
ROOT=Path('swarm/X31/runs')

def trig_coeff(w,t,N):
    c=[mp.cos(w*t)]; s=[mp.sin(w*t)]
    for n in range(N):
        c.append(-w*s[-1]/(n+1)); s.append(w*c[-2]/(n+1))
    return c,s

def integrate(a,b,rho,end,steps=10,order=70):
    y=[mp.mpf(z) for z in [0,0,0,0,0,1,1,0,0,0,1,0]]
    h=end/steps
    for step in range(steps):
        t=step*h
        cm,sm=trig_coeff(rho-1,t,order)
        cp,sp=trig_coeff(rho+1,t,order)
        k1=[((a+b)*cm[n]+(a-b)*cp[n])/2 for n in range(order)]
        k2=[((a+b)*sm[n]+(a-b)*sp[n])/2 for n in range(order)]
        coeff=[y]
        for n in range(order):
            nxt=[coeff[n][j+3]/(n+1) for j in range(3)]+[mp.mpf(0)]*9
            for j in range(3):
                nxt[j+3]=sum(k1[l]*coeff[n-l][j+6]+k2[l]*coeff[n-l][j+9] for l in range(n+1))/(n+1)
                nxt[j+6]=-sum(k1[l]*coeff[n-l][j+3] for l in range(n+1))/(n+1)
                nxt[j+9]=-sum(k2[l]*coeff[n-l][j+3] for l in range(n+1))/(n+1)
            coeff.append(nxt)
        y=[mp.polyval([c[j] for c in coeff[::-1]],h) for j in range(12)]
    return y

def closefun(a,b,rho,steps=10,order=70):
    y=integrate(a,b,rho,mp.pi/2,steps,order)
    c=rho*mp.pi/2
    d=[-mp.sin(c)*y[6+j]+mp.cos(c)*y[9+j] for j in range(3)]
    return -y[1]*d[2]+y[2]*d[1],d[0]-mp.mpf('0.5')

def main():
    mp.mp.dps=int(sys.argv[1]) if len(sys.argv)>1 else 60
    examples=json.load(open('swarm/M23/runs/closed_examples.json'))['examples']
    saved=[]; start=time.time()
    for rho0,ex in zip(['0','0.2','0.4'],examples):
        rho=mp.mpf(rho0); A=mp.mpf(str(ex['A'])); nu=mp.mpf(str(ex['nu']))
        alpha=mp.sqrt(A+mp.sqrt(A*A-1)); a0=alpha/nu; b0=1/alpha/nu
        raw=closefun(a0,b0,rho,6,45)
        # First solve to 25 digits cheaply, then refine at working precision.
        a,b=mp.findroot(lambda a,b:closefun(a,b,rho,6,45),(a0,b0),tol=mp.mpf('1e-27'),maxsteps=8)
        a,b=mp.findroot(lambda a,b:closefun(a,b,rho),(a,b),tol=mp.mpf('1e-55'),maxsteps=6)
        nu=1/mp.sqrt(a*b); A=(a/b+b/a)/2; I2=rho*nu
        f=closefun(a,b,rho,12,85)
        y=integrate(a,b,rho,3*mp.pi,60,85)
        yn=integrate(a,b,rho,3*mp.pi,75,95)
        tangent_error=mp.norm([y[j+3]-[0,0,1][j] for j in range(3)])
        # Frenet frame returns; Bishop normal frame may have holonomy.
        K=mp.e**(1j*rho*3*mp.pi)*(a*mp.cos(3*mp.pi)-1j*b*mp.sin(3*mp.pi))
        n=[(mp.re(K)*y[6+j]+mp.im(K)*y[9+j])/abs(K) for j in range(3)]
        normal_error=mp.norm([n[j]-[1,0,0][j] for j in range(3)])
        jac=mp.matrix([[mp.diff(lambda aa:closefun(aa,b,rho)[i],a),mp.diff(lambda bb:closefun(a,bb,rho)[i],b)] for i in range(2)])
        out=dict(rho=rho0,a=mp.nstr(a,60),b=mp.nstr(b,60),A=mp.nstr(A,60),nu=mp.nstr(nu,60),I2=mp.nstr(I2,60),length=mp.nstr(3*mp.pi/nu,60),raw_half_residual=[mp.nstr(z,8) for z in raw],half_residual=[mp.nstr(z,8) for z in f],closure_x=mp.nstr(mp.norm(y[:3])/nu,8),closure_t=mp.nstr(tangent_error,8),closure_n=mp.nstr(normal_error,8),integration_difference=mp.nstr(max(abs(x-z) for x,z in zip(y,yn)),8),jacobian=[[mp.nstr(jac[i,j],50) for j in range(2)] for i in range(2)],jacobian_det=mp.nstr(mp.det(jac),30))
        saved.append(out)
        (ROOT/'closure_mp.json').write_text(json.dumps(saved,indent=2)+'\n')
        print(json.dumps(out),flush=True); print('elapsed',time.time()-start,flush=True)
if __name__=='__main__':main()
