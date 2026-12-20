"""Referee cross-engine check of M296 sections 1.1 and 1.3 (V), with the EMBEDDED-disk rows of X157
(Disk('V',4,bc=1).run(): immersion recurrence), not X312's flat-metric recurrence that M296 used.

(1) constant states p=X0, Y=(1/K0-K0 X0^2)/2, all higher jets 0; Jacobian of the six embedded rows in
    (P,A1,H40,H23,H32,H50); rank / determinant (symbolic in K0,X0 and all other constants).
(2) at the lane's n=2,3 (and 4,5,6 if pickles present) constants: base values and first-harmonic coefficients of the six
    embedded rows on K=2(1+eps(B T+cc)), X=eps(i w c T+cc), w^2=2N, by exact jets through a nilpotent eps
    (own code: substitution of truncated series, not gradients).  40 digits.
(3) first-order variations of F, G, D^2(KX) on these solutions."""
import sys, time, pickle, os, itertools
import sympy as sp
import mpmath as mp
from flint import fmpq_mpoly_ctx, fmpq
from swarm.X157.disk import Disk
mp.mp.dps=50
t0=time.time()
d=Disk('V',4,bc=1)
rows=d.run()
names=d.names; idx={n:i for i,n in enumerate(names)}
print('embedded rows:',{k:len(v) for k,v in rows.items()},'(%.1fs)'%(time.time()-t0),flush=True)
order=[(2,0),(3,2),(3,0),(4,3),(4,2),(4,0)]
for k in order:
    dg=rows[k].degrees()
    print('  row',k,'uses',[n for n in names if dg[idx[n]]>0 and not (n[0] in 'pt' and n[1:].isdigit())],flush=True)
# ---------- (1) constant states, symbolic
consts=['I','P','P1','A1','e','j','H40','H22','H13','H04','H50','H41','H32','H23','H14','H05']
bn=['K0','r0','X0']+consts
bctx=fmpq_mpoly_ctx.get(bn); bg=dict(zip(bn,bctx.gens()))
base={n:bctx.constant(0) for n in names}
base.update({c:bg[c] for c in consts})
base.update(K=bg['K0'],r=bg['r0'],X=bg['X0'],p0=bg['X0'],t0=(bg['r0']-bg['K0']*bg['X0']**2)*fmpq(1,2),
            b=bctx.constant(1),ib=bctx.constant(1))
rule=bg['K0']*bg['r0']-1
loc={n:sp.Symbol(n) for n in bn}
def at_base(f):
    g=divmod(f.compose(*[base[n] for n in names],ctx=bctx),rule)[1]
    return sp.sympify(str(g).replace('^','**'),locals=loc).subs(loc['r0'],1/loc['K0'])
cvals={k:at_base(rows[k]) for k in order}
cs=[loc[c] for c in ('P','A1','H40','H23','H32','H50')]
Jm=sp.Matrix([[sp.factor(sp.diff(cvals[k],c)) for c in cs] for k in order])
print('Jacobian (embedded rows 20,32,30,43,42,40) in (P,A1,H40,H23,H32,H50):')
for i,k in enumerate(order): print('  ',k,'diag',Jm[i,i],'; upper zero:',all(sp.simplify(Jm[i,j])==0 for j in range(i+1,6)))
print('det =',sp.factor(Jm.det()),flush=True)
# ---------- (2) first harmonic at the even circle, by series substitution with eps^2=0
X0s=0
def first_harmonic(sol):
    N=sp.Integer(sol['N']); w=sp.sqrt(2*N)
    cst={k:sp.Float(v,45) for k,v in sol['consts'].items()}
    B=sp.Float(sol['B'],45); c=sp.Float(sol['c'],45)
    eps,T=sp.symbols('eps T')
    # functions of l as Laurent polys in T (T=exp(i w l)), real parts via cc
    def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
    def tr1(f):
        f=sp.expand(f); return f.coeff(eps,0)+eps*f.coeff(eps,1)
    kap=B*T+B/T; chi=sp.I*w*c*T-sp.I*w*c/T   # real functions
    Ks=2*(1+eps*kap); rs=tr1((1-eps*kap)/2); Xs=eps*chi
    ps=tr1(Xs+Dl(Ks)*rs/2); Ys=tr1((Ks*(Dl(Xs)-Xs**2)+rs)/2)
    val={'K':Ks,'r':rs,'X':Xs,'I':sp.Rational(1,4),'b':1,'ib':1}
    f_,g_=ps,Ys
    for i in range(10):
        val[f'p{i}']=f_; val[f't{i}']=g_; f_,g_=tr1(Dl(f_)),tr1(Dl(g_))
    for kname in consts:
        if kname=='I': continue
        val[kname]=cst.get(kname,0)
    for kname in ('a','d','h','H31','P2','A2'): val[kname]=0
    out={}
    for k in order:
        R=rows[k]
        deg=R.degrees()
        used=[n for n in names if deg[idx[n]]>0]
        v0={}; v1={}
        for n in used:
            if n not in val: raise SystemExit(f'unset variable {n} in row {k}')
            e_=sp.expand(sp.sympify(val[n]))
            a0=e_.coeff(eps,0); assert not sp.sympify(a0).has(T), n
            v0[n]=mp.mpc(complex(sp.N(a0,45))) if False else mp.mpmathify(sp.N(a0,45))
            v1[n]=mp.mpmathify(sp.N(sp.expand(e_.coeff(eps,1)).coeff(T,1),45))
        acc0=mp.mpf(0); acc1=mp.mpf(0)
        for mon,co in R.to_dict().items():
            cof=mp.mpf(int(co.p))/int(co.q)
            facs=[(names[i],int(e)) for i,e in enumerate(mon) if e]
            pw=[v0[n]**e for n,e in facs]
            prod0=cof
            for x_ in pw: prod0*=x_
            acc0+=prod0
            for i_,(n,e) in enumerate(facs):
                if v1[n]==0: continue
                t=cof*e*v0[n]**(e-1)*v1[n]
                for j_,x_ in enumerate(pw):
                    if j_!=i_: t*=x_
                acc1+=t
        out[k]=(acc0,acc1)
    # first-order variations
    F=lambda K,X:1/K+K*X**2
    dK1=2*B; dX1=sp.I*w*c
    dF1=-dK1/4
    dG1=2*sp.Rational(1,4)*sp.N(sp.expand(Ys.coeff(eps,1)).coeff(T,1),40)
    dD2KX1=-(w**2)*2*dX1
    return out,dict(dF=sp.N(dF1,12),dG=sp.N(dG1,12),dD2KX=sp.N(dD2KX1,12)),max(abs(B),abs(w*c))
for pk in ['scratch/M296_review/v_first.pkl','scratch/M296_review/v_first_n456.pkl']:
    if not os.path.exists(pk): print('missing',pk); continue
    for sol in pickle.load(open(pk,'rb')):
        t1=time.time()
        out,var,scale=first_harmonic(sol)
        print(f"n^2={sol['N']} e={sp.N(sp.Float(sol['consts']['e'],40),15)} H40={sp.N(sp.Float(sol['consts']['H40'],40),8)}")
        for k in order: print('   row',k,'base value %.3e'%abs(out[k][0]),' first harmonic %.3e'%abs(out[k][1]))
        print('   kernel scale %.3e ; first harmonic of dF, dG, D^2(KX):'%scale,var,' (%.0fs)'%(time.time()-t1),flush=True)
        # sanity: a wrong kernel must not vanish
        bad=dict(sol); bad['c']=str(sp.Float(sol['c'],45)*sp.Rational(101,100))
        outb,_,_=first_harmonic(bad)
        print('   control (c scaled by 1.01): max first harmonic %.3e'%max(abs(outb[k][1]) for k in order),flush=True)
print('done (%.0fs)'%(time.time()-t0))
