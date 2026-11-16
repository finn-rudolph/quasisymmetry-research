"""Reduce the two new constant-free fifth-order conditions."""
import sympy as s,json,pickle
A,nu,I2,r,x=s.symbols('A nu I2 r x')
pure={k:s.sympify(v) for k,v in json.load(open('swarm/X31/runs/fifth_pure.json')).items()}
cr=pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl','rb'))
F=s.sympify(cr['F4']);D=s.sympify(cr['D4'])
H=s.cancel(pure["('Q5', -4, 0)"]*(-90*A**2/nu))
J=s.cancel(pure["('Q5', -2, 0)"]*(-180*A**2/nu))
def transform(f):
    p=s.Poly(s.expand(f.subs(nu,r*I2)/I2),I2)
    out=0
    for (k,),v in p.terms():
        assert k%2==0
        out+=v*x**(k//2)
    return s.Poly(out,A,x,r).primitive()[1].as_expr()
ps=[transform(f) for f in (F,D,H,J)]
print('raw sizes',[(len(s.Poly(f,A,x,r).terms()),s.Poly(f,A,x,r).total_degree()) for f in ps],flush=True)
# Ordinary multivariate polynomial divisions: identities, no zero-set assumption.
for i in (2,3):
    q,h=s.reduced(ps[i],ps[:2],A,x,r,order='grevlex')
    h=s.factor(h)
    print('reduced',i,':',h,flush=True)
    ps[i]=s.Poly(h,A,x,r).primitive()[1].as_expr()
out={'variables':['A','x','r'],'polynomials':dict(zip(('F','D','H','J'),[str(f) for f in ps]))}
json.dump(out,open('swarm/X31/runs/fifth_reduced.json','w'),indent=2)
for name,f in zip(('F','D','H','J'),ps): print(name,'=',s.factor(f),flush=True)
# Saturation A*x*r != 0, A^2 != 1; valid for the requested real nonconstant class.
sat=s.Symbol('sat')
ideal=ps+[sat*A*x*r*(A*A-1)-1]
def sing(p): return str(s.expand(p)).replace('**','^')
for prime in (0,32003,65521):
    txt=f'ring R={prime},(sat,A,x,r),dp;\nideal I='+','.join(sing(f) for f in ideal)+';\noption(redSB);\nideal G=std(I);\nG;\nquit;\n'
    open(f'swarm/X31/runs/fifth_ideal_{prime}.sing','w').write(txt)
