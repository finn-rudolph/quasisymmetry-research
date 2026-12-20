"""M296: periodic control for the two rows R20, R32 (gauge V, even constants) by harmonic balance.

Unknowns: K = sum_{k<=M} a_k cos(k th), X = sum_{1<=k<=M} b_k sin(k th), th = 2 pi l/T, the period T and the
constant P.  M = 16 by default, HB_M in the environment overrides it (NG = 8M).  p = X + K'/(2K), Y = (K(X'-X^2)+1/K)/2 (tilt).  Equations: the cosine coefficients 0..M of the raw rows
R20 and R32 (X312 flat-metric recurrence, gauge V, d3=H31=j=H13=0).  a_1 is prescribed (amplitude).
Derivatives are spectral on a grid of NG points, modes |k|<=KCUT.  After Newton: residuals on a grid twice as fine, ranges of K,F,G,
and the spread of (R30-12 K H40)/K  (R30 can vanish for some H40 iff that spread is 0).
Numerical (float64).  Usage: tworow_hb.py e N H04 P1 amp1 amp2 ..."""
import os, sys, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, sympy as sp
from scipy.optimize import fsolve
from swarm.X312.metric import rankone

e_val=sp.Rational(sys.argv[1]); N_val=sp.Rational(sys.argv[2])
H04_val=sp.Rational(sys.argv[3]); P1_val=sp.Rational(sys.argv[4])
amps=[float(a) for a in sys.argv[5:]]
M=int(os.environ.get('HB_M','16')); NG=8*M; KCUT=2*M   # HB_M=24 is the truncation check
print(f'truncation M={M}, grid NG={NG}, derivative cutoff {KCUT}')

from swarm.X157.disk import Disk
r=Disk("V",4,bc=1)
rows=r.run()   # referee: EMBEDDED-disk rows (X157 immersion recurrence) instead of the flat metric
loc={n:sp.Symbol(n) for n in r.names}
S=loc; K,X=S['K'],S['X']
zero={S[n]:0 for n in ('d','H31','j','H13','a','x','z','s','h','P2','A2','f2','f3','f4')}
def prep(f):
    return sp.sympify(str(f).replace('^','**'),locals=loc).subs(zero).subs(S['r'],1/K).subs(S['b'],1).subs(S['ib'],1)
Q,C,R30=map(prep,(rows[2,0],rows[3,2],rows[3,0]))
I,P,P1,A1,e,H22,H04,H40=[S[n] for n in ('I','P','P1','A1','e','H22','H04','H40')]
K0=sp.Integer(2); I0=sp.Rational(1,4)
jets={S[f'{a}{i}']:0 for a in 'pt' for i in range(10)}
basept=dict(jets); basept.update({K:K0,X:0,S['t0']:sp.Rational(1,4)})
cons={I:I0,e:e_val,H04:H04_val,P1:P1_val}
Pb=sp.solve(Q.subs(basept).subs(cons),P)[0]; cons[P]=Pb
A1b=sp.solve(C.subs(basept).subs(cons),A1)[0]; cons[A1]=A1b
w=sp.sqrt(2*N_val)
eps,T,B,Cx=sp.symbols('eps T B Cx')
def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
Ks=K0*(1+eps*B*T); Xs=eps*Cx*T; rs=(1-eps*B*T)/K0
lin1=lambda f:(lambda g: g.coeff(eps,0)+eps*g.coeff(eps,1))(sp.expand(f))
ps=lin1(Xs+Dl(Ks)*rs/2); Ys=lin1((Ks*(Dl(Xs)-Xs**2)+rs)/2)
ser={K:Ks,X:Xs}; f,g=ps,Ys
for i in range(5):
    ser[S[f'p{i}']]=f; ser[S[f't{i}']]=g; f,g=Dl(f),Dl(g)
def first(F):
    return sp.expand(sum(sp.diff(F,v).subs(basept)*sv.coeff(eps,1) for v,sv in ser.items()).subs(cons)).coeff(T,1)
Cv=sp.solve(first(Q).subs(B,1),Cx)[0]
c1=sp.expand(first(C).subs({B:1,Cx:Cv}))
H22b=sp.solve(c1,H22)[0]
assert sp.im(H22b)==0
cons={k:(v.subs(H22,H22b) if hasattr(v,'subs') else v) for k,v in cons.items()}; cons[H22]=H22b
print('frequency^2 = 2N, N =',N_val,'; R20 kernel B=1, Cx =',Cv,'; R32 condition',c1,'= 0')
print('constants:',{str(k):str(v) for k,v in cons.items()},' (P is re-solved with the orbit)')

jv=[S[f'p{i}'] for i in range(5)]+[S[f't{i}'] for i in range(5)]
allv=[K,X]+jv+[P,H40]
cn={k:v for k,v in cons.items() if k!=P}
Qn,Cn,R30n=[sp.lambdify(allv,F.subs(cn),'numpy') for F in (Q,C,R30)]

def fields(u,ng):
    a=u[:M+1]; b=u[M+1:2*M+1]; Tp=u[2*M+1]; Pv=u[2*M+2]
    th=2*np.pi*np.arange(ng)/ng
    ks=np.arange(M+1)
    Kg=np.cos(np.outer(th,ks))@a
    Xg=np.sin(np.outer(th,ks[1:]))@b
    fr=np.fft.fftfreq(ng,d=1.0/ng)
    kk=1j*np.where(np.abs(fr)<=KCUT,fr,0.0)*(2*np.pi/Tp)   # derivatives of the modes |k|<=KCUT only (round-off control)
    dd=lambda f,n=1: np.real(np.fft.ifft(kk**n*np.fft.fft(f)))
    pg=Xg+dd(Kg)/(2*Kg); Tg=(Kg*(dd(Xg)-Xg**2)+1/Kg)/2
    ja=[Kg,Xg]+[pg if i==0 else dd(pg,i) for i in range(5)]+[Tg if i==0 else dd(Tg,i) for i in range(5)]+[Pv,0.]
    return th,ja
def resid(v,amp):
    u=np.concatenate([v[:1],[amp],v[1:]])
    th,ja=fields(u,NG)
    q=Qn(*ja)*np.ones(NG); c=Cn(*ja)*np.ones(NG)
    cq=np.real(np.fft.rfft(q))[:M+1]/NG; cc=np.real(np.fft.rfft(c))[:M+1]/NG
    return np.concatenate([cq,cc])
def newton(v,amp,iters=40):
    # Newton with a central-difference Jacobian (step 1e-6) and step halving; stops at the round-off floor
    v=np.array(v,float); f=resid(v,amp); nf=np.max(np.abs(f))
    for it in range(iters):
        n=len(v); J=np.empty((len(f),n)); h=1e-6
        for i in range(n):
            d=np.zeros(n); d[i]=h
            J[:,i]=(resid(v+d,amp)-resid(v-d,amp))/(2*h)
        dv=np.linalg.lstsq(J,-f,rcond=None)[0]
        t=1.0
        while t>1e-4:
            f2=resid(v+t*dv,amp); n2=np.max(np.abs(f2))
            if np.isfinite(n2) and n2<nf: break
            t/=2
        else:
            return v,it
        v=v+t*dv; f=f2
        if n2>0.5*nf and nf<1e-9:
            nf=n2; return v,it
        nf=n2
    return v,iters
Cim=complex(sp.N(Cv)).imag
hist=[]; guess=None
for amp in amps:
    if guess is None:
        u0=np.zeros(2*M+3); u0[0]=2.0; u0[1]=amp; u0[M+1]=-(amp/2)*Cim; u0[2*M+1]=2*np.pi/float(w); u0[2*M+2]=float(Pb)
        guess=np.concatenate([u0[:1],u0[2:]])
    t0=time.time()
    v,ier=newton(guess,amp)
    u=np.concatenate([v[:1],[amp],v[1:]])
    res=np.max(np.abs(resid(v,amp)))
    th,ja=fields(u,2*NG)
    Kg,Xg,p0,t0_=ja[0],ja[1],ja[2],ja[7]
    q=Qn(*ja); c=Cn(*ja); s30=R30n(*ja)/Kg
    F=1/Kg+Kg*Xg**2; G=p0**2+t0_**2
    print(f'a1={amp}: Newton iterations {ier}; max Galerkin residual {res:.2e}; on the fine grid max|R20| {np.max(np.abs(q)):.2e} max|R32| {np.max(np.abs(c)):.2e}')
    print(f'   period {u[2*M+1]:.12f} (linear {2*np.pi/float(w):.12f})  P {u[2*M+2]:.12f}  tail |a_M| {abs(u[M]):.1e} |b_M| {abs(u[2*M]):.1e}')
    print(f'   K in [{Kg.min():.6f},{Kg.max():.6f}]  max|X| {np.abs(Xg).max():.6f}  F in [{F.min():.6f},{F.max():.6f}]  G in [{G.min():.6f},{G.max():.6f}]')
    print(f'   (R30-12 K H40)/K: min {s30.min():.6f} max {s30.max():.6f} spread {s30.max()-s30.min():.3e}   ({time.time()-t0:.0f}s)',flush=True)
    xi=Kg*Xg/F; eta=1/F; fr2=np.fft.fftfreq(2*NG,d=1.0/(2*NG)); k2=1j*np.where(np.abs(fr2)<=KCUT,fr2,0.0)*(2*np.pi/u[2*M+1])
    d2=lambda f: np.real(np.fft.ifft(k2*np.fft.fft(f)))
    print(f'   scalar test: mean(4G/F^2)-1 = {np.mean(4*G/F**2)-1:.6e}   mean((D xi)^2+(D eta)^2) = {np.mean(d2(xi)**2+d2(eta)**2):.6e}   max|4G/F^2-(1+D xi)^2-(D eta)^2| = {np.max(np.abs(4*G/F**2-(1+d2(xi))**2-d2(eta)**2)):.1e}',flush=True)
    if res>1e-9:
        print('   stopped: no convergence at this amplitude'); break
    hist.append((amp,v)); guess=v
    i=amps.index(amp)
    if i+1<len(amps):
        circ=np.zeros_like(v); circ[0]=2.0; circ[2*M]=2*np.pi/float(w); circ[2*M+1]=float(Pb)
        rr=amps[i+1]/amp
        dev=v-circ
        sc=np.full_like(v,rr*rr)                 # even-order quantities (mean, period, P, even harmonics)
        for k in range(2,M+1):
            sc[k-1]=rr**k                        # a_k, k>=2 sits at index k-1
        for k in range(1,M+1):
            sc[M+k-1]=rr**k                      # b_k sits at index M+k-1
        guess=circ+dev*sc
print('done')
