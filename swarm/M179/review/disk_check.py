"""Third exporter on normalized Euler jets. No M179, X87 or M23 code.
Replay X87 with replay.py first. Check the output by substitution, no pivot search.
"""
import sys
from pathlib import Path
import json
from time import monotonic
from resource import getrusage, RUSAGE_SELF
from functools import cache
from collections import defaultdict
from flint import fmpq_mpoly_ctx, fmpq_mpoly

sys.path.insert(0,"rounds/R22/strategy/review")
from rows import Disk, parameters

start=monotonic()
def log(*args):
    print("%.2fs %d KiB"%(monotonic()-start,getrusage(RUSAGE_SELF).ru_maxrss),*args,flush=True)

# U_j=E^j L, Z_j=E^j z. Disk uses its letter L for 1/k.
order=10
jetnames=[s+str(i) for s in "UZ" for i in range(order+1)]
r=Disk("Js J d X "+" ".join(jetnames))
j,J,d,X,U,Z=r.get("Js J d X U0 Z0")
n,h,k,t=r.n,r.h,r.k,r.L
r.rules += [j*j+1,J*J+1]
r.sigma=-X
r.tau=r.g["I2"]+n*Z
r.d.update(X=n*(1+X**2+t**4+2*t**2*Z), k=n*k*k*U, L=-n*U)
for fam in "UZ":
    for i in range(order):
        r.d[fam+str(i)]=n*k*U*r.g[fam+str(i+1)]
    r.block.append(fam+str(order))
rows=r.compute(4)
log("Disk raw", {a:len(v) for a,v in rows.items()})

def signed():
    # Compute directly with a constrained derivation in R, F=Rq.
    s=Disk("A V R0 R1 R2 R3 R4 R5 F0 F1 F2 Js")
    A,V,R,F,Y=s.get("A V R0 F0 Js")
    N,H,K,T=s.n,s.h,s.k,s.L
    s.rules += [R*V-1,Y*Y+1]
    x=A+Y*T*T
    ell=(R+V*F)/2-x
    z=Y*(V*F-R)/2-T*T
    s.sigma=-x
    s.tau=s.g["I2"]+N*z
    s.d.update(k=N*K*ell,L=-N*T*ell,V=-N*V**2*s.g["R1"],
               A=N*(1+x**2+T**4+2*T*T*z+2*Y*T*T*ell),
               F0=N*s.g["F1"],F1=N*s.g["F2"])
    for i in range(5):
        s.d["R"+str(i)]=N*s.g["R"+str(i+1)]
    s.block=["R5","F2"]
    Q=s.compute(2)["Q2"]
    assert s.diff(Q,"F2")==4*N**4/3
    s.d["F1"]=s.red(-3*H**3*Q.subs({"F2":0})/4)
    out=s.compute(3)
    assert not out["Q2"]
    C=out["C32"]
    assert C.degrees()[s.idx["V"]]==3
    num=s.red(C*R**3)
    p=k*U+X
    spin=Z+t**2
    env=dict(r.g)
    env.update(A=X-j*t*t,R0=p+j*spin,F0=p*p+spin*spin)
    env["F1"]=r.red(h*r.D(env["F0"]))
    for i in range(1,6):
        env["R"+str(i)]=r.red(h*r.D(env["R"+str(i-1)]))
    assert all(e<=0 or key in env for key,e in zip(s.names,num.degrees()))
    C=r.red(num.compose(*(env.get(key,r.z) for key in s.names),ctx=r.R))
    imag=r.diff(C,"Js")
    return C-j*imag,imag
rows["C32r"],rows["C32i"]=signed()
log("Disk signed",len(rows["C32r"]),len(rows["C32i"]))

def weight(m):
    return int(m[r.idx["k"]]-m[r.idx["L"]])
weights={name:max(map(weight,v.to_dict())) for name,v in rows.items()}
log("Euler weights",weights)
env={key:r.z for key in jetnames}
env.update(U0=J*h/2,Z0=Z)
def linear(name):
    top=r.coeff(rows[name],k=weights[name],L=0)
    assert not r.sub(top,**env)
    def derivative(key):
        return r.sub(r.diff(top,key),**env)
    val=[derivative("X")]
    for fam in "UZ":
        val.append(r.red(sum(((-d)**i * derivative(fam+str(i)) for i in range(order+1)),r.z)))
    log(name,"indicial",*val)
    return val
assert linear("Q2")==[0,-J*n*(d-1)*(d-2)/3,0]
assert linear("C32r")==[0,-Z*h*(d-2)*(d*d-8*d+4)/32,-J*h**2*d*(d-2)*(d-3)/128]
assert linear("C32i")==[0,J*h**2*(d-1)*(d-2)*(d-6)/128,0]

# Plain coefficient arrays over a ring with arbitrary X_i,L_i,Z_i.
D=8
path=Path("swarm/M179/scratch")
data=json.loads((path/"review_fast_8.json").read_text())
assert weights==data["weights"]
names=["J","ni","nu"]+parameters+[fam+str(i) for fam in "XLZ" for i in range(D+1)]
ctx=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,ctx.gens()))
zero,one=ctx.constant(0),ctx.constant(1)
J0,ni,nu=g["J"],g["ni"],g["nu"]
def red(v):
    return (v%(J0**2+1))%(ni*nu-1)
def parse(s):
    return fmpq_mpoly(s,ctx)
solution={s:parse(p) for s,p in data["solved"].items()}
assert solution["L0"]==J0*ni/2
pivots=[]
for i in range(1,D+1):
    pivots.append(["Ric"+str(i),"X"+str(i)])
    if i>=3:
        pivots.append(["Q2_"+str(i),"L"+str(i)])
    if i==1 or i>=4:
        pivots.append(["realC_"+str(i),"Z"+str(i)])
assert data["pivots"]==pivots and set(solution)=={"L0"}|{s for key,s in pivots}
for v in solution.values():
    assert all(e<=0 or s not in solution for s,e in zip(names,v.degrees()))
def evaluate(v):
    return red(v.compose(*(solution.get(s,g[s]) for s in names)))
def axis(s):
    return [g[s+str(i)] if s!="L" or i else J0*ni/2 for i in range(D+1)]
x,l,z=map(axis,"XLZ")
for i in range(1,D+1):
    ric=-sum(j*l[i-j]*x[j] for j in range(1,i+1))-sum(x[j]*x[i-1-j] for j in range(i))
    ric-=int(i==1)+int(i==5)+(2*z[i-3] if i>=3 else 0)
    assert evaluate(ric)==0
log("Riccati and solved support/pivot checks",len(pivots))
jet={"X":x}
for fam,arr in (("U",l),("Z",z)):
    for i in range(order+1):
        jet[fam+str(i)]=[v*(-a)**i for a,v in enumerate(arr)]
def series(name):
    # For each Euler monomial keep k-weight and group by the jet multiset.
    # No composition with high-degree solved jets until after collecting t.
    groups=defaultdict(dict)
    for m,c in rows[name].to_dict().items():
        gap=weights[name]-weight(m)
        if gap>D:
            continue
        parts=[]
        ex=[0]*len(names)
        for key,e in zip(r.names,m):
            if not e or key in ("L","k"):
                continue
            if key in jet:
                parts.extend([key]*int(e))
            else:
                ex[names.index({"n":"nu","h":"ni"}.get(key,key))]=int(e)
        group=groups[gap,tuple(parts)]
        ex=tuple(ex)
        group[ex]=group.get(ex,0)+c
    @cache
    def coefficient(parts,i):
        if not parts:
            return one if not i else zero
        return red(sum((coefficient(parts[:-1],i-b)*v for b,v in enumerate(jet[parts[-1]][:i+1]) if v),zero))
    out=[zero]*(D+1)
    for (gap,parts),di in groups.items():
        factor=ctx.from_dict(di)
        for a in range(gap,D+1):
            out[a]+=factor*coefficient(parts,a-gap)
    coefficient.cache_clear()
    return list(map(red,out))
for name in ("Q2","C32r","C32i","C32","Q3","C42","C43","Q4"):
    raw=series(name)
    if name=="Q2":
        b11,b02,b20,p=[g[s] for s in ("b11","b02","b20","pp")]
        K=b02-2*b20-p/2
        target=(8-4*x[0]**2)*K-12*b11*x[0]+12*b20-4*l[1]**2-18*l[1]*x[0]+6*p-12*x[0]**2-1
        assert raw[0]==raw[1]==0
        assert red(-6*ni**2*raw[2])==target
    for a,v in enumerate(raw):
        value=evaluate(v)
        assert value==parse(data["rows"][name].get(str(a),"0")),(name,a)
        if name in ("Q2","C32r"):
            key=("Q2_" if name=="Q2" else "realC_")+str(a)
            assert value==parse(data["constraints"].get(key,"0"))
    log(name,"all degrees match, pre-pivot counts",list(map(len,raw)))
assert set(data["constraints"])=={"Q2_2","realC_2","realC_3"}
log("PASS all 72 entries, 20 pivots and three constraints, no residual relations used.")
