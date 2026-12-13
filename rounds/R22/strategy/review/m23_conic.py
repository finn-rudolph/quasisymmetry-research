"""Read the *printed* conic coefficients and check them with M23."""
from pathlib import Path
from flint import fmpq
import sys
sys.path.insert(0,str(Path("swarm/M23").resolve()))
from engine_p import EngineP
from engine_g0 import EngineG0

class M23(EngineP):
    Tinv3=EngineG0.Tinv3
    setB=EngineG0.setB

m=M23(8)
g=m.g
P,k,L,h,n,I=[g[s] for s in "P0 k0 L nui nu I2".split()]
# Coordinate on the conic and arclength derivative.
m.sig=-4*n*P*L**2
m.b=m.red(k*m.sig)
m.tau=I+h/4-n*L**2
m.dtab={"P0":n*n-k*k/4,"k0":P*(k-4*n*n*L),"L":-P*(L-4*n*n*L**3)}
def curve(f):
    # Explicitly reduce powers of P, since it is later than k in M23's ring.
    a=list(m.ctx.gens())
    a[m.idx["P0"]]=m.one
    z=m.zero
    for j in range(f.degrees()[m.idx["P0"]]+1):
        cols={v:c for v,c in f.to_dict().items() if v[m.idx["P0"]]==j}
        if not cols: continue
        z+=m.ctx.from_dict(cols).compose(*a)*(-h*h/16-k*k/4)**(j//2)*P**(j%2)
    return m.red(z)
assert not curve(m.dphi(P**2+h*h/16+k*k/4))
assert not curve(m.dphi(m.sig)+n*(1+m.sig**2+L**4)+2*(m.tau-I)*L**2)
def rational_poly(s):
    parts=s.replace(" - "," + -").split(" + ")
    ret=m.zero
    for ss in parts:
        term=-m.one if ss.startswith("-") else m.one
        for factor in ss.lstrip("-").split("*"):
            base,_,power=factor.partition("^")
            term*=({"n":n,"H":h,"I2":I}[base] if base.isalpha() or base=="I2" else fmpq(base))**int(power or 1)
        ret+=term
    return ret
sol={}
for line in Path("rounds/R22/strategy/quartic.txt").read_text().splitlines():
    if " = " in line:
        name,s=line.split(" = ")
        if name in m.cnames: sol[name]=rational_poly(s)
assert set(sol)==set("b11 c03 c21 b02 b20 pp c30 c12 j2 I4".split())
g.update(sol)
m.iota[2]=sol["j2"]  # EngineP caches this outside g.
m.setB()
m.first_order()
for deg in (2,3,4):
    co,q=m.level(deg)
    row=[curve(v) for v in co[2:]]+[curve(q)]
    if deg<4:
        assert all(not a for a in row)
        print("level",deg+1,"identically zero")
    else:
        for f,target in zip(row,(-6*n**3/5,-2*n**2*P/5,-6*n**4/5)):
            i=m.idx["k0"]
            assert f.degrees()[i]==4
            value=m.ctx.from_dict({v:c for v,c in f.to_dict().items() if v[i]==4})
            assert value==k**4*target
            print("leading",value)
print("M23 conic, printed solution and leading obstruction PASS")

# Even a finite arclength test suffices on this family. Use k^2 * C42.
C42=curve(k*k*row[0])
ik,il=m.idx["k0"],m.idx["L"]
values=list(m.ctx.gens())
values[ik]=m.one
Z=m.zero
for mon,c in C42.to_dict().items():
    assert mon[il]==0 and mon[ik]%2==0
    Z+=m.ctx.from_dict({mon:c}).compose(*values)*(-h*h/4-4*P*P)**(mon[ik]//2)
Z=m.red(Z)
i=m.idx["P0"]
assert Z.degrees()[i]==6
assert m.ctx.from_dict({mon:c for mon,c in Z.to_dict().items() if mon[i]==6})==384*n**3*P**6/5
assert all(int(c.q)%p for c in Z.to_dict().values() for p in [13,17,29])
print("k^2*C42 as polynomial in P has degree six, leading coefficient 384*nu^3/5. PASS")
