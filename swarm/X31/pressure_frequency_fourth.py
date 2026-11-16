"""Inspect exact highest fourth-order coefficients on the new D=1 family."""
from pressure_ellipse_class import EngineEllipse
import sympy as s,json,time
from pathlib import Path
t0=time.monotonic()
E=EngineEllipse(frequency=True,D_one=True);E.setB();E.first_order()
E.level(2);E.level(3);c4,q4=E.level(4)
print('engine seconds',time.monotonic()-t0,flush=True)
z={n:s.Symbol(n) for n in E.names};J=s.Symbol('J')
A,nu,om,I=[z[n] for n in ['A','nu','om','I2']]
d=json.loads(Path('swarm/X31/runs/pressure_frequency_solutions.json').read_text())
profiles={s.Symbol(k):s.sympify(v) for group in ['Q2','Q3'] for k,v in d[group].items()}
profiles[z['c21']]=0;profiles[z['c03']]=0
saved={}
for name,poly in [('C42',c4[2]),('C43',c4[3]),('Q4',q4)]:
    coeff=E.collect(poly)
    print(name,'keys',sorted(coeff),flush=True)
    for key in sorted(coeff):
        if key[0]<3:continue
        p=coeff[key]
        expr=s.sympify(str(p),locals=z).subs({z['omi']:1/om,z['nui']:1/nu,I:J+(nu-om)*A})
        expr=s.factor(expr.subs(profiles))
        expected={('C42',(4,0)):-4*(nu-2*om)*(nu-om)**2/5,
                  ('C43',(3,1)):4*(nu-2*om)*(nu-om)**2/(15*om),
                  ('Q4',(4,0)):4*(nu-2*om)*(nu-om)**2*(3*nu+2*om)/5}
        if (name,key) in expected:
            assert s.expand(expr-expected[(name,key)])==0
        saved[name+str(key)]=str(expr)
        print(name,key,expr,flush=True)
Path('swarm/X31/runs/pressure_frequency_fourth.json').write_text(json.dumps(saved,indent=2))
print('EXACT_Q_FREQUENCY_FOURTH_COEFFICIENTS_PASS',flush=True)
print('seconds',time.monotonic()-t0,flush=True)
