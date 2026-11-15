"""Low-cost symbolic structure on w=2y-1 and w=2y-2."""
import json,time
from pathlib import Path
import sympy as s
start=time.time()
d=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
loc={name:s.Symbol(name) for name in d['variables']}
x,y,p,w,c20,c2c=s.symbols('x y p w c20 c2c')
allE={n:[s.sympify(r['equation'],locals=loc) for r in d['equations'] if r['order']==n] for n in [2,3,4]}
out={}
for offset in [1,2]:
    E={n:[e.subs(w,2*y-offset) for e in ee] for n,ee in allE.items()}
    A,b=s.linear_eq_to_matrix(E[2],[c20,c2c])
    print('DIVISOR',offset,'order2 rank',A.rank(),flush=True)
    rec={}
    if offset==1:
        null=A.T.nullspace()
        comp=[s.factor((v.T*b)[0]) for v in null]
        print('compat2',comp,flush=True)
        rec['compatibility2']=[str(v) for v in comp]
        solp=s.solve(comp[0],p)
        print('pressure',solp,flush=True)
        rec['pressure_solutions']=[str(v) for v in solp]
    else:
        vals=A.inv(method='DM')*b
        sub={var:s.factor(val) for var,val in zip([c20,c2c],vals)}
        print('order2 substitutions',sub,flush=True)
        ee=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[3]]
        vv=s.symbols('c31 c33 J K');AA,bb=s.linear_eq_to_matrix(ee,vv)
        print('order3 rank',AA.rank(),flush=True)
        nn=AA.T.nullspace()
        print('nulls3',nn,flush=True)
        comp=[s.factor((v.T*bb)[0]) for v in nn]
        print('compat3',comp,flush=True)
        rec={'substitutions2':{str(v):str(val) for v,val in sub.items()},
             'compatibility3':[str(v) for v in comp],
             'matrix3':[[str(v) for v in row] for row in AA.tolist()]}
        if len(comp)==1:
            print('pressure degree',s.degree(s.fraction(comp[0])[0],p),flush=True)
            rec['pressure_degree']=int(s.degree(s.fraction(comp[0])[0],p))
    out[str(offset)]=rec
Path('swarm/X30/runs/scope_lower_exceptions.json').write_text(json.dumps(out,indent=2))
print('elapsed',time.time()-start,flush=True)
