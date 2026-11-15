"""Independent audit of circular_certificate.py from saved exact equations.

Uses SymPy's polynomial remainders and inversion, not the producer's
handwritten finite-field arithmetic. Python must run through swarm/sw.
"""
import json, pickle, itertools, time
import sympy as s

z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2')
raw1=pickle.load(open('swarm/X28/runs/circular_reduced_e1.pkl','rb'))
raw2=pickle.load(open('swarm/X28/runs/circular_reduced_e2.pkl','rb'))
branch=pickle.load(open('swarm/X28/runs/circular_exact_branch.pkl','rb'))
cert=json.load(open('swarm/X28/runs/circular_certificate.json'))
F=s.Poly(branch['F'],z,domain=s.QQ)
sub=branch['sub']

def real_equation(c):
    c=s.expand(c)
    re,im=c.as_real_imag()
    # All variables are formal real symbols; avoid assumptions-dependent re().
    if c.has(s.I):
        c=s.expand(c/s.I)
    assert not c.has(s.I)
    return c

E={n:[real_equation(c) for key,c in rs.items()
      if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)]
   for n,rs in raw1['constraints']}
print('Order-two original equations:',*[s.factor(e) for e in E[2]],sep='\n',flush=True)
lowvars=[b20,b2c]
A,b=s.linear_eq_to_matrix(E[2],lowvars)
print('Order-two determinant:',s.factor(A.det()),flush=True)
print('Order-two solution:',[s.factor(c) for c in A.inv()*b],flush=True)
low_sub={b20:s.Rational(5,32),b2c:(4*z+19)/(4*(4*z-1))}
A3,rhs3=s.linear_eq_to_matrix([s.factor(e.subs(low_sub)) for e in E[3]],[b31,b33,j,I4])
print('Order-three determinant:',s.factor(A3.det()),flush=True)
assert A3.shape==(4,4)
sub3={variable:sub[variable] for variable in [b20,b2c,b31,b33,j,I4]}
A4,rhs4=s.linear_eq_to_matrix([s.factor(e.subs(sub3)) for e in E[4]],[b40,b42,b44,P2])
print('Order-four selected determinant:',s.factor(A4[list(branch['rows']),:].det()),flush=True)
for index in range(len(E[4])):
    if index in branch['rows']:continue
    final_constraint=s.factor(E[4][index].subs(sub,simultaneous=True))
    ratio=s.factor(final_constraint/F.as_expr())
    assert s.cancel(final_constraint-ratio*F.as_expr())==0
    num_ratio,den_ratio=s.fraction(ratio)
    assert s.gcd(s.Poly(num_ratio,z),F).degree()==0
    assert s.gcd(s.Poly(den_ratio,z),F).degree()==0
    print('Last equation equals F times:',ratio,flush=True)

allvars=[b20,b2c,b31,b33,j,I4,b40,b42,b44,P2]
for exceptional in [s.Rational(0),s.Rational(1,4),s.Rational(-1,2),s.Rational(1,2)]:
    pols=[s.factor(e.subs(z,exceptional)) for e in E[2]+E[3]+E[4]]
    gb=s.groebner(pols,*allvars)
    print('Exceptional without fixing b20:',exceptional,'unit ideal:',list(gb)==[1],flush=True)
    assert list(gb)==[1]

print('Rational exact branch audit starting',flush=True)
syms=[b20,b2c,b31,b33,b40,b42,b44,j,P2,I4]
qvalues={z:s.Poly(z,z,domain=s.QQ)}
denominators=[]
for symbol in syms:
    num,den=s.fraction(s.cancel(sub[symbol]))
    den=s.Poly(den,z,domain=s.QQ)
    assert s.gcd(den,F).degree()==0
    denominators.append(s.factor(den.as_expr()))
    qvalues[symbol]=(s.Poly(num,z,domain=s.QQ)*s.invert(den,F))%F
print('All branch denominators coprime to F',flush=True)

def qeval(expr):
    result=s.Poly(0,z,domain=s.QQ)
    poly=s.Poly(expr,z,*syms,domain=s.QQ)
    for mon,coefficient in poly.terms():
        term=s.Poly(coefficient,z,domain=s.QQ)
        for variable,power in zip([z]+syms,mon):
            if power:
                term=(term*(qvalues[variable]**power %F))%F
        result=(result+term)%F
    return result

base_count=0
for n,rs in raw1['constraints']:
    for key,c in rs.items():
        if key[3] not in (0,1):continue
        value=qeval(real_equation(c))
        assert value.is_zero,(n,key,value)
        base_count+=1
print('ALL base/linear residuals vanish exactly in Q[z]/F:',base_count,flush=True)

p=cert['prime']
f=s.Poly(sum(c*z**i for i,c in enumerate(cert['modulus_ascending'])),z,modulus=p)
assert f==s.Poly(F.as_expr(),z,modulus=p).monic()
def fpow(a,n):
    ans=s.Poly(1,z,modulus=p)
    while n:
        if n&1:ans=(ans*a)%f
        a=(a*a)%f;n//=2
    return ans
zz=s.Poly(z,z,modulus=p)
assert fpow(zz,p**8)==zz
assert s.gcd(fpow(zz,p**4)-zz,f).degree()==0
print('Independent degree-eight Rabin irreducibility audit PASS',flush=True)

def modq(q):
    return s.Poly.from_dict({mon:int(co.p)*pow(int(co.q),-1,p)%p for mon,co in q.terms()},z,modulus=p)%f
fpvalues={variable:modq(value) for variable,value in qvalues.items()}
for symbol in syms:
    num,den=s.fraction(s.cancel(sub[symbol]))
    direct=(s.Poly(num,z,modulus=p)*s.invert(s.Poly(den,z,modulus=p),f))%f
    assert fpvalues[symbol]==direct

def feval(expr):
    result=s.Poly(0,z,modulus=p)
    poly=s.Poly(expr,z,*syms,domain=s.QQ)
    for mon,co in poly.terms():
        term=s.Poly(int(co.p)*pow(int(co.q),-1,p)%p,z,modulus=p)
        for variable,power in zip([z]+syms,mon):
            if power:term=(term*fpow(fpvalues[variable],power))%f
        result=(result+term)%f
    return result

jacvars=[b20,b2c,b31,b33,j,I4,b40,b42,b44,P2,z]
equations=E[2]+E[3]+E[4]
assert len(equations)==len(jacvars)==11
Jac=[[feval(s.diff(eq,variable)) for variable in jacvars] for eq in equations]
jd=s.Poly(1,z,modulus=p)
for col in range(11):
    pivot=next((row for row in range(col,11) if not Jac[row][col].is_zero),None)
    assert pivot is not None,('singular branch Jacobian',col)
    if pivot!=col:
        Jac[pivot],Jac[col]=Jac[col],Jac[pivot];jd=-jd
    value=Jac[col][col];jd=(jd*value)%f
    inverse=s.invert(value,f)
    for row in range(col+1,11):
        multiplier=(Jac[row][col]*inverse)%f
        for column in range(col+1,11):
            Jac[row][column]=(Jac[row][column]-multiplier*Jac[col][column])%f
        Jac[row][col]=s.Poly(0,z,modulus=p)
assert not jd.is_zero
expected_jd=(s.Poly(-F.diff().as_expr(),z,modulus=p)*s.invert(s.Poly(5000*(4*z-1)**2,z,modulus=p),f))%f
assert jd==expected_jd
print('Full 11-by-11 base/linear Jacobian determinant:',[int(jd.nth(i))%p for i in range(8)],flush=True)
print('Jacobian equals -Fprime/[5000*(4*z-1)^2] on the branch PASS',flush=True)
print('Local analytic branch IFT nonsingularity PASS',flush=True)

matrix=[];labels=[]
for n,rs in raw2['constraints']:
    for key,c in sorted(rs.items()):
        if key[2:]!=(2,2):continue
        poly=s.Poly(real_equation(c),k2,t2)
        assert poly.total_degree()<=1
        matrix.append([feval(poly.coeff_monomial(m)) for m in (k2,t2,1)])
        labels.append([n,list(key)])
assert labels==cert['row_labels']
for row,expected in zip(matrix,cert['matrix']):
    for value,coefficients in zip(row,expected):
        assert [int(value.nth(i))%p for i in range(8)]==coefficients
print('All 18 matrix entries independently reassembled and matched',flush=True)

def det(rows,columns):
    out=s.Poly(0,z,modulus=p)
    for perm in itertools.permutations(columns):
        inversions=sum(perm[a]>perm[b] for a in range(len(perm)) for b in range(a+1,len(perm)))
        term=s.Poly((-1)**inversions,z,modulus=p)
        for r,c in zip(rows,perm):term=(term*matrix[r][c])%f
        out=(out+term)%f
    return out
d2=det(cert['coefficient_minor_rows'],[0,1]);d3=det(cert['augmented_minor_rows'],[0,1,2])
assert not d2.is_zero and not d3.is_zero
assert [int(d3.nth(i))%p for i in range(8)]==cert['augmented_minor']
print('Coefficient 2-minor:',[int(d2.nth(i))%p for i in range(8)],flush=True)
print('Augmented 3-minor:',[int(d3.nth(i))%p for i in range(8)],flush=True)
print('Independent modular coefficient/augmented minor audit PASS',flush=True)
print('Real root count by exact Sturm:',F.count_roots(-s.oo,s.oo),flush=True)
print('PASS: rational branch existence, denominator guard, irreducibility, and modular obstruction certificate.',flush=True)
