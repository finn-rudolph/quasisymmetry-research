"""Independent symbolic audit, starting with the X155 referee's Gram-matrix solve."""
import runpy
import sympy as sp

# This source starts with the metric, volume, strain and commutator, no lane rows.
g0 = runpy.run_path('swarm/X155/review/frame.py')
def take(names):
    return (g0[key] for key in names.split())
y,d,u,e,s,w,h,r,D,l,rho = take('y d u e s w h r D l rho')
J,H,A,Ip,pu,m,scale,om,t,b = take('J H A Ip pu m scale om t b')
P,X,equal,s0,row,state = take('P X equal s0 row state')

# Unshifted derivative, then Pe as its own state for transverse transport.
S,pe = sp.symbols('S pe')
def raw(a):
    return sp.expand(a.subs(s,S-(s0-s)))
eqs = [X(y),X(d),X(e),P(X(e))+scale*pe+m*D*e,P(e),P(u),P(s0)]
eqs[3] = sp.expand(eqs[3] + X(e).diff(e)*(pe-P(e)))
eqs = list(map(raw,eqs))
for name,expr in zip(['Xy','Xd','Xe','XPe','Pe','Pu','Ps0'],eqs):
    coeff = [expr.diff(v) for v in [y,d,u,e,h,S,pe]]
    equal(expr-sum(v*c for v,c in zip([y,d,u,e,h,S,pe],coeff)))
    print(name,'(y,d,u,e,h,s0,Pe)',[sp.degree(c,D) if c!=0 else '-' for c in coeff])
assert all(expr.diff(S)==0 for expr in eqs[:4])
assert all(expr.diff(h)==0 for expr in eqs[1:4])
equal(eqs[4].diff(h),H)
equal(eqs[4].diff(S),A*H)
equal(eqs[4].diff(u,D),J)
equal(eqs[5].diff(u),pu)
equal(eqs[6].diff(h),Ip*D+2*om*t/b)
equal(eqs[6].diff(S),pu)
for a0,v0 in zip([P(v) for v in state]+[row], [(0,0)]*5+[(pu,Ip*D),(0,0),(0,0),(H,0)]):
    equal(a0.diff(w),v0[0])
    equal(a0.diff(r),v0[1])
print('Gram-matrix prolongations agree, including exact w,r columns')

# Start from the original slow block in the order s,w,h,r. Absorb I' and
# the output J by differentiation in I and observation s+F w.
x=sp.Symbol('I')
F,p,mu,beta=[sp.Function(name)(x) for name in ('F','p','mu','beta')]
slow=sp.Matrix([[p-F*(beta+mu),0,1,0],[beta,p,0,1],[0,0,0,0],[0,0,-mu,0]])
obs=[sp.Matrix([[1,F,0,0]])]
for _ in range(3):
    obs.append(obs[-1].diff(x)+obs[-1]*slow)
det=sp.expand(sp.Matrix.vstack(*obs).det(method='berkowitz'))
G=F.diff(x)+mu*F**2
a=p+F*(mu-beta)
Q=2*a.diff(x)+a**2-4*F*mu*a
expected=3*G.diff(x)**2-2*G*G.diff(x,2)+4*F*mu*G*G.diff(x)-Q*G**2-4*mu*G**3
equal(det,-expected)
print('original slow determinant = -d, with q = 2a\' + a^2 - 4F mu a')
# Expansion in total F-jet degree, also leading terms of the residual after two pivots.
eps=sp.Symbol('eps')
def scaleF(expr):
    return sp.expand(expr.subs(F,eps*F).doit())
equal(scaleF(det).coeff(eps,2),-3*F.diff(x,2)**2+2*F.diff(x)*F.diff(x,3)+(2*p.diff(x)+p**2)*F.diff(x)**2)
print('slow order-two term agrees with A1 after column permutation')
print('PASS')
