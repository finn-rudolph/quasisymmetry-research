"""Fixed-profile rank at X31's real level-five solution, using its certified box."""
import json
from pathlib import Path
from flint import arb, arb_mat, arb_series, ctx
import sympy as sp
from rounds.R22.strategy.review.rows import Disk

base=Path("swarm/X31/runs")
ctx.dps=90
ctx.cap=22
box=json.loads((base/"pressure_fourth_candidate_cert.json").read_text())
a,r,x=[arb(box["center"][v])+arb(0,arb(box["radius"])) for v in ("A","r","x")]
o=x.sqrt()
j,v=r*o,2*o
data=dict(n=v,h=1/v,I2=j+o*a,c03=arb(0),c21=arb(0))
d3=json.loads((base/"pressure_frequency_solutions.json").read_text())
d4=json.loads((base/"pressure_frequency_double.json").read_text())
def profile(expr):
    def poly(p):
        total=arb(0)
        for powers,c in sp.Poly(p,*sp.symbols("A J om nu")).terms():
            term=arb(int(c.p))/int(c.q)
            for power,w in zip(powers,(a,j,o,v)):
                if power: term*=w**power
            total+=term
        return total
    num,den=sp.fraction(sp.cancel(sp.sympify(expr)))
    return poly(num)/poly(den)
for group in (d3["Q2"],d3["Q3"],d4["solutions"]):
    data.update((name,profile(expr)) for name,expr in group.items())

jets=[u+str(i) for i in range(10) for u in ('P','T')]
raw=Disk("s "+" ".join(jets))
k,L,n,h,s,P,T,I=raw.get("k L n h s P0 T0 I2")
raw.sigma=s
raw.tau=I+T-n*L**2
raw.d.update(s=-n*(1+s**2-L**4)-2*L**2*T,k=k*(P+n*s),L=-L*(P+n*s))
for nm in jets:
    if nm[-1]=="9": raw.block.append(nm)
    else: raw.d[nm]=raw.g[nm[0]+str(1+int(nm[-1]))]
rows=raw.compute(4)
Q=rows["Q2"]
F=raw.D(Q)
H=raw.red(rows["C32"]-k**2*h*raw.D(F)/8)
# Phase chosen to have k=1, k'>0. Only the nominal solution is X31.
u=arb_series([0,2*o])
K=(a+(1-a)*u.cos()+(2*a-2).sqrt()*u.sin()).sqrt()
speed=K.derivative()/K
data.update(k=K,L=1/K,P0=-speed,T0=-o*(a-1/K**2),s=speed/o)
for t in jets[2:]:
    data[t]=data[t[0]+str(int(t[-1])-1)].derivative()
cache={}
def ev(f):
    result=arb_series([0])
    for m,c in f.to_dict().items():
        term=arb(int(c.p))/int(c.q)
        for name,d in zip(raw.names,m):
            if d:
                key=(name,int(d))
                if key not in cache: cache[key]=data[name]**int(d)
                term*=cache[key]
        result+=term
    return result
# A residual interval check is a diagnostic. Existence is X31's theorem.
for f in rows.values():
    f0=ev(f)
    assert f0.prec>=7 and all(0 in f0[i] for i in range(7))
names=['k','s']+jets[:6]
def part(f,z):
    return ev(raw.diff(f,z)-L**2*raw.diff(f,"L")) if z=="k" else ev(raw.diff(f,z))
def grad(f):
    return [part(f,z) for z in names]
b,c,d,e=(part(f,z) for f in (F,H) for z in ('P3','T3'))
det=b*e-c*d
assert det[0]<0
A=[grad(raw.d[z]) for z in names[:6]]
A.append([(c*w-e*y)/det for y,w in zip(grad(F),grad(H))])
A.append([(d*y-b*w)/det for y,w in zip(grad(F),grad(H))])
def advance(row):
    return [p.derivative()+sum(y*w for y,w in zip(row,col)) for p,col in zip(row,zip(*A))]
velocity=[data[z].derivative()[0] for z in names]
def evaluated(row):
    assert min(p.prec for p in row)>0
    out=[p[0] for p in row]
    assert 0 in sum(y*w for y,w in zip(velocity,out))
    return out
# Variations of the eliminated higher jets by the chain rule.
V=dict(zip(names[2:],[[arb_series([int(i==j)]) for j in range(8)] for i in range(2,8)]))
for t in jets[6:]:
    V[t]=advance(V[t[0]+str(int(t[-1])-1)])
def total(f):
    out=grad(f)
    for t in jets[6:]:
        if f.degrees()[raw.idx[t]]>0:
            factor=part(f,t)
            out=[p+factor*z for p,z in zip(out,V[t])]
    return out
def minor(stack):
    ans=arb_mat([row[1:] for row in stack]).det()
    assert ans>0 or ans<0
    return ans
print("X31 nu=2*omega, certified box, k=1 and k'>0. DQ,H pivot determinant",det[0])
J=[evaluated(grad(Q))]
g={t:total(rows[t]) for t in ("Q3","C42","C43","Q4")}
row=g["Q3"]
for _ in range(6):
    J.append(evaluated(row))
    row=advance(row)
print("L4 minor (omit k), Q2 + Q3 through derivative 5:",minor(J))
B=[J[0]]+[evaluated(z) for z in g.values()]+[evaluated(advance(g[y])) for y in ("Q3","C42")]
print("L5 minor (omit k), Q2 + Q3,C42,C43,Q4 + first derivatives of Q3,C42:",minor(B))
