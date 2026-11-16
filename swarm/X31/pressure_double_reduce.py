"""Three-polynomial fourth-order system in A, r=J/omega, x=omega^2."""
import json,sympy as s
from pathlib import Path

OUT=Path('swarm/X31/runs')
d=json.loads((OUT/'pressure_frequency_double.json').read_text())
A,J,om,r,x,z=s.symbols('A J om r x z')
source=[s.sympify(d['H'])]+[s.sympify(v) for v in d['residuals']]
out=[];records=[]
for expr in source:
    num,den=s.fraction(s.cancel(expr.subs(J,r*om)))
    p=s.Poly(num,A,r,om)
    low=min(m[2] for m,c in p.terms())
    assert all((m[2]-low)%2==0 for m,c in p.terms())
    q=s.Poly.from_dict({(m[0],m[1],(m[2]-low)//2):c for m,c in p.terms()},(A,r,x))
    content,q=q.primitive()
    out.append(q.as_expr())
    records.append({'poly':str(q.as_expr()),'omega_power_removed':low,'content':str(content),'denominator':str(den)})
    print('poly',len(out),'degrees',q.degree_list(),'terms',len(q.terms()),'factor',s.factor(q.as_expr()),flush=True)
sat=s.expand(z*x*A*(A*A-1)-1)
allp=out+[sat];vars=(z,A,r,x)
def emit(p,prime):
    p=s.Poly(p,*vars)
    terms=[]
    for mon,c in p.terms():
        c=int(c)%prime if prime else int(c)
        if not c:continue
        term=str(c)
        for v,power in zip(vars,mon):
            if power:term+='*'+str(v)+(f'^{power}' if power>1 else '')
        terms.append(term)
    return '+'.join(terms).replace('+-','-') or '0'
for prime in [0,32003,65521]:
    target=OUT/f'pressure_double_p{prime}.msolve'
    target.write_text(','.join(map(str,vars))+'\n'+str(prime)+'\n'+',\n'.join(emit(p,prime) for p in allp)+'\n')
    sing=f'ring R={prime},(z,A,r,x),dp;\nideal I='+','.join(emit(p,prime) for p in allp)+';\noption(redSB);\nideal G=std(I);\nG;\nvdim(G);\nquit;\n'
    (OUT/f'pressure_double_p{prime}.sing').write_text(sing)
(OUT/'pressure_double_reduced.json').write_text(json.dumps(records,indent=2))
