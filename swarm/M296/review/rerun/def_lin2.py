"""M296: definite case, first-order periodic solutions of all six P4-P5 rows at an even ELLIPTICAL constant state.

Rows: X151 speed.raw(4) (accepted Q2,C32,Q3,C42,C43,Q4), all pairs zero (degrees particular).
Base: k0 (K0=k0^2 != 1), sigma=0, n=nu; even constants (b11=c21=c03=e31=e13=0).
K=K0(1+eps(B T+cc)), x=eps(i w c T+cc), DT=i w T, N=w^2.
Order of solves: Q2 base -> pp; Q2 harmonic -> kernel (B,c); C32,Q3 base+harmonic -> c30,c12,j2,I4;
C42,Q4 base and C42,C43,Q4 harmonic: five equations, linear in e40,e22,e04,pp2 -> augmented determinant Zdef.
Then a real root of Zdef in N for sample (b20,b02,I2).  Usage: def_lin2.py k0 nu b20 b02 I2   (D_FIRST in the environment: where to pickle the solutions)"""
import sys, time
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0,"swarm/X151")
from speed import raw
args=[sp.Rational(a) for a in sys.argv[1:]]
k0v,nuv=(args+[sp.Integer(2),sp.Integer(1)])[:2] if len(args)>=2 else (sp.Integer(2),sp.Integer(1))
samp=args[2:5] if len(args)>=5 else [sp.Rational(1,3),sp.Rational(-1,2),sp.Rational(2,5)]
r,prev=raw(4)
names=list(r.g.keys()); idx={n:i for i,n in enumerate(names)}
order=['Q2','C32','Q3','C42','C43','Q4']
rows={k:prev[k] for k in order}
NJ=8
cst=['b20','b02','c30','c12','e40','e22','e04','j2','I2','I4','pp','pp2']
bctx=fmpq_mpoly_ctx.get(cst); bg=dict(zip(cst,bctx.gens()))
Q_=lambda v: fmpq(int(sp.numer(v)),int(sp.denom(v)))
K0=k0v**2
Y0=-nuv*(K0-1/K0)/2
base={n:bctx.constant(0) for n in names}
base.update({c:bg[c] for c in cst})
base.update(k=bctx.constant(Q_(k0v)),ki=bctx.constant(Q_(1/k0v)),nu=bctx.constant(Q_(nuv)),ni=bctx.constant(Q_(1/nuv)),
            T0=bctx.constant(Q_(Y0)))
loc={n:sp.Symbol(n,real=True) for n in cst}
def at_base(f): return sp.sympify(str(f.compose(*[base[n] for n in names],ctx=bctx)).replace('^','**'),locals=loc)
b20,b02,c30,c12,e40,e22,e04,j2,I2,I4,pp,pp2=[loc[c] for c in cst]

w=sp.Symbol('w',positive=True); N=sp.Symbol('N',positive=True)
eps,T,Cx=sp.symbols('eps T Cx'); B=sp.Symbol('B',real=True); c=sp.Symbol('c',real=True)
def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
lin1=lambda f:(lambda g: g.coeff(eps,0)+eps*g.coeff(eps,1))(sp.expand(f))
Ks=K0*(1+eps*B*T); xs=eps*Cx*T; rs=(1-eps*B*T)/K0
ks=k0v*(1+eps*B*T/2); kis=(1-eps*B*T/2)/k0v
ps=lin1(xs+Dl(Ks)*rs/2)
Ys=lin1(Ks*(Dl(xs)-xs**2-nuv**2*(1-rs*rs))/(2*nuv))
assert sp.simplify(Ys.coeff(eps,0)-Y0)==0
ser={'k':ks,'ki':kis,'x':xs}; f,g=ps,Ys
for i in range(NJ+1):
    ser[f'P{i}']=f; ser[f'T{i}']=g; f,g=Dl(f),Dl(g)
v1={n:sp.expand(s_.coeff(eps,1)).coeff(T,1) for n,s_ in ser.items()}
t0=time.time()
const0={}; first={}
for key in order:
    R=rows[key]
    const0[key]=sp.expand(at_base(R))
    used=[n for n in v1 if R.degrees()[idx[n]]>0]
    g=sp.expand(sum(at_base(R.derivative(idx[n]))*v1[n] for n in used).subs(Cx,sp.I*w*c))
    re_,im_=sp.expand(sp.re(g)),sp.expand(sp.im(g))
    assert re_==0 or im_==0,key
    h=re_ if im_==0 else sp.expand(im_/w)
    first[key]=sp.expand(h.subs(w,sp.sqrt(N)))
    assert not first[key].has(w)
    print(key,'base value zero:',const0[key]==0,'; harmonic part is', 'real' if im_==0 else 'imaginary',' (%.0fs)'%(time.time()-t0),flush=True)
print(f'base: K0={K0}, nu={nuv}, Y0={Y0}, G0={Y0**2}, F0=nu(K0+1/K0)={nuv*(K0+1/K0)}')
# 1. Q2
s1=sp.solve(const0['Q2'],pp,dict=True)[0]; print('Q2 base -> pp =',s1[pp])
sub=dict(s1)
q=sp.expand(first['Q2'].subs(sub))
bb=sp.factor(-q.coeff(c,1)); cc_=sp.factor(q.coeff(B,1))
print('Q2 harmonic kernel: (B,c) = (',bb,',',cc_,')')
kern={B:bb,c:cc_}
# 2. C32, Q3: base + harmonic, unknowns c30,c12,j2,I4
e4=[sp.expand(const0[k].subs(sub)) for k in ('C32','Q3')]+[sp.expand(first[k].subs(sub).subs(kern)) for k in ('C32','Q3')]
u4=[c30,c12,j2,I4]
print('P4 block linear in (c30,c12,j2,I4):',all(sp.Poly(x_,*u4).total_degree()<=1 for x_ in e4))
M4,r4=sp.linear_eq_to_matrix(e4,*u4)
d4=sp.factor(M4.det())
print('P4 block determinant:',d4)
s4=sp.solve(e4,u4,dict=True)[0]
sub.update({k_:sp.factor(v) for k_,v in s4.items()})
# 3. P5 block
e5=[sp.together(const0[k].subs(sub)) for k in ('C42','Q4')]+[sp.together(first[k].subs(sub).subs(kern)) for k in ('C42','C43','Q4')]
e5=[sp.expand(sp.numer(x_)) for x_ in e5]
u5=[e40,e22,e04,pp2]
print('P5 block linear in (e40,e22,e04,pp2):',all(sp.Poly(x_,*u5).total_degree()<=1 for x_ in e5))
M5,r5=sp.linear_eq_to_matrix(e5,*u5)
# sample the free constants, then the compatibility in N
sv={b20:samp[0],b02:samp[1],I2:samp[2]}
A5=M5.subs(sv).row_join(r5.subs(sv))
Z=sp.factor(A5.det(method='berkowitz'))
Zp=sp.Poly(sp.numer(sp.together(Z)),N)
print(f'sample b20={samp[0]}, b02={samp[1]}, I2={samp[2]}: Zdef has degree {Zp.degree()} in N')
fl=sp.factor_list(Zp.as_expr(),N)
print('factor degrees of Zdef in N:',[(sp.Poly(f_,N).degree(),m_) for f_,m_ in fl[1]])
d4s=sp.numer(sp.together(d4.subs(sv)))
roots=[]
for f_,m_ in fl[1]:
    fp=sp.Poly(f_,N)
    if fp.degree()==0: continue
    if sp.rem(sp.Poly(d4s,N),fp).is_zero and fp.degree()<=2:
        print('   factor of degree',fp.degree(),'divides the P4 determinant or is N: skipped'); continue
    for iv,mult in fp.intervals():
        if iv[1]<=0: continue
        rt=fp.refine_root(iv[0],iv[1],eps=sp.Rational(1,10**45)) if iv[0]!=iv[1] else iv
        mid=(rt[0]+rt[1])/2
        if mid>0: roots.append(sp.N(mid,45))
print('positive real roots N of the remaining factors of Zdef:',[sp.N(x_,12) for x_ in roots])
dump=[]
for N0 in roots:
    full=dict(sv); full[N]=N0
    Mn=M5.subs(full).evalf(40); rn=r5.subs(full).evalf(40)
    best=None
    for drop in range(5):
        keep=[i for i in range(5) if i!=drop]
        try:
            xsol=Mn.extract(keep,list(range(4))).LUsolve(rn.extract(keep,[0]))
        except Exception: continue
        res=max(abs(v) for v in (Mn*xsol-rn))
        if best is None or res<best[0]: best=(res,xsol)
    res,xsol=best
    vals={k_:sp.N(v.subs(full),40) for k_,v in sub.items()}
    allc=dict(full); allc.update(vals); allc.update(dict(zip(u5,xsol)))
    kk={B:sp.N(bb.subs(allc),40),c:sp.N(cc_.subs(allc),40)}
    chk0=max(abs(sp.N(const0[k].subs(allc),40)) for k in order)
    chk1=max(abs(sp.N(first[k].subs(kk).subs(allc),40)) for k in order)
    scale=max(abs(kk[B]),abs(kk[c]))
    print(f' N={sp.N(N0,15)} (frequency w={sp.N(sp.sqrt(N0),10)}):')
    print('   constants:',{str(k_):sp.N(v,10) for k_,v in allc.items() if k_!=N})
    print(f'   max|base rows| {sp.N(chk0,3)}; max|first-harmonic coefficients of the six rows| {sp.N(chk1,3)} (kernel scale {sp.N(scale,3)})')
    dump.append(dict(k0=str(k0v),nu=str(nuv),N=str(N0),consts={str(k_):str(sp.N(v,40)) for k_,v in allc.items() if k_!=N},B=str(kk[B]),c=str(kk[c])))
    dF=nuv*(K0-1/K0)*kk[B]; dG=2*Y0*sp.N(sp.expand(Ys.coeff(eps,1).coeff(T,1)).subs(Cx,sp.I*sp.sqrt(N0)*kk[c]).subs(B,kk[B]).subs(w,sp.sqrt(N0)),30)
    print(f'   first-order variations: dK/K0 = {sp.N(kk[B],8)},  dF = {sp.N(dF,8)},  dG = {sp.N(dG,8)}')
import pickle, os; pickle.dump(dump,open(os.environ.get('D_FIRST','scratch/M296_review/d_first.pkl'),'wb'))
print('done (%.0fs)'%(time.time()-t0))
