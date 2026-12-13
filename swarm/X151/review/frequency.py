"""Cross-check the unrestricted frequency component of 1c5c866f at P4."""
from curl import export,here
import sympy as s,json
n,o,A,J=s.symbols('nu om A J')
names,rows=export('general',3)
r=rows['Q2'].context()
def at(f,j,l):
    q={}
    for mon,c in f.to_dict().items():
        if mon[names.index('k')]-mon[names.index('L')]!=j or mon[names.index('w')]!=l:continue
        q[tuple(0 if v in ('k','L','w') else i for v,i in zip(names,mon))]=c
    return s.sympify(str(r.from_dict(q)).replace('^','**'),locals={'I2':J+(n-o)*A,'ni':1/n,'omi':1/o})
data=json.loads((here.parent/'X31/runs/pressure_frequency_solutions.json').read_text())
solutions={s.Symbol(k):s.sympify(y) for block in ('Q2','Q3') for k,y in data[block].items()}
c21,c03=s.symbols('c21 c03')
solutions[c21]=c03
X={key:at(rows[key[0]],*key[1:]) for key in {(label,m[names.index('k')]-m[names.index('L')],m[names.index('w')]) for label,f in rows.items() for m in f.to_dict()}}
def test(keys,vs):
    u=s.symbols(vs)
    mat,Y=s.linear_eq_to_matrix([X[t].xreplace({k:y for k,y in solutions.items() if k not in u}) for t in keys],u)
    v=s.factor(mat.det())
    print('det',vs,v,flush=True)
    return v
assert not s.cancel(test([('Q2',j,0) for j in [2,-2,0]],'b20 b02 pp')+32*n**3*(n-o)/9)
assert not s.cancel(test([('C32',0,0),('C32',2,0),('Q3',-2,0),('Q3',2,0)],'c30 c12 j2 I4')-48*n**3*(n-o))
for label,y in [('Q2','b11'),('C32','c21')]:
    h=s.factor(X[label,1,1].diff(s.Symbol(y)))
    assert not s.expand(X[label,1,1].subs({s.Symbol("b11"):0} if label=="Q2" else {s.Symbol("b11"):0,c21:c03}))
    print(label,y,h)
    assert h and not h.free_symbols-{o,n} and len(s.expand(h).as_ordered_terms())==1
F=4*(2*n-o)*(J**2+(n-o)**2)*(3*J**2+6*n**2-8*n*o+3*o**2)
G=-8*o*(2*n-o)*J*(J**2+(n-o)**2)+4*(3*n-o)*J**2-2*(20*n**3-43*n*n*o+32*n*o**2-8*o**3)
H=(A*A-1)*(A*F+G)-3*A*o+8*J
for key,f in X.items():
    assert not s.expand(f.xreplace(solutions)-(n*H/2 if key==('Q3',0,0) else 0)),key
print(len(X),'coefficients checked, only Q3[0,0] remains = nu H/2')
