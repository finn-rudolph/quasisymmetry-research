"""M296: the linearised six V rows at a constant solution as a 6x2 matrix of constant-coefficient operators L(D).
Exact gcd of its fifteen 2x2 minors in Q[lam] (lam = D on exp(lam l)), at rational sample constants.
gcd = 1  <=>  L(D) has a polynomial left inverse  <=>  L(D) delta = 0 has only delta = 0 on any interval
(no periodicity).  Samples: an even circle (K0=2, X0=0, I=1/4) and a helical constant state with odd constants.
Rows: X312 flat-metric recurrence, gauge V (a3=d3=H31=0)."""
import itertools, sys
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
from swarm.X312.metric import rankone
from swarm.X157.disk import Disk
r=Disk("V",4,bc=1)
rows=r.run()   # referee: EMBEDDED-disk rows
names=r.names; idx={n:i for i,n in enumerate(names)}
NJ=6
statevars=['K','r','X']+[f'p{i}' for i in range(NJ+1)]+[f't{i}' for i in range(NJ+1)]
order=[(2,0),(3,2),(3,0),(4,3),(4,2),(4,0)]
piv=['P','A1','H40','H23','H32','H50']          # solved from the six base equations (triangular, result 1.1)
free=['e','j','P1','H22','H13','H04','H41','H14','H05']
lam=sp.Symbol('lam')
def run(tag,K0,X0,I0,vals):
    cn=piv
    bctx=fmpq_mpoly_ctx.get(cn); bg=dict(zip(cn,bctx.gens()))
    Qf=lambda v: fmpq(int(sp.numer(v)),int(sp.denom(v)))
    Y0=(1/K0-K0*X0**2)/2
    base={n:bctx.constant(0) for n in names}
    base.update({c:bg[c] for c in cn})
    base.update({k:bctx.constant(Qf(sp.Rational(v))) for k,v in vals.items()})
    base.update(K=bctx.constant(Qf(K0)),r=bctx.constant(Qf(1/K0)),X=bctx.constant(Qf(X0)),I=bctx.constant(Qf(I0)),
                p0=bctx.constant(Qf(X0)),t0=bctx.constant(Qf(Y0)),b=bctx.constant(1),ib=bctx.constant(1))
    loc={n:sp.Symbol(n) for n in cn}
    at=lambda f: sp.sympify(str(f.compose(*[base[n] for n in names],ctx=bctx)).replace('^','**'),locals=loc)
    sol={}
    for key,c in zip(order,piv):
        v=sp.expand(at(rows[key]).subs(sol))
        s_=sp.solve(v,loc[c])
        assert len(s_)==1,(key,c,v)
        sol[loc[c]]=s_[0]
    eps,T,B,Cx=sp.symbols('eps T B Cx')
    Dl=lambda f: sp.expand(lam*T*sp.diff(f,T))
    lin1=lambda f:(lambda g: g.coeff(eps,0)+eps*g.coeff(eps,1))(sp.expand(f))
    Ks=K0*(1+eps*B*T); Xs=X0+eps*Cx*T; rs=(1-eps*B*T)/K0
    ps=lin1(Xs+Dl(Ks)*rs/2); Ys=lin1((Ks*(Dl(Xs)-Xs**2)+rs)/2)
    ser={'K':Ks,'r':rs,'X':Xs}; f,g=ps,Ys
    for i in range(NJ+1):
        ser[f'p{i}']=f; ser[f't{i}']=g; f,g=Dl(f),Dl(g)
    v1={n:sp.expand(ser[n].coeff(eps,1)).coeff(T,1) for n in statevars}
    L=[]
    for key in order:
        R=rows[key]
        used=[n for n in statevars if R.degrees()[idx[n]]>0]
        fh=sp.expand(sum(at(r.diff(R,n)).subs(sol)*v1[n] for n in used))
        L.append([sp.Poly(fh.coeff(B,1),lam),sp.Poly(fh.coeff(Cx,1),lam)])
    print(f'{tag}: K0={K0}, X0={X0}, I={I0}, free constants {vals}')
    print('   solved constants:',{str(k):v for k,v in sol.items()},'; H40>0:',sol[loc['H40']]>0)
    print('   degrees in lam of the rows (B column, Cx column):',[(a.degree(),b.degree()) for a,b in L])
    g=sp.Poly(0,lam)
    for i,j in itertools.combinations(range(6),2):
        mnr=L[i][0]*L[j][1]-L[i][1]*L[j][0]
        g=sp.gcd(g,mnr)
    print('   gcd of the fifteen 2x2 minors:',g.as_expr() if g.degree()>0 else ('1 (nonzero constant)' if not g.is_zero else '0'))
    g2=sp.gcd(L[0][0],L[0][1])
    print('   R20 alone: gcd of its two entries has degree',g2.degree(),'(one equation, two unknowns: kernel at every lam)')
    m3=[L[i][0]*L[j][1]-L[i][1]*L[j][0] for i,j in itertools.combinations(range(3),2)]
    g3=sp.gcd(sp.gcd(m3[0],m3[1]),m3[2])
    print('   three rows 20,32,30: gcd of the three minors has degree',g3.degree())
    m2=L[0][0]*L[1][1]-L[0][1]*L[1][0]
    print('   two rows 20,32: the minor has degree',m2.degree(),'; its real-lam^2<0 roots give periodic first-order solutions:',
          [sp.N(x,8) for x in sp.Poly(m2.as_expr(),lam).nroots(n=20) if abs(sp.re(x))<1e-12 and abs(sp.im(x))>1e-9])
R_=sp.Rational
run('even circle',sp.Integer(2),sp.Integer(0),R_(1,4),dict(e=R_(1,3),P1=R_(7,13),H22=R_(-2,7),H04=R_(-3,5),H14=R_(5,11)))
run('helical state, odd constants on',R_(3,2),R_(1,3),R_(2,5),dict(e=R_(1,3),j=R_(1,2),P1=R_(7,13),H22=R_(-3,1),H13=R_(-1,4),H04=R_(-3,5),H41=R_(1,6),H14=R_(5,11),H05=R_(2,9)))
print('done')
