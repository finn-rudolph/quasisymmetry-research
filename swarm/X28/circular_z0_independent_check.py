"""Independent exact polynomial/gcd audit of the z=0 exclusion."""
import pickle,sympy as s
nu,x=s.symbols('nu x')
d=pickle.load(open('swarm/X28/runs/audit_z0_extra.pkl','rb'))
num1=s.fraction(d['first']['det'])[0];num2=s.fraction(d['det'])[0]
def evenpoly(p):
    pp=s.Poly(p,nu)
    assert all(mon[0]%2==0 for mon,c in pp.terms())
    return s.Poly(sum(c*x**(mon[0]//2) for mon,c in pp.terms()),x)
f,g=evenpoly(num1),evenpoly(num2)
assert f.degree()==14 and g.degree()==15
# Independently evaluate determinants using permutations, not Matrix.det.
for matrix,expected in [(d['first']['matrix'],d['first']['det']),(d['matrix'],d['det'])]:
    a,b,c=[list(matrix.row(i)) for i in range(3)]
    expr=a[0]*b[1]*c[2]+a[1]*b[2]*c[0]+a[2]*b[0]*c[1]-a[0]*b[2]*c[1]-a[1]*b[0]*c[2]-a[2]*b[1]*c[0]
    assert s.cancel(expr-expected)==0
print('Two augmented minors independently expanded and matched exactly.')
A=s.Poly(2*x*x+14*x-3,x);B=s.Poly(x**3-14*x*x-10*x+6,x)
assert s.gcd(A,B).degree()==0
print('Pressure denominator A and incompatibility B are coprime over Q[x].')
prime=next(p for p in s.primerange(101,300) if int(f.LC())%p and int(g.LC())%p and s.gcd(s.Poly(f.as_expr(),x,modulus=p),s.Poly(g.as_expr(),x,modulus=p)).degree()==0)
print('Independent modular gcd certificate prime:',prime)
print('Reduced polynomial degrees:',f.degree(),g.degree(),'leading coefficients mod p:',int(f.LC())%prime,int(g.LC())%prime)
print('gcd mod p = 1; unchanged leading degrees imply gcd over Q is 1.')
assert s.gcd(f,g).degree()==0
print('Exact Q[x] gcd also 1. PASS.')
