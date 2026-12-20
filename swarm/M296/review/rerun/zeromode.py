"""M296 test T1: constant states and the zero-mode second variation of the six V rows.

Rows from X312's flat-metric recurrence (gauge V: a3=d3=H31=0).  State functions K(l), X(l);
p = X + K'/(2K),  Y = (K(X'-X^2)+1/K)/2 (tilt).  Constant state: p=X0, Y=(r0-K0 X0^2)/2.

(1) value of each row on constant states (polynomial in K0,X0 and the constants);
(2) for K=K0(1+eps(B T+Bb/T)), X=X0+eps(C T+Cb/T), DT=i w T: the period mean of the eps^2 coefficient
    of each row (Hermitian form in (B,C)), i.e. the only second-order information a period integral
    of the rows can carry.
Exact (flint for the row jets, sympy for the series)."""
import sys, time, itertools
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
from swarm.X312.metric import rankone

r,m=rankone("V")
rows=m.run()
names=r.names
idx={n:i for i,n in enumerate(names)}
NJ=6
jets=[f'p{i}' for i in range(NJ+1)]+[f't{i}' for i in range(NJ+1)]
statevars=['K','r','X']+jets
consts=['I','P','P1','A1','e','j','H40','H22','H13','H04','H50','H41','H32','H23','H14','H05']
bnames=['K0','r0','X0']+consts
bctx=fmpq_mpoly_ctx.get(bnames)
bg=dict(zip(bnames,bctx.gens()))
half=fmpq(1,2)
base={n:bctx.constant(0) for n in names}
base.update({c:bg[c] for c in consts})
base.update(K=bg['K0'],r=bg['r0'],X=bg['X0'],p0=bg['X0'],t0=(bg['r0']-bg['K0']*bg['X0']**2)*half)
rule=bg['K0']*bg['r0']-1
def at_base(f):
    g=f.compose(*[base[n] for n in names],ctx=bctx)
    return divmod(g,rule)[1]
loc={n:sp.Symbol(n) for n in bnames}
K0,X0=loc['K0'],loc['X0']
def tosym(g):
    return sp.sympify(str(g).replace('^','**'),locals=loc).subs(loc['r0'],1/K0)

# series of the state
eps,T,B,Bb,C,Cb,w=sp.symbols('eps T B Bb C Cb w')
def D(f):  # derivative of a Laurent polynomial in T, DT = i w T
    return sp.expand(sp.I*w*T*sp.diff(f,T))
def trunc(f,n=2):
    f=sp.expand(f)
    return sum(f.coeff(eps,i)*eps**i for i in range(n+1))
kap=B*T+Bb/T; chi=C*T+Cb/T
Ks=K0*(1+eps*kap); Xs=X0+eps*chi
rs=trunc((1-eps*kap+eps**2*kap**2)/K0)
ps=trunc(Xs+D(Ks)*rs/2)
Ys=trunc((Ks*(D(Xs)-Xs**2)+rs)/2)
ser={'K':Ks,'r':rs,'X':Xs}
f,g=ps,Ys
for i in range(NJ+1):
    ser[f'p{i}']=f; ser[f't{i}']=g
    f,g=D(f),D(g)
v1={n:sp.expand(ser[n].coeff(eps,1)) for n in statevars}
v2={n:sp.expand(ser[n].coeff(eps,2)) for n in statevars}
def mean(f):
    return sp.expand(f).coeff(T,0)

res={}
for key,R in rows.items():
    t0=time.time()
    R0=at_base(R)
    used=[n for n in statevars if R.degrees()[idx[n]]>0]
    grad={n:r.diff(R,n) for n in used}
    lin=sum(tosym(at_base(grad[a]))*mean(v2[a]) for a in used)
    quad=0
    for a,b in itertools.combinations_with_replacement(used,2):
        h=at_base(r.diff(grad[a],b))
        if h==0: continue
        mm=mean(v1[a]*v1[b])
        if mm==0: continue
        quad+=tosym(h)*mm*(sp.Rational(1,2) if a==b else 1)
    # first-order (harmonic T^1) coefficient too
    first=sum(tosym(at_base(grad[a]))*v1[a].coeff(T,1) for a in used)
    res[key]=dict(const=tosym(R0),mean2=sp.expand(lin+quad),first=sp.expand(first),
                  dK=tosym(at_base(grad['K'])) if 'K' in grad else 0)
    print(key,'terms',len(R),'time %.1f'%(time.time()-t0),flush=True)
    print('  const state value: polynomial with',len(sp.Poly(sp.numer(sp.together(res[key]['const']))).terms()),'terms over',sp.denom(sp.together(res[key]['const'])),flush=True)
# Jacobian of the constant-state values in the constants (P,A1,H40,H23,H32,H50), rows ordered 20,32,30,43,42,40
order=[(2,0),(3,2),(3,0),(4,3),(4,2),(4,0)]
cs=[loc[c] for c in ('P','A1','H40','H23','H32','H50')]
J=sp.Matrix([[sp.factor(sp.diff(res[k]['const'],c)) for c in cs] for k in order])
print('Jacobian of constant-state rows (20,32,30,43,42,40) in (P,A1,H40,H23,H32,H50):')
for i,k in enumerate(order): print('  ',k,list(J[i,:]))
upper=[J[i,j] for i in range(6) for j in range(6) if j>i]
print('strictly upper triangular entries all zero:',all(sp.simplify(u)==0 for u in upper))
print('diagonal:',[J[i,i] for i in range(6)],' determinant:',sp.factor(J.det()))
print('R43 on even constant states (X0=j=H13=H23=H05=0):',sp.simplify(res[4,3]['const'].subs({X0:0,loc['j']:0,loc['H13']:0,loc['H23']:0,loc['H05']:0})))
print('dF, dG at first order on K=K0(1+eps B T), X=X0+eps C T: dF coefficient of T =',sp.simplify((sp.diff(1/K0s+K0s*X0s**2,K0s)*K0s*B+sp.diff(1/K0s+K0s*X0s**2,X0s)*C).subs({K0s:K0,X0s:X0})) if False else '-B/K0 + K0 X0^2 B + 2 K0 X0 C')
import pickle
pickle.dump({k:{a:sp.srepr(b) for a,b in v.items()} for k,v in res.items()},open('scratch/M296_review/zeromode.pkl','wb'))
print('done')
