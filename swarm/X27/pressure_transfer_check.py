"""Exact symbolic symmetry-line MHS first-transfer check (small, no files outside X27).

Run only as: swarm/sw run X27 swarm/X27/pressure_transfer_check.py
The proof in pressure_analysis.md is all-level; this independently checks
the coupling formula on complete invariant symbol bases at n=5,6.
"""
import sympy as s

x,y,z=s.symbols('x y z', real=True)
alpha,delta,d,c1,r,qy=s.symbols('alpha delta d c1 r qy', real=True)
c=s.Rational(3,4)
rho=s.Rational(5,4)
beta=delta+1
gamma=alpha-c-d
u0=s.Matrix([0,-1,c])
A=s.Matrix([[0,alpha,beta],[gamma,0,0],[delta,0,0]])
U=s.Matrix([[0,c*alpha+qy,c*beta-alpha],
            [c*gamma-r+delta,0,0], [c1+gamma-c*delta,0,0]])
p2=(r*x*x+qy*y*y-2*alpha*y*z-beta*z*z)/2
coords=(x,y,z)
X=s.Matrix(coords)
grad=lambda f:s.Matrix([s.diff(f,a) for a in coords])
lap=lambda f:sum(s.diff(f,a,2) for a in coords)
adv=lambda v,f:v.dot(grad(f))
contract=lambda M,N:sum(M[i,j]*N[i,j] for i in range(3) for j in range(3))
t=s.expand((c*(alpha+gamma)+qy-r+delta+(c1-d)/c)/2)
H=s.Matrix([[0,t,0],[t,0,0],[0,0,0]])
assert s.simplify((U+U.T)/2-(c1-d)/c*(u0*s.Matrix([[1,0,0]])+s.Matrix([1,0,0])*u0.T)/2-H)==s.zeros(3)
for n in (5,6):
    zb=s.expand((x+s.I*y)**n)
    zu=s.expand((s.I*rho*x+c*y+z)**n)
    hB=s.im(zb).expand(complex=True)
    hu=(s.re(zu) if n%2 else s.im(zu)).expand(complex=True)
    qu=(s.re(-s.I*rho*zu) if n%2 else s.im(-s.I*rho*zu)).expand(complex=True)
    bases=[('hB',hB,-z*s.diff(hB,x),0,0), ('hu',hu,qu,0,0)]
    bases += [('psi'+str(j),0,x**(n-j)*y**j,0,0) for j in range(0,n+1,2)]
    bases += [('C',0,0,1,0),('D',0,0,0,1)]
    for name,h,pp,gc,dd in bases:
        h,pp=s.sympify(h),s.sympify(pp)
        b=grad(h)+s.Matrix([0,-dd*x**(n-1)/s.Integer(n-1),0])
        assert s.expand(s.diff(pp,z)+b[0])==0
        v=s.Matrix([c*b[0]+s.diff(pp,y),c*b[1]-s.diff(pp,x)+b[2],
                    b[1]-c*b[2]+gc*x**(n-1)])
        e=v+d*b+dd*(x**(n-2)*A*X+(n-2)*x**(n-3)*p2*s.Matrix([0,0,1]))
        rr=2*delta*v[0]+2*adv(u0,(A*X).dot(b))+2*adv(U*X,b[2])
        actual=s.expand(lap(rr)+2*adv(u0,s.diff(e[1],x)-s.diff(e[0],y)))
        expected=s.expand(2*beta*s.diff(lap(pp),y)+4*adv(u0,contract(A,s.hessian(h,coords)))
                          +4*contract(H,s.hessian(s.diff(h,z),coords)))
        assert s.expand(actual-expected)==0,(n,name)
        assert s.expand(actual.subs({y:-y,z:-z})+actual)==0,(n,name,'parity')
    print('n=%d: all %d invariant symbol columns agree exactly; outputs odd' %(n,len(bases)),flush=True)
print('PASS: invariant low-jet strain and full first transfer, exact over Q in six free low-jet parameters')
