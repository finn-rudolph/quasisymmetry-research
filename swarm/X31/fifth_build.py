"""X31: exact Laurent coefficient model for zero-quadrupole fifth order.

Read-only imports from M23's exact engine. All outputs stay in X31.
Gauge c03=c21=e31=e13=0; a flux-dependent theta shift achieves c03=0.
"""
import sys, time, pickle, json
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, 'swarm/M23')
from engine_g0_5 import EngineG05

OUT = Path('swarm/X31/runs')
OUT.mkdir(exist_ok=True)
t0=time.time()
nu,A,I2,c03=sp.symbols('nu A I2 c03')
sol3={sp.Symbol(k):sp.sympify(v) for k,v in pickle.load(open('swarm/M23/runs/g0_level3_sol.pkl','rb')).items()}
sol3[c03]=sp.Integer(0)
for _ in range(4):
    sol3={k:sp.factor(v.subs(sol3)) for k,v in sol3.items()}
sol3.update({sp.Symbol(n):sp.Integer(0) for n in ('c21','e31','e13')})
e4={k:sp.sympify(v).subs(c03,0) for k,v in pickle.load(open('swarm/M23/runs/g0_level4_eqs.pkl','rb')).items()}
new4=sp.symbols('e40 e22 e04 pp2')
ev=[e4[k] for k in ("('Q4', 0, 0)","('Q4', 2, 0)","('c2', 0, 0)","('c2', 2, 0)","('c3', 1, 1)")]
mat,rhs=sp.linear_eq_to_matrix(ev,new4)
# Select the first independent rows over Q(A,I2,nu).
_,pivots=mat.T.rref()
sq=mat[list(pivots),:]; rr=rhs[list(pivots),:]
det=sp.factor(sq.det())
print('fourth pivots',pivots,'det',det,flush=True)
sol4=dict(zip(new4,[sp.factor(x) for x in sq.inv()*rr]))
print('fourth denominators',{str(k):str(sp.denom(v)) for k,v in sol4.items()},flush=True)
json.dump({str(k):str(v) for k,v in sol4.items()},open(OUT/'fifth_sol4.json','w'),indent=2)

# A new polynomial ring realizes only the inverses already nonzero in our class.
new5=['g50','g41','g32','g23','g14','g05','j4','I6']
names=['Ai','nui','A','nu','I2']+new5
C=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,C.gens())); z=C.constant(0)
sy=sp.symbols(' '.join(names)); sm=dict(zip(names,sy))
def tofl(expr):
    expr=sp.cancel(expr)
    numerator,denom=sp.fraction(expr)
    dc,fac=sp.factor_list(denom)
    for f,e in fac:
        if f==A: numerator*=sm['Ai']**e
        elif f==nu: numerator*=sm['nui']**e
        else: raise ValueError(('unexpected denominator',denom))
    p=sp.Poly(sp.expand(numerator/dc),*sy)
    return C.from_dict({m:fmpq(int(c.p),int(c.q)) for m,c in p.terms()})
relA=g['Ai']*g['A']-1; relnu=g['nui']*g['nu']-1
def red(p):
    return divmod(divmod(p,relA)[1],relnu)[1]
repl={str(k):tofl(v) for k,v in (sol3|sol4).items()}
repl.update(g)
E=EngineG05(); E.setB(); E.first_order()
models={}
for n in (2,3,4,5):
    c,Q=E.level(n)
    print('built level',n,'seconds',round(time.time()-t0,2),flush=True)
    if n!=5: continue
    for nm,p in [('c2',c[2]),('c3',c[3]),('c4',c[4]),('Q5',Q)]:
        for key,row in E.collect(p).items():
            args=[repl.get(name,z) for name in E.names]
            out=red(row.compose(*args,ctx=C))
            if out:
                models[str((nm,)+key)]=str(out)
                degs=out.degrees()
                active=[names[i] for i in range(5,len(names)) if degs[i]]
                print('row',(nm,)+key,'terms',len(out),'new',active,flush=True)
json.dump({'names':names,'rows':models,'sol4':{str(k):str(v) for k,v in sol4.items()},'pivot_det':str(det)},open(OUT/'fifth_model.json','w'),indent=2)
print('MODEL_WRITTEN',len(models),'seconds',round(time.time()-t0,2),flush=True)
