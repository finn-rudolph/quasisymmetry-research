"""S6 internal parameterization test of M141's T-constant quartic via X87.
Run from root with SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/quartic.py
"""
from swarm.X87.boozer import AxisRing, Geometry, Sources
import sympy as sy
r = AxisRing(["d","p","k","L","n","H"])
p,k,L,n,H = (r.g[s] for s in ("p","k","L","n","H"))
r.rules=[p**2+H**2/16+k**2/4,k*L-1,n*H-1]
r.nu,r.ni,r.k,r.ki,r.sigma=n,H,k,L,-4*n*p*L**2
r.tau=r.g["I2"]+H/4-n*L**2
r.derivatives.update(p=n**2-k**2/4,k=p*(k-4*n**2*L),L=-p*(L-4*n**2*L**3))
constants=dict(b11=0,c03=0,c21=0)
def run(level):
    e=Geometry(r,Sources(r,constants))
    e.first()
    for j in range(2,level+1):
        rows=e.level(j)
        if j<level:
            assert all(not f for f in rows.values())
    return rows
def terms(row):
    ans={}
    for mon,val in row.to_dict().items():
        key=(mon[1],mon[2]-mon[3])
        ans.setdefault(key,{})[(mon[0],0,0,0)+mon[4:]]=val
    return {key:r.ctx.from_dict(v) for key,v in sorted(ans.items())}
def analysis(level):
    rows=run(level)
    data=[]
    for name,f in rows.items():
        print(name,len(f))
        for key,value in terms(f).items():
            data.append(value)
    return data
q=analysis(2)


d,I=r.g["d"], r.g["I2"]
b02=-(6*n**4+r.one/2)*d-3*n**4/2+3*n**2*I**2/2-3*n*I/2+r.one/2
constants.update(b02=b02,b20=b02+d,pp=2*d-2*b02+r.one/2)
z=analysis(3)


d0=(-n**4+n**2*I**2-n*I+r.one/2)/3
assert z[0]==-3*n*(d-d0)
r.rules.insert(0,d-d0)
constants={a:r.red(b) if b else 0 for a,b in constants.items()}
z=[r.red(p1) for p1 in z if p1]
z=[p1 for p1 in z if p1]
names=["c30","c12","j2","I4"]
mat=[[r.red(v.derivative(r.idx[a])) for a in names] for v in z]
print("z matrix")
for row in mat: print(*row)
n1=sy.Symbol("n")
mat_s=sy.Matrix([[sy.sympify(str(item).replace("^","**")).subs(sy.Symbol("H"),1/n1) for item in row] for row in mat])
print("det",sy.factor(mat_s.det()))


assert sy.factor(mat_s.det())==48*n1**6
rhs=[-p1.subs({nm:0 for nm in names}) for p1 in z]
def laurent(entry):
    poly=sy.Poly(sy.cancel(entry)*n1**20,n1)
    return sum(((n**(q-20) if q>=20 else H**(20-q))*int(c.p)/int(c.q) for (q,),c in poly.terms()),r.zero)
inv=mat_s.inv().applyfunc(sy.simplify)
for i,nm in enumerate(names):
    constants[nm]=r.red(sum((laurent(inv[i,j])*rhs[j] for j in range(4)),r.zero))
for nm,val in constants.items():
    print(nm,"=",val)
assert all(not f for f in run(3).values())
print("level 4 identities PASS")
rows=run(4)
for name,f in rows.items():
    ts=terms(f)
    print(name,len(f),[(key,len(value)) for key,value in ts.items()])
    for key,value in ts.items():
        if len(value)<9: print(key,value)

assert terms(rows["C42"])[0,4]==-6*n**3/5
assert terms(rows["C43"])[1,4]==-2*n**2/5
assert terms(rows["Q4"])[0,4]==-6*n**4/5
print("level 5 obstruction PASS, free e40,...,e04 and pp2")
