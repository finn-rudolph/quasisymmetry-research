"""Q5 verification of E, also compares unforced residuals with M23."""
import sys
from pathlib import Path
from rows import Disk

jets=[u+str(i) for u in ('P','T') for i in range(7)]
def contact(forced):
    R=Disk("s A B C Y "+" ".join(jets))
    k,L,n,h,x,y=R.k,R.L,R.n,R.h,R.x,R.y
    s,P,T,I,A,B,C,Y=R.get("s P0 T0 I2 A B C Y")
    R.sigma=s
    R.tau=I+T-n*L**2
    R.d.update(s=-n*(1+s**2-L**4)-2*L**2*T,k=k*(P+n*s),L=-L*(P+n*s))
    for nm in jets:
        if nm[-1]=="6": R.block.append(nm)
        else: R.d[nm]=R.g[nm[0]+str(1+int(nm[-1]))]
    if forced:
        R.p.update(j2=0,j4=0)
        R.osc={1:A*x+B*y,2:C*(x*x-y*y)+2*Y*x*y}
        R.d.update(A=-n*B,B=n*A,C=-2*n*Y,Y=2*n*C)
    rows=R.compute(3)
    q,c=rows["Q2"],rows["C32"]
    dq=R.D(q)
    H=R.red(c-k*k*h*R.D(dq)/8)
    for poly,order,want in ((q,2,[8*P/3,8*T/3]),(dq,3,[8*P/3,8*T/3]),
                     (H,3,[T-k*k*s*P/3,-P-k*k*s*T/3])):
        for u in ("P","T"):
            assert R.diff(poly,u+str(order))==want["PT".index(u)]
        assert all(poly.degrees()[R.idx[nm]]<=0 for nm in jets if int(nm[-1])>order)
    assert R.red(R.diff(dq,"P3")*R.diff(H,"T3")-R.diff(dq,"T3")*R.diff(H,"P3"))==-8*(P*P+T*T)/3
    print("forced" if forced else "particular", "Q2,DQ2,H triage", len(q),len(dq),len(H),
          "and determinant PASS")
    base={j:0 for j in jets}
    base.update(s=0,k=1,L=1)
    if not forced:
        assert [R.diff(q,j).subs(base) for j in ("P1","T1","P2","T2")]==[R.one*2/3,0,0,0]
        assert [R.diff(H,j).subs(base) for j in ("P2","T2","P3","T3")]==[0,-R.one/4,0,0]
        print("stationary point linear parts PASS")
    return R,rows
r,part=contact(False)
f,forced=contact(True)
P,n,A,B,Y=f.get("P0 n A B Y")
assert (forced["Q2"]-part["Q2"])==2*(P*A+n*B)/3
assert forced["C32"].subs({"A":0,"B":0})-part["C32"].subs({"j2":0})==-Y/2
print("first and second homogeneous differences PASS")

# M23 as a third source. Change k' variable to k(P+n*s), leaving profiles free.
sys.path.insert(0,str(Path("swarm/M23").resolve()))
from engine_p import EngineP
old=EngineP(6)
old.setB()
old.first_order()
def change(p):
    values=dict(r.g,k0=r.k,k1=r.k*(P+n*r.g["s"]),nu=r.n,nui=r.h)
    out=r.z
    for m,a in p.to_dict().items():
        val=r.R.constant(a)
        for name,i in zip(old.names,m):
            if i: val*=values[name]**i
        out+=val
    return r.red(out)
for m in (2,3):
    co,q=old.level(m)
    assert part["Q"+str(m)]==change(q)
    if m==3: assert part["C32"]==change(co[2])
print("Q2 C32 Q3 equal M23 after change of variables, all coefficients PASS")


# Adapt the M23 source BEFORE forming the binormal unknowns. Quartic
# strength symbols not used in these degrees stand in for A,B,C,Y.
o=EngineP(6)
o.setB()
o.first_order()
a,b,c,y=[o.g[v] for v in ("e40","e31","e22","e13")]
o.dtab.update(e40=-o.nu*b,e31=o.nu*a,e22=-2*o.nu*y,e13=2*o.nu*c)
extra1=a*o.u+b*o.v
extra2=c*(o.u**2-o.v**2)+2*y*o.u*o.v
o.bS[1]+=extra1
o.bS[2]+=extra2+extra1*o.S[1]
for m in (2,3):
    co,q=o.level(m)
    def lift(poly):
        return r.sub(change(poly),e40=A,e31=B,e22=r.g["C"],e13=Y,j2=r.z,j4=r.z)
    assert forced["Q"+str(m)]==lift(q)
    if m==3: assert forced["C32"]==lift(co[2])
print("forced Q2 C32 Q3 equal M23 with modified beta source, all coefficients PASS")
