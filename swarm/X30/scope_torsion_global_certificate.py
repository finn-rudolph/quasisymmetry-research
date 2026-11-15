"""Compact exact resultant certificate excluding all nonzero x,y torsion data.

The three Q-resultants force y=1 after y!=0; direct y=1 minor gcd forces
x=0, contradicting the sole xy guard. No numerical evidence is used.
"""
import json,time
from pathlib import Path
import sympy as s
start=time.time();x,y=s.symbols('x y');prime=101
pairs=[(0,1),(0,2),(0,4)];guard=y**18*(y-1)**4
records=[];quotients=[]
for i,j in pairs:
    source='swarm/X30/runs/scope_torsion_resultant_x_%d_%d.json'%(i,j)
    d=json.loads(Path(source).read_text());res=s.Poly(s.sympify(d['resultant']),y,domain=s.QQ)
    content,primitive=res.primitive();q=primitive.exquo(s.Poly(guard,y,domain=s.QQ))
    qc,q=q.primitive();assert all(c.q==1 for c in q.all_coeffs())
    quotient=s.Poly(q.as_expr(),y,modulus=prime)
    assert quotient.degree()==q.degree(),('degree drop',source)
    records.append({'source':source,'removed_content':str(content*qc),'quotient_degree':q.degree(),
                    'quotient_ascending':[int(c) for c in reversed(q.all_coeffs())],
                    'mod_ascending':[int(c)%prime for c in reversed(quotient.all_coeffs())]})
    quotients.append(quotient)
a,b,g=s.gcdex(quotients[0],quotients[1]);c,d,one=s.gcdex(g,quotients[2])
assert one.as_expr()==1
mult=[c*a,c*b,d]
assert sum((u*v for u,v in zip(mult,quotients)),s.Poly(0,y,modulus=prime)).as_expr()==1
asc=lambda f:[int(v)%prime for v in reversed(f.all_coeffs())]

minor_data=json.loads(Path('swarm/X30/runs/scope_torsion_minors.json').read_text())
special=[];special_meta=[]
for k in [0,1]:
    f=s.Poly(s.sympify(minor_data['minors'][k]['polynomial'].replace('^','**')).subs(y,1),x,domain=s.QQ)
    multiplicity=min(mon[0] for mon,co in f.terms())
    f=f.exquo(s.Poly(x**multiplicity,x));co,primitive=f.primitive()
    fm=s.Poly(primitive.as_expr(),x,modulus=prime);assert fm.degree()==primitive.degree()
    special.append(fm)
    special_meta.append({'minor':k,'removed_x_power':multiplicity,'removed_content':str(co),
        'integer_ascending':[int(v) for v in reversed(primitive.all_coeffs())], 'mod_ascending':asc(fm)})
u,v,one=s.gcdex(*special);assert one.as_expr()==1
assert (u*special[0]+v*special[1]).as_expr()==1
out={'verified':True,'prime':prime,'resultant_guard':str(guard),'resultants':records,
     'resultant_bezout_ascending':[asc(f) for f in mult],
     'special_y1':special_meta,'special_y1_bezout_ascending':[asc(u),asc(v)],
     'conclusion':'no common augmented-minor zero over C with x*y != 0', 'seconds':time.time()-start}
txt=json.dumps(out,indent=2);assert len(txt)<2_000_000
Path('swarm/X30/runs/scope_torsion_global_certificate.json').write_text(txt)
print('three resultant quotients degrees',[f.degree() for f in quotients],flush=True)
print('degree-preserving modular three-polynomial Bezout identity PASS',flush=True)
print('special y=1 minors degrees',[f.degree() for f in special], 'removed x powers',[r['removed_x_power'] for r in special_meta],flush=True)
print('degree-preserving y=1 Bezout identity PASS',flush=True)
print('EXACT CHARACTERISTIC-ZERO EXCLUSION: all x*y != 0',time.time()-start,'seconds',flush=True)
