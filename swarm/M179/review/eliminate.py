"""Exact reduction of the X87 replay with native FLINT. No M179 code.
Run replay.py first. Work in the Laurent ring in nu with J^2=-1."""
from pathlib import Path
from time import monotonic
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq as q
import json

start = monotonic()
base = Path("swarm/M179")
data = json.loads((base/"scratch/review_fast_8.json").read_text())
sys7 = json.loads((base/"system.json").read_text())
names = ["w"]+data["names"]
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
w,X,Z,L,M,J,n,h,K,b,p,c = [g[s] for s in "w X0 Z0 L1 L2 J nu ni K b11 pp c12".split()]
zero = ctx.constant(0)
def parse(s):
    return fmpq_mpoly(s, ctx)

def red(a):
    return (a % (J**2+1)) % (n*h-1)

def sub(a,**kw):
    return red(a.compose(*(kw.get(s,g[s]) for s in names)))

def d(a,s):
    return a.derivative(names.index(s))

def lin(a,s,expected):
    assert d(a,s)==expected, (s,d(a,s))
    return a-g[s]*expected

def half(a):
    return red(a) % (2*X**2+1)

def coord(s):
    return sub(parse(s),b02=K+2*g["b20"]+p/2,c21=w+g["c03"])

R = {(a,j):coord(r.get(str(j),"0")) for a,r in data["rows"].items() for j in range(9)}
assert {k:coord(v) for k,v in data["constraints"].items()} == {
    "Q2_2":R["Q2",2],"realC_2":R["C32r",2],"realC_3":R["C32r",3]}
A = red(lin(R["Q2",2],"b20",-2*n**2)*h**2/2)
assert A==parse(sys7["E1_b20"])
B = red(lin(sub(R["C32r",2],b20=A),"c30",-3*J*h**2/16)*(-16*J*n**2/3))
assert B==parse(sys7["E2_c30"])
print("E1,E2 match system.json, terms",len(A),len(B))
r = {key:sub(sub(v,b20=A),c30=B) for key,v in R.items()}
assert not any(v for (name,j),v in R.items() if j<2)
assert not any(v for (name,j),v in r.items() if j<=2)
F = r["C32r",3]
a = 3*h*(X**2+1)/8
f = lin(F,"w",a)
print("realC_3 after E1,E2 has w pivot",a)
# Verify divisibility explicitly without localizing at 1+X^2.
def divide_F(v,eq=F):
    result=zero
    while (m:=int(v.degrees()[0]))>0:
        top=v
        for i in range(1,m+1):
            top=d(top,"w")/i
        coeff,rem=divmod(red(top*8*n/3),X**2+1)
        assert not rem, rem
        term=coeff*w**(m-1)
        result+=term
        v=red(v-term*eq)
    assert not v, v
    return result
for (name,j),v in sorted(r.items(),key=lambda kv:kv[0][::-1]):
    if j<=6 or (j==7 and name in ("C32","C32r","C32i","Q2")):
        if not v:
            continue
        if (name,j)==("C43",6):
            print("C43[6] after E1,E2 =",v)
            assert v==n*L/2
            continue
        print(name,j,"multiple of realC_3 before L1=0, quotient",divide_F(v))
print("All other rows through six vanish. No w or L1 localization.")
r = {key:sub(v,L1=zero) for key,v in r.items()}
Eq = r["C32r",3]
f = sub(f,L1=zero)
assert a==parse(sys7["E4_realC3_at_L1_0"]["coefficient_of_w"])
assert f==parse(sys7["E4_realC3_at_L1_0"]["rest"])
O = r["C42",7]
om = red(a*O-d(O,"w")*Eq)
assert d(om,"w")==0 and om==parse(sys7["E5_Omega7_times_aw"])
for name,mult,rest in [("Q3",-20*n/3,zero),("Q4",-4*J*X,zero),
                       ("C43",8*J*n/9,-J*n**2*(1+2*X**2)/5)]:
    diff=red(r[name,7]-mult*O-rest)
    print(name,"[7] -",mult,"* C42[7] - (",rest,") = realC_3 times",divide_F(diff,Eq))
for s in (1,-1):
    eq = sub(Eq,X0=s*J)
    z = red(lin(eq,"Z0",s*J*n/4)*4*s*J*h)
    gp = [sub(r[name,7],X0=s*J) for name in ("C42","C43")]
    degrees = [int(v.degrees()[names.index("Z0")]) for v in gp]
    guard = [sub(v,Z0=z) for v in gp]
    print("X=sJ, s =",s,"Z pivot",d(eq,"Z0"),"Z degrees C42,C43",degrees)
    assert red(guard[1]-8*J*n*guard[0]/9)==J*n**2/5
    scale=s*J*n/4
    assert red(guard[1]*scale**degrees[1]+2*s*n**2*guard[0]*scale**degrees[0]/9)==-s*n**3/20
    assert red(guard[1]+2*s*n**2*guard[0]/9)!=-s*n**3/20
    print("raw combination with 8J nu/9 gives J nu^2/5. Lane guard identity holds only after scaling.")
at = sys7["at_X0sq_minus_half"]
for s,v in [("b20",sub(A,L1=zero)),("Omega7",om),("E4_rest",f),("E4_coefficient_of_w",a)]:
    assert half(v)==parse(at[s])
W = half(-f*n*16/3)
print("E5 after multiplying by aw at X^2=-1/2:",half(om))
C = -lin(half(om),"c12",ctx.constant(q(9,640)))*640/9
print("unit c12 pivot, solution",C)
print("Z0 pivot",d(half(om),"Z0"))
def finish(v):
    return half(sub(half(sub(half(v),w=W)),c12=C))
out = {}
for (name,j),v in r.items():
    u=finish(v)
    if j<8:
        assert not u, (name,j,u)
    else:
        print(name,8,"terms",len(u),"L2 coefficient",d(u,"L2"))
        if u:
            out[name]=u
P=out["C42"]
print("reduced C42[8] =",P)
for name,mult in {"C42":1,"C43":4*J*n/3,"Q3":-20*n,"Q4":-3*J*X}.items():
    assert not half(out[name]-mult*P)
assert len(out)==4
assert d(P,"I4")==-h*J*X/10
Msol=half(8*X*h*lin(P,"L2",n*X/4))
assert not half(sub(P,L2=Msol))
print("exact C42[8] multipliers 1, 4J nu/3, -20nu, -3J X. No extra guard.")
AA=half(sub(A,L1=zero))
BB=half(sub(B,L1=zero))
WW=half(sub(W,c12=C))
complex_solutions=dict(L1=zero,b20=AA,c12=C,w=WW,c30=half(sub(BB,w=WW,c12=C)),L2=Msol)
# Z0 is fixed even for specified profiles on the zero locus of the E5 slope.
comb=C+6*complex_solutions["c30"]
assert d(comb,"Z0")==7*n**2/4
print("c12 + 6 c30 =",comb)
# All profiles real. X is purely imaginary. First b11=0. The displayed
# combination then forces Z0 real, and w lies in X times the reals.
assert d(AA,"X0")==b
assert not d(sub(comb,b11=zero),"X0") and not d(comb,"J")
T=d(sub(WW,b11=zero),"X0")
assert sub(WW,b11=zero)==X*T and not d(T,"J") and not d(T,"X0")
print("real profile tests: b11=0, Z0 real, w=0.")
shear=red(lin(T,"j2",-32*h/3)*3*n/32)
real_solutions={key:half(sub(v,b11=zero,j2=shear)) for key,v in complex_solutions.items()}
real_solutions.update(b11=zero,j2=shear)
assert not real_solutions["w"]
for key,v in real_solutions.items():
    assert not d(v,"X0")
    if key!="L2":
        assert not d(v,"J")
    else:
        assert not v.subs({"J":0})
print("real profiles, j2 =",shear)
print("real profiles, L2 =",real_solutions["L2"])
# Verify the two parametrizations by direct substitution in all rows.
export={}
for label,solution in (("complex",complex_solutions),("real_profiles",real_solutions)):
    for key,v in R.items():
        assert not half(sub(v,**solution)),(key,label)
    print("72 original entries vanish on",label,"parametrization")
    export[label]={key:str(v) for key,v in solution.items()}
export["conventions"]={"relations":["J^2 = -1","2*X0^2 = -1","ni*nu = 1","L0 = J*ni/2"],
    "coordinates":["b02 = K + 2*b20 + pp/2","c21 = w + c03"],
    "free_complex":"K b11 c03 j2 I2 pp nu I4 pp2 e40 e31 e22 e13 e04 j4 Z0 Z2 Z3",
    "free_real_profiles":"K c03 I2 pp nu I4 pp2 e40 e31 e22 e13 e04 j4 Z0 real, Z2 Z3 complex",
    "scope":"Fast pole, physical levels through 5, normalized degrees 0 to 8 only. Substitute simultaneously after jet pivots."}
Path(__file__).with_name("through8.json").write_text(json.dumps(export,sort_keys=True,indent=2)+"\n")
print(f"elapsed {monotonic()-start:.2f}s")
