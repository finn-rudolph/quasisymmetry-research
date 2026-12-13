"""Maximal minors and exact rank condition for the sixth-degree
coefficient response in (T3). The columns are a2,...,a7,c."""
import sympy as sy

A,B,C,a,b,c=sy.symbols('A B C a b c')
v=(A,2*B,C)
w=(a,2*b,c)
def row(l,deriv=False):
    P=-sy.Rational(1,5) if (l%2==0 and not deriv) else 0
    return [0]*(l-2)+list(w if deriv else v)+[0]*(5-l)+[P]
M=sy.Matrix([row(l,d) for d in [False,True] for l in range(2,6)])
syl=(A*c+C*a-2*B*b)**2-4*(A*C-B**2)*(a*c-b**2)
N=M[[0,1,4,5],:4]
assert sy.expand(N.det()-syl)==0
P=M[[0,1,4,5,2,3],:6]
assert sy.expand(P.det()-C**2*syl)==0
print("six-column pivot C^2 times homogeneous Sylvester",flush=True)
for j,g in enumerate([a+c,2*b]):
    combination=sum((w[t]*M[j+t,:]-v[t]*M[j+t+4,:] for t in range(3)),sy.zeros(1,7))
    assert combination==sy.Matrix([[0]*6+[-g/5]])
    print("commuting obstruction",j+2,combination[0,6],flush=True)
# Every seven-row minor vanishes under both displayed obstructions.
# The two minors with one of the last two derivative rows omitted
# recover these obstructions successively using C>0.
values=[]
for k in range(8):
    det=sy.factor(M[[j for j in range(8) if j!=k],:].det(method='domain-ge'))
    assert sy.expand(det.subs({b:0,c:-a}))==0
    values.append(sy.factor(det/syl))
    assert sy.denom(values[-1]).is_number
print('maximal minors divided by Sylvester')
for j,z in enumerate(values):print('omit',j,z)
assert sy.expand(values[-1]-(a+c)*C/5)==0
assert sy.expand(values[-2].subs(c,-a)-2*b*C/5)==0
print("SIXTH_DEGREE_RANK_PASS")
