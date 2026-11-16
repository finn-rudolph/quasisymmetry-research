"""Independent first-order uniqueness audit for pure torsion modes3,4.
No producer or guarded-algebra import. Uses source polynomial matrices,
checks the exact pressure relation, kernel, and all relevant determinants.
"""
import json,time
from pathlib import Path
import sympy as s
start=time.time();base=Path('swarm/X30/runs');x,y,p=s.symbols('x y p')
out={}
for n in (3,4):
    d=json.loads((base/f'resume_modes_n{n}_torsion_all_eta_system.json').read_text())
    loc={v:s.Symbol(v) for v in d['variables']}
    E={k:[s.sympify(r['equation'].replace('^','**'),locals=loc) for r in d['equations']
          if r['source_order']==k and r['source_key'][3]<2] for k in (2,3,4)}
    v2=s.symbols('c20 c2c');v3=s.symbols('c31 c33 J K');v4=s.symbols('c40 c42 c44 Q')
    A2,b2=s.linear_eq_to_matrix(E[2],v2);assert s.expand(A2.det()+48*x*y)==0
    q2=A2.inv(method='DM')*b2;sub=dict(zip(v2,q2))
    A3,b3=s.linear_eq_to_matrix(E[3],v3)
    assert A3[1,:]==s.zeros(1,4)
    assert s.expand(A3[[0,2,3],[0,1,2]].det()+331776*x*x*y**5)==0
    F=-12*p*y*y+x*x*(85*y*y-82*y-3)+x*((16*n*n-12)*y*y+(-18*n*n+24)*y+2*n*n)-2*n*n*y
    assert s.cancel(b3[1].subs(sub,simultaneous=True)+s.Rational(3,2)*F)==0
    kernel=s.Matrix([-(y-1)/(4*y),(y-3)/(24*y),(y+1)/(2*y),1])
    assert all(s.cancel(v)==0 for v in A3*kernel)
    pp=s.solve(F,p)[0]
    A4,b4=s.linear_eq_to_matrix(E[4],v4)
    extra=s.Matrix([sum(s.diff(e,v)*kernel[i] for i,v in enumerate(v3)) for e in E[4]])
    subp={v:s.cancel(f.subs(p,pp)) for v,f in sub.items()};subp[p]=pp
    extra=extra.applyfunc(lambda f:s.cancel(f.subs(subp,simultaneous=True)))
    high=s.factor(A4.row_join(extra).det(method='domain-ge'))
    expect=(10273695989760 if n==3 else 642105999360)*x*x*y**13
    assert s.expand(high-expect)==0
    out[n]={'det2':'-48*x*y','det3_pivot':'-331776*x^2*y^5',
            'pressure_compatibility':str(F),'kernel':[str(v) for v in kernel],
            'det4_combined':str(high),'verified':True}
    print('MODE',n,'EXACT_GLOBAL_UNIQUENESS_AUDIT_PASS',flush=True)
(base/'resume_modes_determinants.json').write_text(json.dumps({'verified':True,'modes':out,'seconds':time.time()-start},indent=2)+'\n')
print('ALL_DETERMINANTS_PASS',time.time()-start,flush=True)
