"""Compare scalar conditions on the two P5 families without a strength gauge."""
from curl import export, here
import sympy as s, json
A,o,I,r,x=s.symbols('A om I2 r x')
tst=json.loads((here.parent/'X31/runs/pressure_double_reduced.json').read_text())
M=(A**2-1)*(12*A*I**4*o+4*A*I**2*o**3-8*I**3*o**2+8*I**2*o-2*o**3)-3*A*o+8*I
D=(72*A**5*I**6*o-72*A**4*I**5*o**2-36*A**4*I**4*o+48*A**4*I**2*o**3-144*A**3*I**6*o-10*A**3*I**2*o-24*A**3*o**3
 +144*A**2*I**5*o**2-60*A**2*I**4*o+144*A**2*I**3-6*A**2*I**2*o**3+114*A**2*I*o**2+5*A**2*o+72*A*I**6*o
 -72*A*I**3*o**2+10*A*I**2*o-56*A*I-21*A*o**3-72*I**5*o**2+72*I**4*o-72*I**3-18*I**2*o**3)
def run(a):
    names,R=export(a,4)
    c=R['Q2'].context()
    E={}
    for label,f in R.items():
        for p,y in f.to_dict().items():
            key=(label,p[names.index('k')]-p[names.index('L')],p[names.index('w')])
            assert key[2] in (0,1)
            q=tuple(0 if n in ('k','L','w') else i for n,i in zip(names,p))
            E.setdefault(key,{})[q]=y
    E={k:s.sympify(str(c.from_dict(f)).replace('^','**'),locals={'omi':1/o}) for k,f in E.items()}
    print(a,len(E),'coefficients',flush=True)
    seq=[('Q2',1,1,'b11'),('C32',1,1,'c21'),('Q2',2,0,'b02')]
    seq+=([('Q3',-2,0,'b20'),('C32',2,0,'j2'),('Q3',2,0,'c12'),('Q2',0,0,'pp'),('C32',0,0,'I4'),('Q3',0,0,'c30')] if a==1 else
          [('C32',2,0,'j2'),('Q3',2,0,'c12'),('Q2',-2,0,'b20'),('Q2',0,0,'pp'),('Q3',-2,0,'c30'),('C32',0,0,'I4')])
    seq+=[('C43',0,0,'e13'),('C42',1,1,'e31'),('C43',1,1,'e04'),('C42',2,0,'e22'),('Q4',2,0,'e40'),('Q4',0,0,'pp2')]
    def unit(z):
        z=s.factor(z)
        assert z and z.as_coeff_Mul()[1]==A**z.as_powers_dict()[A]*o**z.as_powers_dict()[o],z
        return z
    for *key,v in seq:
        y=E[tuple(key)]
        h=s.Symbol(v)
        u=unit(y.diff(h))
        val=s.cancel(-y.xreplace({h:0})/u)
        E={k:s.cancel(y.xreplace({h:val})) if h in y.free_symbols else y for k,y in E.items()}
        assert not E[tuple(key)]
    print('15 invertible pivots',flush=True)
    E={k:s.factor(v) for k,v in E.items() if v}
    if a==1:
        F={('Q4',-4,0):(2*I**2*o/(5*A),M),('Q4',-2,0):(o*(2*A*I**2-5)/(10*A),M),('C42',0,0):(1/(15*A),D)}
    else:
        F={k:(y,s.sympify(h['poly']).subs(x,o**2)) for k,y,h in zip(
            [('Q3',0,0),('Q4',-2,0),('C42',0,0)],[o**2,2*o**2/5,-o/30],tst)}
    assert set(E)==set(F)
    for k,(scale,f) in F.items():
        v=E[k] if a==1 else E[k].subs(I,o*(A+r))
        assert s.expand(v-scale*f)==0
        print('ratio',k,scale)
    print('all P5 conditions equivalent',a,flush=True)
for a in (1,2):run(a)
