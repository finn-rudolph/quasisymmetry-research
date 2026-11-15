"""Exact y=3,w=2 high-profile rank-drop stratum; bounded small algebra."""
import json,time
from pathlib import Path
import sympy as s
start=time.time()
d=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
loc={name:s.Symbol(name) for name in d['variables']}
x,y,p,w=s.symbols('x y p w')
E={n:[s.sympify(r['equation'],locals=loc).subs({y:3,w:2}) for r in d['equations'] if r['order']==n] for n in [2,3,4]}
sub={}
out={}
for n,names in [(2,'c20 c2c'),(3,'c31 c33 J K')]:
    vv=s.symbols(names)
    ee=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[n]]
    A,b=s.linear_eq_to_matrix(ee,vv)
    det=s.factor(A.det());print('block',n,'det',det,flush=True)
    values=A.inv(method='DM')*b
    for v,val in zip(vv,values):sub[v]=s.factor(val)
    print('sub',n,{str(v):str(sub[v]) for v in vv},flush=True)
vv=s.symbols('c40 c42 c44 Q')
ee=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[4]]
A,b=s.linear_eq_to_matrix(ee,vv)
print('rank4block',A.rank(),'nullity',len(A.T.nullspace()),flush=True)
minor3=s.factor(A[[1,2,3],[0,1,3]].det())
print('rank3 witness rows1,2,3 cols0,1,3',minor3,flush=True)
compat=[s.factor((u.T*b)[0]) for u in A.T.nullspace()]
print('compatibility',compat,flush=True)
out={'substitutions':{str(v):str(val) for v,val in sub.items()},'matrix':[[str(v) for v in row] for row in A.tolist()], 'rank3_minor':str(minor3),
    'compatibility':[str(v) for v in compat]}
if len(compat)==2:
    f,g=[s.fraction(v)[0] for v in compat]
    res=s.factor(s.resultant(f,g,p));print('pressure resultant',res,flush=True)
    out['resultant_p']=str(res)
    print('gcd',s.factor(s.gcd(f,g)),flush=True)
    R=s.Poly(res,x).exquo(s.Poly(x**2,x)).primitive()[1].as_expr()
    lin=s.Poly(g,p).LC()*f-s.Poly(f,p).LC()*g
    lp=s.expand(lin).coeff(p);lc=s.expand(lin).coeff(p,0)
    psol=s.factor(-lc/lp)
    print('pressure root formula',psol,flush=True)
    pn,pd=s.fraction(psol)
    assert s.gcd(R,pd)==1
    assert s.rem(s.fraction(s.cancel(f.subs(p,psol)))[0],R,x)==0
    assert s.rem(s.fraction(s.cancel(g.subs(p,psol)))[0],R,x)==0
    intervals=s.polys.polytools.intervals(R,eps=s.Rational(1,100000))
    print('real x intervals',intervals,flush=True)
    out['R']=str(R);out['pressure_formula']=str(psol)
    out['real_intervals']=[[str(ends[0]),str(ends[1]),int(mult)] for ends,mult in intervals]
Path('swarm/X30/runs/scope_rankdrop.json').write_text(json.dumps(out,indent=2))
print('elapsed',time.time()-start,flush=True)
