"""M296: independent re-derivation of X312 vcircle section 2: first-order periodic solutions of ALL six V rows
at the even circle K=2, X=tau=0, I=1/4 (gauge V, a3=d3=H31=0; even constants j=H13=H23=H41=H05=0).

Own perturbation code (gradient of each row at the constant state, contracted with the first harmonic of the jets);
the rows come from X312's flat-metric recurrence (same generator as vcircle.py, different linearisation code).
K = 2(1+eps(B T+cc)), X = eps(Cx T+cc), DT = i w T, w^2 = 2N.
Exact in sympy up to the choice of the real root e of Z(e,N) (then 40-digit numerics)."""
import sys, time
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
from swarm.X312.metric import rankone

r,m=rankone("V")
rows=m.run()
names=r.names; idx={n:i for i,n in enumerate(names)}
NJ=6
statevars=['K','r','X']+[f'p{i}' for i in range(NJ+1)]+[f't{i}' for i in range(NJ+1)]
consts=['P','P1','A1','e','H40','H22','H04','H50','H32','H14']
bctx=fmpq_mpoly_ctx.get(consts); bg=dict(zip(consts,bctx.gens()))
base={n:bctx.constant(0) for n in names}
base.update({c:bg[c] for c in consts})
base.update(K=bctx.constant(2),r=bctx.constant(fmpq(1,2)),I=bctx.constant(fmpq(1,4)),t0=bctx.constant(fmpq(1,4)),
            b=bctx.constant(1),ib=bctx.constant(1))
loc={n:sp.Symbol(n,real=True) for n in consts}
def at_base(f): return sp.sympify(str(f.compose(*[base[n] for n in names],ctx=bctx)).replace('^','**'),locals=loc)
P,P1,A1,e,H40,H22,H04,H50,H32,H14=[loc[c] for c in consts]

N=sp.Symbol('N',positive=True); w=sp.Symbol('w',positive=True)
eps,T,Cx=sp.symbols('eps T Cx'); B=sp.Symbol('B',real=True)
def Dl(f): return sp.expand(sp.I*w*T*sp.diff(f,T))
K0=sp.Integer(2)
Ks=K0*(1+eps*B*T); Xs=eps*Cx*T; rs=(1-eps*B*T)/K0
lin1=lambda f:(lambda g: g.coeff(eps,0)+eps*g.coeff(eps,1))(sp.expand(f))
ps=lin1(Xs+Dl(Ks)*rs/2); Ys=lin1((Ks*(Dl(Xs)-Xs**2)+rs)/2)
ser={'K':Ks,'r':rs,'X':Xs}; f,g=ps,Ys
for i in range(NJ+1):
    ser[f'p{i}']=f; ser[f't{i}']=g; f,g=Dl(f),Dl(g)
v1={n:sp.expand(ser[n].coeff(eps,1)).coeff(T,1) for n in statevars}

order=[(2,0),(3,0),(3,2),(4,0),(4,2),(4,3)]
const0={}; first={}
for key in order:
    R=rows[key]
    const0[key]=sp.expand(at_base(R))
    used=[n for n in statevars if R.degrees()[idx[n]]>0]
    first[key]=sp.expand(sum(at_base(r.diff(R,n))*v1[n] for n in used))
print('base values at the even circle:')
for k in order: print('  ',k,sp.factor(const0[k]))
sol=sp.solve([const0[k] for k in order if const0[k]!=0],[P,H22,A1,H50,H14],dict=True)[0]
print('base solve:',{str(k):sp.factor(v) for k,v in sol.items()})
first={k:sp.expand(v.subs(sol)) for k,v in first.items()}
# frequency: w^2 = 2N.  Cx = i w c (c real) makes every equation real.
c=sp.Symbol('c',real=True)
red={}
for k in order:
    g=sp.expand(first[k].subs(Cx,sp.I*w*c))
    re_,im_=sp.expand(sp.re(g)),sp.expand(sp.im(g))
    assert re_==0 or im_==0,(k,re_,im_)
    h=re_ if im_==0 else sp.expand(im_/w)
    red[k]=sp.expand(h.subs(w**2,2*N).subs(w,sp.sqrt(2*N)))
    assert not red[k].has(w)
q=red[2,0]
bb=sp.factor(-q.coeff(c,1)); cc=sp.factor(q.coeff(B,1))
print('R20 first harmonic: (',sp.factor(q.coeff(B,1)),') B + (',sp.factor(q.coeff(c,1)),') c')
kern={B:bb,c:cc}
print('kernel (B,c) proportional to (',bb,',',cc,');  vcircle: b=8N(e-N-2), c=-(7N+e-4)/2 ; ratio check:',
      sp.simplify(bb*(-(7*N+e-4)/2)-cc*8*N*(e-N-2))==0)
eqs=[sp.expand(red[k].subs(kern)) for k in order[1:]]
vars4=[H40,H04,H32,P1]
Mx,rhs=sp.linear_eq_to_matrix(eqs,*vars4)
print('five equations linear in (H40,H04,H32,P1):',all(not Mx[i,j].has(*vars4) for i in range(5) for j in range(4)))
Z=sp.factor(Mx.row_join(rhs).det(method='berkowitz'))
print('augmented determinant Z =',Z)
dump=[]
import os
for n in [int(x_) for x_ in os.environ.get('SIX_NS','2,3').split(',')]:   # SIX_NS=4,5,6 for further harmonics
    Zn=sp.Poly(sp.numer(sp.together(Z.subs(N,n*n))),e)
    roots=[rt for rt in Zn.nroots(n=40) if abs(sp.im(rt))<1e-30]
    good=[sp.re(rt) for rt in roots if -2*n*n<sp.re(rt)<4-n*n]
    print(f'n={n}: real roots of Z in e:',[sp.N(sp.re(rt),12) for rt in roots],'; in (-2N,4-N):',[sp.N(g_,12) for g_ in good])
    for e0 in good:
        Mn=Mx.subs({N:n*n,e:e0}).evalf(40); rn=rhs.subs({N:n*n,e:e0}).evalf(40)
        x=(Mn[:4,:]).LUsolve(rn[:4,:])
        resid=max(abs(v) for v in (Mn*x-rn))
        vals=dict(zip(vars4,x))
        full=dict(vals); full[e]=e0; full[N]=n*n
        chk=max(abs(sp.N(red[k].subs(kern).subs(full),40)) for k in order)
        basec={k_:sp.N(v.subs(full),15) for k_,v in sol.items()}
        print(f'   e={sp.N(e0,15)}: H40={sp.N(x[0],15)} H04={sp.N(x[1],15)} H32={sp.N(x[2],15)} P1={sp.N(x[3],15)}')
        print(f'   base constants {basec}')
        print(f'   max |first-harmonic coefficient| over the six rows = {sp.N(chk,3)} ; fifth equation residual {sp.N(resid,3)}')
        dump.append(dict(n=n,consts={str(k_):str(sp.N(v,40)) for k_,v in {**{k2:v2.subs(full) for k2,v2 in sol.items()},**vals,e:e0}.items()},
                         B=str(sp.N(bb.subs(full),40)),c=str(sp.N(cc.subs(full),40)),N=n*n))
        print(f'   first-order variation: dK = 2 B = {sp.N(2*bb.subs(full),8)} (so dF = -dK/4 is not 0), c = {sp.N(cc.subs(full),8)}')
import pickle; pickle.dump(dump,open(os.environ.get('V_FIRST','scratch/M296_review/v_first.pkl'),'wb'))
print('done')
