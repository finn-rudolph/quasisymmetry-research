"""M296: a periodic control for the two rows R20, R32 (gauge V, even constants).

Rows from X312's flat-metric recurrence.  State (K,X,p,Y,p',Y',p'',Y''), with
K'=2K(p-X), X'=X^2+2Y/K-1/K^2 (tilt), and (p''',Y''') solved from D R20 = 0, R32 = 0.
R20 is a first integral of this flow.  The flow is reversible under l->-l, (X,p,Y',p'')->-(X,p,Y',p'').
Shooting from Fix to Fix over half a period; unknowns Y(0),p'(0),Y''(0),T/2 and the constant P (so that R20=0);
the amplitude K(0) is prescribed.  Afterwards: closure over the full period, residuals of R20,R32 along the orbit,
ranges of F,G, and the variation of (R30 - 12 K H40)/K (R30 = 0 for some H40 iff that is constant).
Numerical (float64, DOP853 rtol=atol=1e-13).  Usage: tworow.py [e] [N] [amp]"""
import sys, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
from swarm.X312.metric import rankone

e_val=sp.Rational(sys.argv[1]) if len(sys.argv)>1 else sp.Rational(-3)
N_val=sp.Rational(sys.argv[2]) if len(sys.argv)>2 else sp.Rational(4)
amps=[float(a) for a in sys.argv[3:]] or [0.01,0.03,0.06,0.1]

r,m=rankone("V")
rows=m.run()
names=r.names
loc={n:sp.Symbol(n) for n in names}
def tosym(f):
    return sp.sympify(str(f).replace('^','**'),locals=loc)
Qf,Cf,R30f=rows[2,0],rows[3,2],rows[3,0]
DQf=r.D(Qf); D2Qf=r.D(DQf); DCf=r.D(Cf)
S=loc
K,X=S['K'],S['X']
zero={S[n]:0 for n in ('d','H31','j','H13','a','x','z','s','h','P2','A2','f2','f3','f4')}
def prep(f):
    return tosym(f).subs(zero).subs(S['r'],1/K).subs(S['b'],1).subs(S['ib'],1)
Q,DQ,D2Q,C,DC,R30=map(prep,(Qf,DQf,D2Qf,Cf,DCf,R30f))
I,P,P1,A1,e,H22,H04,H40=[S[n] for n in ('I','P','P1','A1','e','H22','H04','H40')]
print('free symbols R20:',sorted(map(str,Q.free_symbols-{K,X})))
print('constants R32:',sorted(str(s) for s in C.free_symbols if not str(s)[0] in 'pt' and s not in (K,X)))

# base circle K0=2, X0=0, I=1/4: p=0, Y=1/4
K0=sp.Integer(2); I0=sp.Rational(1,4)
jets={S[f'{a}{i}']:0 for a in 'pt' for i in range(10)}
basept=dict(jets); basept.update({K:K0,X:0,S['t0']:sp.Rational(1,4)})
cons={I:I0,e:e_val,H04:sp.Integer(0),P1:sp.Integer(0)}     # even choices; H22 is fixed below by the frequency
Pb=sp.solve(Q.subs(basept).subs(cons),P)[0]
cons[P]=Pb
A1b=sp.solve(C.subs(basept).subs(cons),A1)[0]
cons[A1]=A1b
print('base: P =',Pb,' A1 =',A1b,'(H22 still free)')

# first harmonic at frequency w, w^2=2N: K=K0(1+eps(B T+cc)), X=eps(Cx T+cc), DT=i w T
w=sp.sqrt(2*N_val)
eps,T,B,Cx=sp.symbols('eps T B Cx')
def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
Ks=K0*(1+eps*B*T); Xs=eps*Cx*T              # positive-frequency part suffices at first order
rs=(1-eps*B*T)/K0
ps=sp.expand(Xs+Dl(Ks)*rs/2); ps=ps.coeff(eps,0)+eps*ps.coeff(eps,1)
Ys=sp.expand((Ks*(Dl(Xs)-Xs**2)+rs)/2); Ys=Ys.coeff(eps,0)+eps*Ys.coeff(eps,1)
ser={K:Ks,X:Xs}; f,g=ps,Ys
for i in range(5):
    ser[S[f'p{i}']]=f; ser[S[f't{i}']]=g; f,g=Dl(f),Dl(g)
def first(F):
    tot=0
    for v,sv in ser.items():
        tot+=sp.diff(F,v).subs(basept)*sv.coeff(eps,1)
    return sp.expand(tot.subs(cons)).coeff(T,1)
q1=first(Q)
Bv=sp.Integer(1); Cv=sp.solve(q1.subs(B,1),Cx)[0]
print('R20 kernel: B=1, Cx =',sp.nsimplify(Cv))
c1=sp.expand(first(C).subs({B:Bv,Cx:Cv}))
print('R32 first harmonic on the kernel:',c1)
H22b=sp.solve(c1,H22)[0]
print('H22 =',H22b,' (imag part',sp.im(H22b),')')
assert sp.im(H22b)==0
cons={k:(v.subs(H22,H22b) if hasattr(v,'subs') else v) for k,v in cons.items()}
cons[H22]=H22b
print('constants used:',{str(k):str(v) for k,v in cons.items()})

# numerics
jv=[S[f'p{i}'] for i in range(5)]+[S[f't{i}'] for i in range(5)]
allv=[K,X]+jv+[P,H40]
cn={k:v for k,v in cons.items() if k!=P}
def lam(F): return sp.lambdify(allv,F.subs(cn),'numpy')
p3,t3,p4,t4=S['p3'],S['t3'],S['p4'],S['t4']
def lin2(F1,F2,a,b):
    return [lam(sp.diff(F1,a)),lam(sp.diff(F1,b)),lam(F1.subs({a:0,b:0})),
            lam(sp.diff(F2,a)),lam(sp.diff(F2,b)),lam(F2.subs({a:0,b:0}))]
L3=lin2(DQ,C,p3,t3); L4=lin2(D2Q,DC,p4,t4)
Qn,Cn,R30n=lam(Q),lam(C),lam(R30)
def top(L,args):
    a11,a12,g1,a21,a22,g2=[f(*args) for f in L]
    det=a11*a22-a12*a21
    return (-g1*a22+a12*g2)/det,(-a11*g2+a21*g1)/det
def jets3(y,Pv):
    Kv,Xv,p0,t0,p1,t1,p2,t2=y
    args=[Kv,Xv,p0,p1,p2,0.,0.,t0,t1,t2,0.,0.,Pv,0.]
    a,b=top(L3,args)
    return a,b
def rhs(l,y,Pv):
    Kv,Xv,p0,t0,p1,t1,p2,t2=y
    a,b=jets3(y,Pv)
    return [2*Kv*(p0-Xv),Xv*Xv+2*t0/Kv-1/Kv**2,p1,t1,p2,t2,a,b]
def flow(y0,Pv,Tend,dense=False):
    return solve_ivp(rhs,(0,Tend),y0,args=(Pv,),method='DOP853',rtol=1e-13,atol=1e-13,dense_output=dense)
def y0of(u,Kin):
    Y0,p1_0,t2_0=u[:3]
    return [Kin,0.,0.,Y0,p1_0,0.,0.,t2_0]
def resid(u,Kin):
    Th,Pv=u[3],u[4]
    y0=y0of(u,Kin)
    sol=flow(y0,Pv,Th)
    yT=sol.y[:,-1]
    q0=Qn(y0[0],y0[1],y0[2],y0[4],y0[6],0.,0.,y0[3],y0[5],y0[7],0.,0.,Pv,0.)
    return [yT[1],yT[2],yT[5],yT[6],q0]
wn=float(w)
lin=lambda v: complex(sp.N(ser[v].coeff(eps,1).coeff(T,1).subs({B:Bv,Cx:Cv})))
guess=None; hist=[]
for amp in amps:
    Kin=2*(1+2*amp)
    if guess is None:
        guess=[0.25+2*amp*lin(S['t0']).real,2*amp*lin(S['p1']).real,2*amp*lin(S['t2']).real,np.pi/wn,float(Pb)]
    t0=time.time()
    u,info,ier,msg=fsolve(resid,guess,args=(Kin,),xtol=1e-13,full_output=True)
    res=np.max(np.abs(resid(u,Kin)))
    Th,Pv=u[3],u[4]
    y0=y0of(u,Kin)
    sol=flow(y0,Pv,2*Th,dense=True)
    close=np.max(np.abs(sol.y[:,-1]-np.array(y0)))
    ls=np.linspace(0,2*Th,801)
    Yt=sol.sol(ls)
    Kv,Xv,p0,t0_,p1,t1,p2,t2=Yt
    a3=np.empty_like(ls); b3=np.empty_like(ls); a4=np.empty_like(ls); b4=np.empty_like(ls)
    for i in range(len(ls)):
        a3[i],b3[i]=jets3(Yt[:,i],Pv)
        args=[Kv[i],Xv[i],p0[i],p1[i],p2[i],a3[i],0.,t0_[i],t1[i],t2[i],b3[i],0.,Pv,0.]
        a4[i],b4[i]=top(L4,args)
    args=[Kv,Xv,p0,p1,p2,a3,a4,t0_,t1,t2,b3,b4,Pv,0.]
    q=Qn(*args); c=Cn(*args); s30=R30n(*args)/Kv
    F=1/Kv+Kv*Xv**2; G=p0**2+t0_**2
    # independent check from K(l), X(l) alone: spectral derivatives on a uniform grid
    M=128; lu=np.arange(M)*(2*Th/M); Yu=sol.sol(lu); Ku,Xu=Yu[0],Yu[1]
    kk=2j*np.pi*np.fft.fftfreq(M,d=2*Th/M)
    dd=lambda f,n=1: np.real(np.fft.ifft(kk**n*np.fft.fft(f)))
    pu=Xu+dd(Ku)/(2*Ku); Tu=(Ku*(dd(Xu)-Xu**2)+1/Ku)/2
    ja=[Ku,Xu]+[pu if i==0 else dd(pu,i) for i in range(5)]+[Tu if i==0 else dd(Tu,i) for i in range(5)]+[Pv,0.]
    spec20=np.max(np.abs(Qn(*ja))); spec32=np.max(np.abs(Cn(*ja)))
    print(f'amp {amp}: fsolve ier={ier} max shooting residual {res:.2e}; period {2*Th:.12f} (linear {2*np.pi/wn:.12f}); P={Pv:.12f}')
    print(f'   closure after a full period {close:.2e}; max|R20| {np.max(np.abs(q)):.2e}; max|R32| {np.max(np.abs(c)):.2e}')
    print(f'   spectral check from K,X only (128 points): max|R20| {spec20:.2e}  max|R32| {spec32:.2e}')
    print(f'   K in [{Kv.min():.6f},{Kv.max():.6f}]  F in [{F.min():.6f},{F.max():.6f}]  G in [{G.min():.6f},{G.max():.6f}]  max|X| {np.abs(Xv).max():.6f}')
    print(f'   (R30-12 K H40)/K: min {s30.min():.6e} max {s30.max():.6e} spread {s30.max()-s30.min():.3e}  [R30=0 for some H40 iff spread=0]  ({time.time()-t0:.0f}s)',flush=True)
    if ier!=1 or res>1e-9:
        print('   continuation stopped: shooting did not converge at this amplitude'); break
    prev,guess=(guess if amp!=amps[0] else None),list(u)
    hist.append((amp,np.array(u)))
    if len(hist)>=2:
        i=amps.index(amp)
        if i+1<len(amps):
            (a0,u0),(a1,u1)=hist[-2],hist[-1]
            guess=list(u1+(u1-u0)*(amps[i+1]-a1)/(a1-a0))
print('done')
