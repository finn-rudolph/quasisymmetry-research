"""Independent coefficient extraction and small Bezout audit of torsion-only chart."""
import json
from itertools import permutations
import sympy as s

data=json.load(open('swarm/X30/runs/scope_torsion_only.json'))
sub={s.Symbol(k):s.sympify(v) for k,v in data['substitutions'].items()}
nu,z,k2,t2,x=s.symbols('nu z k2 t2 x')
base=json.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.json'))
count=0
for block in base['constraints']:
    for row in block['rows']:
        i,l,m,ep=row['key']
        if (ep,m) not in [(0,0),(1,1)]:continue
        c=s.sympify(row['coefficient'])
        if ep:c=s.diff(c,z)
        assert s.cancel(c.subs(sub,simultaneous=True))==0
        count+=1
print('all',count,'original first-order equations reconstructed and verified')

raw=json.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.json'))
rows=[]
for block in raw['constraints']:
    for row in block['rows']:
        i,l,m,ep=row['key']
        if (ep,m)!=(2,2):continue
        c=s.sympify(row['coefficient'])
        if c.has(s.I):c=s.expand(c/s.I)
        entries=[s.diff(c,k2),s.diff(c,t2),s.diff(c,z,2)/2]
        entries=[s.factor(e.subs({z:0,k2:0,t2:0}).subs(sub,simultaneous=True)) for e in entries]
        rows.append(entries)
assert all(s.cancel(a-s.sympify(b))==0 for aa,bb in zip(rows,data['quadratic_rows']) for a,b in zip(aa,bb))
print('all eighteen quadratic matrix entries independently reconstructed')

nums=[]
for choice,stored in zip([(0,1,2),(0,1,3)],data['minors']):
    mat=[rows[i] for i in choice]
    det=0
    for perm in permutations(range(3)):
        inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        det+=(-1)**inv*s.prod(mat[i][perm[i]] for i in range(3))
    det=s.factor(det)
    assert s.cancel(det-s.sympify(stored))==0
    numerator=s.Poly(s.fraction(det)[0],nu)
    assert all(ex[0]%2==0 for ex,co in numerator.terms())
    nx=sum(co*x**(ex[0]//2) for ex,co in numerator.terms())
    nums.append(s.Poly(nx,x,domain=s.ZZ))
print('two determinant expansions match; degrees',[p.degree() for p in nums])

p=101
mods=[s.Poly(f.as_expr(),x,modulus=p) for f in nums]
assert [f.degree() for f in mods]==[f.degree() for f in nums]
U,V,G=s.gcdex(*mods)
assert G.as_expr()==1
assert (U*mods[0]+V*mods[1]).as_expr()==1
arrays=lambda f:[int(c)%p for c in reversed(f.all_coeffs())]
A,B=map(arrays,mods);u,v=map(arrays,[U,V])
# Verify the certificate again by plain modular integer convolutions.
product=[0]*(max(len(A)+len(u),len(B)+len(v))-1)
for aa,bb in [(A,u),(B,v)]:
    for i,a in enumerate(aa):
        for j,b in enumerate(bb):product[i+j]=(product[i+j]+a*b)%p
assert product==[1]+[0]*(len(product)-1)
certificate={'prime':p,'A':A,'B':B,'U':u,'V':v,'integer_polynomials':[str(f.as_expr()) for f in nums],
             'degrees':[f.degree() for f in nums],'identity':'U*A+V*B=1 modulo 101'}
json.dump(certificate,open('swarm/X30/runs/scope_torsion_bezout.json','w'),indent=2)
print('modular Bezout certificate',certificate)
print('PASS: degree-preserving reduction proves Q[x] coprimality; no nonzero-nu quadratic extension')
