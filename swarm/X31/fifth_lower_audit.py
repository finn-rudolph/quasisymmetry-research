"""Rebuild and verify the lower-order substitution used by the fifth proof."""
import sys,json,pickle,time
import sympy as s
sys.path.insert(0,'swarm/M23')
from engine_g0 import EngineG0
t0=time.time()
E=EngineG0();E.setB();E.first_order()
nu,A,I2,c03,nui=s.symbols('nu A I2 c03 nui')
sol={s.Symbol(k):s.sympify(v) for k,v in pickle.load(open('swarm/M23/runs/g0_level3_sol.pkl','rb')).items()}
sol[c03]=s.Integer(0)
for _ in range(4):sol={k:s.factor(v.subs(sol)) for k,v in sol.items()}
sol.update({s.Symbol(k):s.sympify(v) for k,v in json.load(open('swarm/X31/runs/fifth_sol4.json')).items()})
sol.update({s.Symbol(n):s.Integer(0) for n in ('c21','e31','e13')})
sol[nui]=1/nu
cr=pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl','rb'))
F=s.sympify(cr['F4']);D=s.sympify(cr['D4'])
counts=[]
for n in (2,3,4):
    c,Q=E.level(n)
    polys=[Q]+c[2:]
    nz=[];tot=0
    for p in polys:
        for key,row in E.collect(p).items():
            tot+=1
            expr=s.sympify(str(row).replace('^','**'))
            out=s.factor(expr.subs(sol,simultaneous=True))
            if out:
                assert n==4,(n,key,out)
                num=s.fraction(out)[0]
                assert s.rem(num,F,A,nu,I2)==0 or s.rem(num,D,A,nu,I2)==0,(key,out)
                nz.append(str(out))
    counts.append((n,tot,len(nz)))
print('lower levels (level,total rows,nonzero F4/D4 multiples):',counts)
assert counts[0][2]==counts[1][2]==0
print('LOWER_SUBSTITUTION_EXACT_AUDIT_PASS',round(time.time()-t0,2))
