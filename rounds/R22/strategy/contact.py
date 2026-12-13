"""S6 pressure contact. Exact algebra with X87 E1-E5; internally checked.
From root: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/contact.py
"""
from swarm.X87.boozer import AxisRing, Geometry, Sources

jet = [nm+str(j) for j in range(6) for nm in ("P","T")]
r = AxisRing(["L","ni","k","nu","S"]+jet+["hA","hB","hC","hD"])
g = r.g
L,ni,k,n,S,P,T = (g[s] for s in ["L","ni","k","nu","S","P0","T0"])
r.rules = [L*k-1,ni*n-1]
r.k,r.ki,r.nu,r.ni,r.sigma = k,L,n,ni,S
r.tau = g["I2"]+T-n*L**2
r.derivatives.update(k=k*(P+n*S),L=-L*(P+n*S),S=-n*(1+S**2-L**4)-2*T*L**2)
for name in ("P","T"):
    r.last_jets.append(name+"5")
    for j in range(5):
        r.derivatives[name+str(j)] = g[name+str(j+1)]
e=Geometry(r,Sources(r))
e.first()
q=e.level(2)["Q2"]
c=e.level(3)["C32"]
Dq=r.D(q)
def coeff(p,s):
    return p.derivative(r.idx[s])
def axis(p):
    return r.red(p.subs({nm:(1 if nm in ("k","L") else 0) for nm in ["k","L","S"]+jet}))

# Use the C32 combination below, not the raw row, which has fourth derivatives.
J=r.red(c-k*k*ni*r.D(Dq)/8)
def row(p,rank):
    assert all(p.degrees()[r.idx[nm]] <= 0 for nm in jet[2*rank+2:])
    out=[coeff(p,nm+str(rank)) for nm in ("P","T")]
    assert all(d.degrees()[r.idx[nm]]<=0 for nm in jet[2*rank:] for d in out)
    return out
assert row(q,2)==[8*P/3,8*T/3]
assert row(Dq,3)==[8*P/3,8*T/3]
assert row(J,3)==[T-k**2*S*P/3,-P-k**2*S*T/3]
det=r.red(coeff(Dq,"P3")*coeff(J,"T3")-coeff(Dq,"T3")*coeff(J,"P3"))
assert det==-8*(P**2+T**2)/3
print("coefficients Q2, D Q2, reduced C32")
for p,d in [(q,2),(Dq,3),(J,3)]:
    print("terms",len(p),"top",*(str(x) for x in row(p,d)))
print("determinant",det)
assert [axis(coeff(q,s)) for s in jet[2:6]] == [2*r.one/3,r.zero,r.zero,r.zero]
assert [axis(coeff(J,s)) for s in jet[4:8]] == [r.zero,-r.one/4,r.zero,r.zero]
print("at k=1, S=P=T=0 and zero derivatives")
print("Q2 linear P1 T1 P2 T2",*[axis(coeff(q,s)) for s in jet[2:6]])
print("reduced C32 linear P2 T2 P3 T3",*[axis(coeff(J,s)) for s in jet[4:8]])
print("PASS. All profiles symbolic on X87's particular beta branch.")


# Nonzero homogeneous beta at the first two possible degrees.
# Allow constant transform, homogeneous beta=A u+B v+C(u²-v²)+2 D u v.
from swarm.X87.boozer import series
A,B,C,Y=(g[s] for s in ["hA","hB","hC","hD"])
r.derivatives.update(hA=-n*B,hB=n*A,hC=-2*n*Y,hD=2*n*C)
modes={1:A*r.u+B*r.v,2:C*(r.u**2-r.v**2)+2*Y*r.u*r.v}
s=Sources(r,{"j2":0,"j4":0})
for j,f in modes.items():
    assert not r.red(r.D(f)+n*r.angle(f))
    s.beta[j]+=f
s.betaS={d:series(r,s.beta,s.S,d) for d in range(5)}
e=Geometry(r,s)
e.first()
q1=e.level(2)["Q2"]
c1=e.level(3)["C32"]
J1=r.red(c1-k*k*ni*r.D(r.D(q1))/8)
print("delta Q2",r.red(q1-q))
assert r.red(q1-q)==(P*A+n*B)*2/3
assert row(J1,3)==row(J,3)
assert r.red(c1.subs({"hA":0,"hB":0})-c.subs({"j2":0}))==-Y/2
print("top reduced C32 unchanged. delta C32 when hA=hB=0 is -hD/2. PASS")
