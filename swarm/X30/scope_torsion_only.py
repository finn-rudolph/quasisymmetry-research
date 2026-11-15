"""Short exact first-order eta=-1 torsion-only chart, source read-only."""
import json
import time
import sympy as s

start=time.time()
raw=json.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.json'))
nu,P,z,b20,b2c,b31,b33,j,I4,b40,b42,b44,P2=s.symbols('nu P z b20 b2c b31 b33 j I4 b40 b42 b44 P2')
E={}
for block in raw['constraints']:
    n=block['order']; E[n]=[]
    for row in block['rows']:
        i,l,m,ep=row['key']
        if (ep,m) not in [(0,0),(1,1)]:continue
        c=s.sympify(row['coefficient'])
        if c.has(s.I):c=s.expand(c/s.I)
        if ep:
            assert s.degree(c,z)<=1
            c=s.expand(c).coeff(z)
        E[n].append(c)
sub=s.solve(E[2],[b20,b2c],dict=True)[0]
print('order2',sub,flush=True)
ee=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[3]]
A,r=s.linear_eq_to_matrix(ee,[b31,b33,j,I4])
print('A3',A,'rhs3',r,flush=True)
print('nulls',A.T.nullspace(),flush=True)
compat=[s.factor((v.T*r)[0]) for v in A.T.nullspace()]
print('compat3',compat,flush=True)
for c in compat:
    if c:
        pp=s.solve(c,P)
        print('pressure options',pp,flush=True)
        if len(pp)==1:
            sub={var:s.factor(val.subs(P,pp[0])) for var,val in sub.items()}
            sub[P]=pp[0]
ee=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[3]]
sol3=list(s.linsolve(ee,[b31,b33,j,I4]))
print('sol3',sol3,flush=True)
if len(sol3)==1:
    for var,val in zip([b31,b33,j,I4],sol3[0]):
        if val!=var:sub[var]=s.factor(val)
    e4=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[4]]
    vars4=[v for v in (b40,b42,b44,P2,j,I4) if v not in sub]
    A4,r4=s.linear_eq_to_matrix(e4,vars4)
    print('vars4',vars4,'A4',A4,flush=True)
    print('compat4',[s.factor((v.T*r4)[0]) for v in A4.T.nullspace()],flush=True)
    sol4=list(s.linsolve(e4,vars4))
    print('sol4',sol4,flush=True)
    assert len(sol4)==1
    news={var:s.factor(val) for var,val in zip(vars4,sol4[0])}
    sub={var:s.factor(val.subs(news,simultaneous=True)) for var,val in sub.items()}
    sub.update(news)
    assert all(s.cancel(e.subs(sub,simultaneous=True))==0 for rows in E.values() for e in rows)
    print('first-order all equations exact PASS',flush=True)
    print('det4',s.factor(A4.det()),flush=True)
    raw2=json.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.json'))
    k2,t2=s.symbols('k2 t2');rows=[];labels=[]
    for block in raw2['constraints']:
        for row in block['rows']:
            i,l,m,ep=row['key']
            if (ep,m)!=(2,2):continue
            c=s.sympify(row['coefficient'])
            if c.has(s.I):c=s.expand(c/s.I)
            pp=s.Poly(c,z,k2,t2)
            assert all(mo in [(0,0,0),(1,0,0),(2,0,0),(0,1,0),(0,0,1)] for mo in pp.monoms())
            torsion=pp.coeff_monomial(z**2)+pp.coeff_monomial(k2)*k2+pp.coeff_monomial(t2)*t2
            torsion=s.cancel(torsion.subs(sub,simultaneous=True))
            rows.append([s.factor(torsion.coeff(k2)),s.factor(torsion.coeff(t2)),s.factor(torsion.subs({k2:0,t2:0}))])
            # cancel returns a factored rational numerator, so use derivatives.
            rows[-1][0]=s.factor(s.diff(torsion,k2));rows[-1][1]=s.factor(s.diff(torsion,t2))
            labels.append([block['order'],row['key']])
    MM=s.Matrix(rows);minors=[]
    for ids in [(0,1,2),(0,1,3),(0,1,4),(0,1,5)]:
        dd=s.factor(MM[list(ids),:].det());minors.append(dd)
        print('minor',ids,dd,flush=True)
    gcd=s.Poly(s.fraction(minors[0])[0],nu)
    for dd in minors[1:]:gcd=s.gcd(gcd,s.Poly(s.fraction(dd)[0],nu))
    print('numerator gcd',s.factor(gcd.as_expr()),flush=True)
    artifact={'substitutions':{str(k):str(v) for k,v in sub.items()},'order4_determinant':str(s.factor(A4.det())),
       'labels':labels,'quadratic_rows':[[str(v) for v in row] for row in rows],
       'minors':[str(v) for v in minors],'gcd':str(gcd.as_expr())}
    json.dump(artifact,open('swarm/X30/runs/scope_torsion_only.json','w'),indent=2)
print('elapsed',time.time()-start,flush=True)
