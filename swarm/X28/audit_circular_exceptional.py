"""Independent exact audit of P=2, z=nu=1/4 exceptional specialization."""
import pickle
import sympy as s

z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
first=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'))
second=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n3.pkl','rb'))
claimed=pickle.load(open('swarm/X28/runs/circular_exceptional_seed.pkl','rb'))
special={z:s.Rational(1,4),nu:s.Rational(1,4),P:s.Integer(2)}
sub=claimed['sub'];F=s.Poly(claimed['F'],b2c,domain=s.QQ)

def real(c):
    c=s.expand(c/s.I if c.has(s.I) else c)
    assert not c.has(s.I)
    return c

E={n:[s.factor(real(c).subs(special)) for key,c in rs.items()
      if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)]
   for n,rs in first['constraints']}
print('Original specialized order-two equations:',[s.factor(e) for e in E[2]],flush=True)
sol2=s.solve(E[2],[b20,b2c],dict=True)
assert sol2==[{b20:-s.Rational(505,32)}]
A3,r3=s.linear_eq_to_matrix([s.factor(e.subs(b20,sub[b20])) for e in E[3]],[b31,b33,j,I4])
assert A3.det()!=0
print('Order-three determinant:',s.factor(A3.det()),flush=True)
mid={v:sub[v] for v in (b20,b31,b33,j,I4)}
A4,r4=s.linear_eq_to_matrix([s.factor(e.subs(mid,simultaneous=True)) for e in E[4]],[b40,b42,b44,P2])
assert A4[:4,:].det()==-s.Rational(1152,125)
print('Order-four selected determinant:',A4[:4,:].det(),flush=True)
basecount=0
for n,rs in first['constraints']:
    for key,c in rs.items():
        if key[3] not in (0,1):continue
        value=s.cancel(real(c).subs(special).subs(sub,simultaneous=True))
        num,den=s.fraction(value)
        assert s.rem(s.Poly(num,b2c),F).is_zero
        assert s.gcd(s.Poly(den,b2c),F).degree()==0
        basecount+=1
print('All base and linear rational residuals checked:',basecount,flush=True)
rows=[];labels=[]
for n,rs in second['constraints']:
    for key,c in sorted(rs.items()):
        if key[2:]!=(2,2):continue
        value=s.cancel(real(c).subs(special).subs(sub,simultaneous=True))
        poly=s.Poly(value,k2,t2)
        assert poly.total_degree()<=1
        rows.append([s.rem(s.Poly(poly.coeff_monomial(v),b2c),F).as_expr() for v in (k2,t2,1)])
        labels.append((n,key))
M=s.Matrix(rows)
assert M==claimed['matrix']
assert labels==claimed['rows']
remainder=s.rem(s.Poly(M.det(),b2c),F).as_expr()
assert s.factor(remainder-claimed['det_remainder'])==0
N=s.Poly(31984524672*b2c**2+193943185512*b2c-1668853623661,b2c,domain=s.QQ)
assert s.expand(remainder-N.as_expr()/8388608)==0
assert s.gcd(F,N).degree()==0
fc=F.all_coeffs();nc=N.all_coeffs()
syl=s.Matrix([fc+[0],[0]+fc,nc+[0,0],[0]+nc+[0],[0,0]+nc])
res=syl.det()
assert res==56705555436443496402870818870372122640592666624
print('Independent Sylvester resultant:',res,flush=True)
print('Augmented minor remainder:',s.factor(remainder),flush=True)
disc=-s.resultant(F.as_expr(),F.diff().as_expr(),b2c)/F.LC()
assert disc==-124375976479765319122944
assert F.count_roots(-s.oo,s.oo)==1
print('Cubic discriminant:',disc,'exact real-root count: 1',flush=True)
print('PASS: specialized exact branch, all nine matrix entries, determinant, gcd, and resultant.',flush=True)
