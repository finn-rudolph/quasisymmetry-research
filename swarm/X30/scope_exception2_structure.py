"""Exact linear structure of w=2y-2; no Groebner calculation."""
import json,itertools,time
from pathlib import Path
import sympy as s
start=time.time()
data=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
loc={name:s.Symbol(name) for name in data['variables']}
x,y,p,w=s.symbols('x y p w');v3=s.symbols('c31 c33 J K');v4=s.symbols('c40 c42 c44 Q')
E={n:[s.sympify(row['equation'],locals=loc).subs(w,2*y-2) for row in data['equations'] if row['order']==n] for n in [2,3,4]}
ex=json.loads(Path('swarm/X30/runs/scope_lower_exceptions.json').read_text())['2']
sub2={s.Symbol(k):s.sympify(v) for k,v in ex['substitutions2'].items()}
A3,b3=s.linear_eq_to_matrix(E[3],v3)
ker=A3.nullspace();assert len(ker)==1
print('kernel',ker[0],flush=True)
minors=[]
for rows in itertools.combinations(range(4),3):
    for cols in itertools.combinations(range(4),3):
        dd=s.factor(A3[list(rows),list(cols)].det())
        if dd:
            minors.append({'rows':list(rows),'cols':list(cols),'det':str(dd)})
print('first minors',minors[:4],flush=True)
A4,b4=s.linear_eq_to_matrix(E[4],v4)
extra=s.Matrix([sum(s.diff(e,v)*ker[0][i] for i,v in enumerate(v3)) for e in E[4]])
extra=extra.applyfunc(lambda e:s.cancel(e.subs(sub2,simultaneous=True)))
AA=A4.row_join(extra)
det=s.factor(AA.det(method='domain-ge'))
print('five-profile determinant',det,flush=True)
out={'kernel':[str(v) for v in ker[0]],'rank3_minors':minors,'determinant5':str(det)}
factor=s.cancel(det/(-45864714240*x**3*y**13))
C=s.fraction(s.sympify(ex['compatibility3'][0]))[0]
res=s.factor(s.resultant(C,factor,p))
print('pressure resultant compatibility/det',res,flush=True)
out['determinant_factor']=str(factor);out['resultant_pressure']=str(res)
Path('swarm/X30/runs/scope_exception2_structure.json').write_text(json.dumps(out,indent=2))
print('elapsed',time.time()-start,flush=True)
