"""M296: definite case (statement 19/20 data, all degrees particular).  Constant states and first harmonics of the
six P4-P5 rows Q2,C32,Q3,C42,C43,Q4 (X151 speed.raw(4), the accepted rows; ring of X151).

State: K=k^2, x=-n sigma, p=Dk/k+x, Y=tau-I2+n/K;  Dk=k(p-x), Dx=x^2+n^2(1-1/K^2)+2nY/K.
Constant state: p=x0, Y=-K0(x0^2+n^2(1-1/K0^2))/(2n).
Part 1: Jacobian of the constant-state rows in the constants (general K0=k0^2, x0, n).
Part 2: at an even elliptical circle (k0=2, x0=0, n=nval; b11=c21=c03=e31=e13=0): first harmonic
        K=K0(1+eps(B T+cc)), x=eps(Cx T+cc), DT=i w T.  Usage: def_lin.py [nval]"""
import sys, time, itertools
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0,"swarm/X151")
from speed import raw
r,prev=raw(4)
names=list(r.g.keys()); idx={n:i for i,n in enumerate(names)}
order=['Q2','C32','Q3','C42','C43','Q4']
rows={k:prev[k] for k in order}
NJ=6
jets=[f'P{i}' for i in range(NJ+1)]+[f'T{i}' for i in range(NJ+1)]
cst=['b20','b11','b02','c30','c21','c12','c03','e40','e31','e22','e13','e04','j2','I2','I4','pp','pp2']
used_all=set()
for R in rows.values():
    d=R.degrees(); used_all|={n for n in names if d[idx[n]]>0}
print('variables used by the six rows:',sorted(used_all))

# ---------- Part 1: general constant state ----------
bn=['k0','ki0','x0','nu','ni']+cst
bctx=fmpq_mpoly_ctx.get(bn); bg=dict(zip(bn,bctx.gens()))
half=fmpq(1,2)
base={n:bctx.constant(0) for n in names}
base.update({c:bg[c] for c in cst})
K0f=bg['k0']**2; r0f=bg['ki0']**2
Y0f=-K0f*(bg['x0']**2+bg['nu']**2*(1-r0f*r0f))*bg['ni']*half
base.update(k=bg['k0'],ki=bg['ki0'],nu=bg['nu'],ni=bg['ni'],x=bg['x0'],P0=bg['x0'],T0=Y0f)
rules=[bg['k0']*bg['ki0']-1,bg['nu']*bg['ni']-1]
def at_base(f):
    g=f.compose(*[base[n] for n in names],ctx=bctx)
    for ru in rules: g=divmod(g,ru)[1]
    return g
loc={n:sp.Symbol(n,real=True) for n in bn}
k0,x0,nu=loc['k0'],loc['x0'],loc['nu']
def tosym(g): return sp.sympify(str(g).replace('^','**'),locals=loc).subs({loc['ki0']:1/k0,loc['ni']:1/nu})
t0=time.time()
cval={k:tosym(at_base(R)) for k,R in rows.items()}
print('constant-state values computed (%.0fs); numbers of terms:'%(time.time()-t0),{k:len(sp.Poly(sp.numer(sp.together(v))).terms()) for k,v in cval.items()})
cs=[loc[c] for c in cst]
J=sp.Matrix([[sp.diff(cval[k],c) for c in cs] for k in order])
print('which constants each constant-state row contains:')
for i,k in enumerate(order): print('  ',k,[cst[j] for j in range(len(cst)) if J[i,j]!=0])
ev={x0:0}; ev.update({loc[c]:0 for c in ('b11','c21','c03','e31','e13')})
print('on even constant states (x0=b11=c21=c03=e31=e13=0):',{k:('0' if sp.simplify(cval[k].subs(ev))==0 else 'nonzero') for k in order})
# pivots: try to find six constants with nonvanishing 6x6 minor
best=None
for comb in itertools.combinations([j for j in range(len(cst)) if cst[j]!='c03'],6):
    sub=J[:,list(comb)]
    # cheap numeric test at a random rational point
    pt={k0:sp.Rational(3,2),x0:sp.Rational(1,3),nu:sp.Rational(5,4)}
    pt.update({loc[c]:sp.Rational(i+2,i+5) for i,c in enumerate(cst)}); pt[loc['c03']]=0   # B03=c03=0 (statement 19)
    dv=sub.subs(pt).det()
    if dv!=0:
        best=comb; break
print('a nonvanishing 6x6 minor (at a random rational point with c03=0) uses constants:',[cst[j] for j in best] if best else None)
if best:
    sub=J[:,list(best)]
    print('  minor matrix zero pattern:')
    for i,k in enumerate(order): print('   ',k,[('*' if sub[i,j]!=0 else '0') for j in range(6)])
    diag=[sp.factor(sub[i,i]) for i in range(6)]
    print('  diagonal entries:',diag)
import pickle
pickle.dump({k:sp.srepr(v) for k,v in cval.items()},open('scratch/M296_review/def_const.pkl','wb'))
print('part 1 done (%.0fs)'%(time.time()-t0),flush=True)
