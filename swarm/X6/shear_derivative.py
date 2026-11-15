"""Exact third data for shear=0 and directional derivative of shear=0."""
import sympy as s,json
x,y,z=s.symbols('x y z');S,Z=s.symbols('S Z');u,v=s.symbols('f3 g2');X=(x,y,z)
f2=-s.Rational(289,832);g1=s.Rational(3,52)
ph=[S+f2*S*S+u*S**3,1+g1*S+v*S*S]
for j in range(2):ph.append(s.expand((-4*(1+S)*s.diff(ph[j],S,2)-(3+S)*ph[j]-(2+S if j==0 else 0))/((j+1)*(j+2))))
phi=s.expand(sum(sum(cc*S**i for (i,),cc in s.Poly(q,S).terms() if i+j<=3)*Z**j for j,q in enumerate(ph)))
def tr(q):return s.expand(sum(cc*x**m[0]*y**m[1]*z**m[2] for m,cc in s.Poly(s.expand(q),*X).terms() if sum(m)<=2))
rho=(1+x)**2+y*y;psi=tr(phi.subs({S:rho-1,Z:z}));F=tr(2+psi/2+7*psi**2/16)
pss=tr(s.diff(phi,S).subs({S:rho-1,Z:z}));psz=tr(s.diff(phi,Z).subs({S:rho-1,Z:z}))
B=s.Matrix([tr(v*(1-2*x+3*x*x-y*y)) for v in [tr(-psz*(1+x)-F*y),tr(-psz*y+F*(1+x)),tr(2*rho*pss)]])
zero=dict.fromkeys(X,0);B0=B.subs(zero);D1=B.jacobian(X).subs(zero);beta=(B0.T*B0)[0]
Pi=s.eye(3)-B0*B0.T/beta;SS=(D1+D1.T)/2;TT=Pi*SS*Pi-s.trace(Pi*D1)*Pi/2
assert TT==s.zeros(3)
V=D1*B0;betad=2*(B0.T*V)[0];Pd=-(V*B0.T+B0*V.T)/beta+B0*B0.T*betad/beta**2
Dd=sum([B.jacobian(X).diff(X[k]).subs(zero)*B0[k] for k in range(3)],s.zeros(3));Sd=(Dd+Dd.T)/2
Td=s.simplify(Pd*SS*Pi+Pi*Sd*Pi+Pi*SS*Pd-(s.trace(Pd*D1+Pi*Dd)*Pi+s.trace(Pi*D1)*Pd)/2)
H=s.Matrix([[2,2,-1],[2,-1,2],[-1,2,2]])/3
small=H.T*Td*H
sol=s.solve([small[0,0],small[0,1]],(u,v),dict=True);assert len(sol)==1
print('shear derivative zero data',sol,flush=True)
assert Td.subs(sol[0])==s.zeros(3)
for name,val in [('f3',sol[0][u]),('g2',sol[0][v])]:
    print(name,'mod19',int(s.numer(val))%19*pow(int(s.denom(val))%19,-1,19)%19,flush=True)
with open('swarm/X6/runs/shear_derivative.json','w') as f:json.dump(dict(f2=str(f2),g1=str(g1),f3=str(sol[0][u]),g2=str(sol[0][v])),f,indent=2)
