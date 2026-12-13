"""S6 stationary complex slope example via X87.
Run from root with SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/isotropic.py
"""
import sympy as sy
from swarm.X87.boozer import AxisRing, Geometry, Sources
r=AxisRing(["k","L","J","n","H"])
k,L,J,n,H=(r.g[s] for s in ("k","L","J","n","H"))
r.rules=[J**2+1,k*L-1,n*H-1]
r.nu,r.ni,r.k,r.ki,r.sigma=n,H,k,L,J*(L**2-1)
I=3*n/8
r.tau=I-n*L**2
v=J*(L**2-1)
r.derivatives.update(k=n*k*v,L=-n*L*v)
assert not r.red(r.D(k*k-1)+2*J*n*(k*k-1))
b02=-(2*I**2-n**2+4*I*n-1)/4
c12=r.red((-16*I**2*n- n**3 + 12*I*n**2 + 2*n+8*I)*H/16)
profiles=dict(I2=I,b11=0,b02=b02,b20=b02+r.one/2,c03=0,c21=0,c12=c12,c30=c12+r.one/6,
       j2=-n*(2*I**2-1)/4,I4=(-8*I**2*n-4*I**3+I*n**2+n+6*I)/8,pp=2*n*I-n**2/2,
       e31=0,e13=0)
def run():
    e=Geometry(r,Sources(r,profiles))
    e.first()
    for j in (2,3):
        rows=e.level(j)
        assert all(not f for f in rows.values()),rows
    return e.level(4)
for a,f in profiles.items():
    print(a,"=",f)
out=run()
print("through level 4 PASS")
for a,f in out.items():
    print(a,"=",f)

ns,k1=sy.symbols("n k")
names=["e40","e22","e04","pp2"]
unknown=sy.symbols(" ".join(names))
rows=[]
for a,f in out.items():
    g=sy.sympify(str(f).replace("^","**")).subs({"J":1, "H":1/ns})
    rows.extend([g.expand().coeff(k1,j) for j in (0,2)])
M,b=sy.linear_eq_to_matrix(rows,unknown)
piv=M.T.rref()[1]
print("pivots",piv)
A=M.extract(piv,range(4))
print("det",sy.factor(A.det()))
ans=A.inv()*b.extract(piv,[0])
for a,c in zip(names,ans):
    print(a,"=",sy.factor(c))
print("residual",list(map(sy.factor,M*ans-b)))

test=459*ns**4-792*ns**2+8192
assert all(sy.cancel(z)==0 for z in list(M*ans-b)[:4]+[list(M*ans-b)[-1]])
assert sy.cancel(list(M*ans-b)[4]-ns**2*test/2560)==0
for nm,c in zip(names,ans):
    co=sy.Poly(sy.cancel(c),ns)
    profiles[nm]=sum((n**i*int(cf.p)/int(cf.q) for (i,),cf in co.terms()),r.zero)
out=run()
assert out=={"Q4": n**2*(459*n**4-792*n**2+8192)/2560, "C42":r.zero,"C43":r.zero}
print("direct polynomial substitution through level 5 PASS at all roots")
