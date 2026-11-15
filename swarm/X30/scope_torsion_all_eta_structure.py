"""Short exact first-order structure of the all-eta torsion-only chart."""
import json,time,itertools
from pathlib import Path
import sympy as s
start=time.time()
d=json.loads(Path('swarm/X30/runs/scope_torsion_all_eta_system.json').read_text())
loc={v:s.Symbol(v) for v in d['variables']};x,y,p=s.symbols('x y p')
E={n:[s.sympify(r['equation'].replace('^','**'),locals=loc) for r in d['equations']
      if r['source_order']==n and r['source_key'][3]<2] for n in [2,3,4]}
v2=s.symbols('c20 c2c');A2,b2=s.linear_eq_to_matrix(E[2],v2)
print('det2',s.factor(A2.det()),flush=True)
sol2=A2.inv(method='DM')*b2;sub2={v:s.factor(e) for v,e in zip(v2,sol2)}
print('sub2',sub2,flush=True)
v3=s.symbols('c31 c33 J K');A3,b3=s.linear_eq_to_matrix(E[3],v3)
bb=b3.applyfunc(lambda e:s.cancel(e.subs(sub2,simultaneous=True)))
null=A3.T.nullspace();print('rank3',A3.rank(),'leftnull',null,flush=True)
comp=[s.factor((v.T*bb)[0]) for v in null]
print('compatibility3',comp,flush=True)
out={'det2':str(s.factor(A2.det())),'substitutions2':{str(k):str(v) for k,v in sub2.items()},
     'matrix3':[[str(v) for v in row] for row in A3.tolist()], 'compatibility3':[str(v) for v in comp]}
if len(comp)==1:
    pp=s.solve(comp[0],p)
    print('pressure solutions',pp,flush=True)
    out['pressure_solutions']=[str(v) for v in pp]
if A3.rank()==3:
    minors=[]
    for rr in itertools.combinations(range(4),3):
        for cc in itertools.combinations(range(4),3):
            det=s.factor(A3[list(rr),list(cc)].det())
            if det:minors.append({'rows':list(rr),'cols':list(cc),'det':str(det)})
    out['rank3_minors']=minors;print('firstminors',minors[:4],flush=True)
    kernel=A3.nullspace()[0];print('kernel',kernel,flush=True)
    v4=s.symbols('c40 c42 c44 Q');A4,b4=s.linear_eq_to_matrix(E[4],v4)
    highdets=[]
    for rr in itertools.combinations(range(5),4):
        det=s.factor(A4[list(rr),:].det())
        if det:highdets.append({'rows':list(rr),'det':str(det)})
    out['high_minors']=highdets;print('high minors',highdets,flush=True)
    extra=s.Matrix([sum(s.diff(e,v)*kernel[i] for i,v in enumerate(v3)) for e in E[4]])
    pp=s.sympify(out['pressure_solutions'][0])
    sub2p={v:s.factor(e.subs(p,pp)) for v,e in sub2.items()};sub2p[p]=pp
    extra=extra.applyfunc(lambda e:s.cancel(e.subs(sub2p,simultaneous=True)))
    combined=s.factor(A4.row_join(extra).det(method='domain-ge'))
    print('combined high/K determinant',combined,flush=True)
    out['kernel']=[str(v) for v in kernel];out['combined_high_determinant']=str(combined)
Path('swarm/X30/runs/scope_torsion_all_eta_structure.json').write_text(json.dumps(out,indent=2))
print('elapsed',time.time()-start,flush=True)
