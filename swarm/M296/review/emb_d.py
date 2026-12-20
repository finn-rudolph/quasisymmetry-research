"""Referee cross-engine check of M296 section 4 (definite case): the lane found first-order periodic solutions of
X151's raw rows (speed.raw(4)); here the SAME numerical solutions are tested on X312's definite flat-metric rows
(metricd.Definite, saved by def_rows.py as strings in scratch/M296_review/drows.pkl), a different construction of the six
P4-P5 rows.  Own series code (mpmath, 50 digits).  Also: rank of the constant-state Jacobian of the metric rows in
the 16 profile constants other than c03, at the lane's base.
State: K=K0(1+eps kap), k=k0 sqrt(1+eps kap), x=eps chi, kap=B T+B/T, chi=i w c T - i w c/T, DT=i w T, w^2=N;
p=x+DK/(2K), Y=K(Dx-x^2-n^2(1-1/K^2))/(2n) (Riccati);  P_i=D^i p, T_i=D^i Y."""
import sys, os, time, pickle
import sympy as sp, mpmath as mp
from flint import fmpq_mpoly_ctx
mp.mp.dps=50
t0=time.time()
dr=pickle.load(open('scratch/M296_review/drows.pkl','rb'))
names=dr['names']; ctx=fmpq_mpoly_ctx.get(names)
from flint import fmpq_mpoly
rows={k:fmpq_mpoly(v,ctx) for k,v in dr['rows'].items()}
order=['Q2','C32','Q3','C42','C43','Q4']
print('metric definite rows:',{k:len(v) for k,v in rows.items()},'(%.0fs)'%(time.time()-t0),flush=True)
consts_all=['b20','b11','b02','c30','c21','c12','c03','e40','e31','e22','e13','e04','j2','I2','I4','pp','pp2']
def evaluate(sol,cvals=None,want_grad=False):
    k0=sp.Rational(sol['k0']); nu=sp.Rational(sol['nu']); N=sp.Float(sol['N'],45); w=sp.sqrt(N)
    K0=k0**2
    B=sp.Float(sol['B'],45); c=sp.Float(sol['c'],45)
    cst={k:sp.Float(v,45) for k,v in sol['consts'].items()}
    if cvals: cst.update(cvals)
    eps,T=sp.symbols('eps T')
    def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
    def tr1(f):
        f=sp.expand(f); return f.coeff(eps,0)+eps*f.coeff(eps,1)
    kap=B*T+B/T; chi=sp.I*w*c*T-sp.I*w*c/T
    Ks=K0*(1+eps*kap); ks=k0*(1+eps*kap/2); kis=tr1((1-eps*kap/2)/k0)
    xs=eps*chi
    ps=tr1(xs+Dl(Ks)/(2*K0)*(1-eps*kap))
    Ys=tr1(Ks*(Dl(xs)-xs**2-nu**2*(1-tr1((1-2*eps*kap)/K0**2)))/(2*nu))
    val={'k':ks,'ki':kis,'x':xs,'nu':nu,'ni':1/nu}
    f_,g_=ps,Ys
    for i in range(13):
        val[f'P{i}']=f_; val[f'T{i}']=g_; f_,g_=tr1(Dl(f_)),tr1(Dl(g_))
    for kname in consts_all: val[kname]=cst.get(kname,0)
    out={}
    for key in order:
        R=rows[key]; deg=R.degrees()
        used=[n for i,n in enumerate(names) if deg[i]>0]
        v0={}; v1={}
        for n in used:
            if n not in val: raise SystemExit(f'unset {n} in {key}')
            e_=sp.expand(sp.sympify(val[n]))
            a0=e_.coeff(eps,0); assert not sp.sympify(a0).has(T),(n,a0)
            v0[n]=mp.mpmathify(sp.N(a0,45)); v1[n]=mp.mpmathify(sp.N(sp.expand(e_.coeff(eps,1)).coeff(T,1),45))
        a0=mp.mpf(0); a1=mp.mpf(0)
        for mon,co in R.to_dict().items():
            cof=mp.mpf(int(co.p))/int(co.q)
            facs=[(names[i],int(e)) for i,e in enumerate(mon) if e]
            pw=[v0[n]**e for n,e in facs]
            pr=cof
            for x_ in pw: pr*=x_
            a0+=pr
            for i_,(n,e) in enumerate(facs):
                if v1[n]==0: continue
                t=cof*e*v0[n]**(e-1)*v1[n]
                for j_,x_ in enumerate(pw):
                    if j_!=i_: t*=x_
                a1+=t
        out[key]=(a0,a1)
    return out
for pk in ['scratch/M296_review/d_first.pkl','scratch/M296_review/d_first_s2.pkl']:
    if not os.path.exists(pk): print('missing',pk); continue
    for sol in pickle.load(open(pk,'rb')):
        t1=time.time()
        out=evaluate(sol)
        print(f"k0={sol['k0']} nu={sol['nu']} N={sp.N(sp.Float(sol['N'],40),12)}  B={sp.N(sp.Float(sol['B'],30),8)} c={sp.N(sp.Float(sol['c'],30),8)}")
        for k in order: print(f'   metric row {k}: base {mp.nstr(abs(out[k][0]),3)}  first harmonic {mp.nstr(abs(out[k][1]),3)}')
        bad=dict(sol); bad['c']=str(sp.Float(sol['c'],45)*sp.Rational(101,100))
        ob=evaluate(bad)
        print('   control (c scaled by 1.01): max first harmonic',mp.nstr(max(abs(ob[k][1]) for k in order),3),' (%.0fs)'%(time.time()-t1),flush=True)
    # constant-state Jacobian in the constants (numerical central differences, 50 digits) at the first base of the file
    sol=pickle.load(open(pk,'rb'))[0]
    cst={k:sp.Float(v,45) for k,v in sol['consts'].items()}
    free=[c_ for c_ in consts_all if c_!='c03']
    h=sp.Float('1e-20',45)
    J=[]
    zero_sol=dict(sol); zero_sol['B']='0'; zero_sol['c']='0'
    for c_ in free:
        up=dict(cst); dn=dict(cst); up[c_]=cst.get(c_,0)+h; dn[c_]=cst.get(c_,0)-h
        ou=evaluate(zero_sol,up); od=evaluate(zero_sol,dn)
        J.append([(ou[k][0]-od[k][0])/(2*h) for k in order])
    Jm=mp.matrix(J).T   # 6 x 16
    U,S,V=mp.svd_r(Jm)
    print('constant-state Jacobian of the METRIC rows in 16 constants (c03 excluded), singular values:',[mp.nstr(S[i],6) for i in range(6)],flush=True)
print('done (%.0fs)'%(time.time()-t0))
