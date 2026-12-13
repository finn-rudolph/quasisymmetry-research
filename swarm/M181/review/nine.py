"""Test the degree-37 coefficient on a regular rational point of psi=rho^2/2+Z.
Only an algebra check, no global assumptions on this open surface. Start from the Gram solve.
"""
from change import (base, pjet, xjet, P, X, curl, D, C, S, U, V, pprime,
                    y,d,u,e,s,h,sp,c,Q,om,rho)
from fractions import Fraction as Fr
from poly_jets import Ser, PN, evaluate, det_poly

ell,k,m=base["l"],base["k"],base["m"]
J,m_x=sp.symbols("J Jx")
pjet[U]=-D*(C*U+J*S)
pjet[V]=-D*(C*V+2*J*U+(m_x-ell*k*J)*S)
states=[y,d,u,e,s,h,S,U,V]
cons=curl(e).subs({base['Xs']:0,base['Xh']:0})
rows=[P(i) for i in states]+[cons]
rows=list(map(sp.expand,rows))
for row in rows:
    assert sp.expand(row-sum(a*row.coeff(a) for a in states))==0
R=sp.Symbol("R")
G=sp.sqrt(1+R**2)
T=lambda v: sp.diff(v,R)/G
Xr=lambda v: sp.diff(v,R)*R/G**2
coeff={"rho":R,"l":1/G,"k":-1/G**3,"t":1/(G*R),"z":1/G,"q":-R/G**3,
       "A":sp.S.One,"Ap":sp.S.Zero,"pprime":sp.S.Zero,"C":(G**2+1)/(R*G)}
H0=1/(G*R)+coeff["C"]
jc=Xr(H0)-coeff["l"]*coeff["k"]*H0
coeff.update(J=jc,Jx=Xr(jc))
def mapped(name):
    if name not in coeff:
        pre,sub=name.split('_',1)
        coeff[name]={'p':T,'x':Xr}[pre](mapped(sub))
    return coeff[name]
param=Ser([Fr(3,4),1]+[0]*10)
memo={G:(param*param+1).sqrt(Fr(5,4))}
# Rational expression powers of sqrt(1+R^2) are canonicalized to half-integer powers.
def series(val):
    den=sp.Symbol("G")
    val=val.replace(lambda a:a.is_Pow and a.base==1+R**2 and not a.exp.is_Integer,
                    lambda a:den**(2*a.exp))
    return evaluate(val,{R:param,den:memo[G]}, {},Ser.const)
syms=set.union(*(r.free_symbols for r in rows))-set(states)-{D}
env={v:PN({0:series(mapped(str(v)))}) for v in syms}
env[D]=PN({1:Ser.const(1)})
cache={}
def get(v): return evaluate(v,env,cache,lambda a:PN({0:Ser.const(a)})) if v else PN({})
mat=[[get(row.coeff(s0)) for s0 in states] for row in rows]
ts=lambda r:memo[G].inv()*r.d()
cs=[mat[-1]]
for _ in range(8):
    prev=cs[-1]
    cs.append([sum((prev[i]*mat[i][j] for i in range(9)),prev[j].map(ts)) for j in range(9)])
poly=[[{power:v.c[0] for power,v in cell.p.items()} for cell in row] for row in cs]
p9,_=det_poly(poly)
p6,_=det_poly([r[:6] for r in poly[:6]])
gc=(1/R**2+H0**2)/G**2
wc=jc*T(T(gc))-T(jc)*T(gc)+2*jc**3
prediction=2*p6[16]*series(wc*((1+1/G**2)*G/2)**3*coeff['C']**18).c[0]
print("degree six-column",len(p6)-1,"degree nine-column",len(p9)-1)
print("a37 / predicted",p9[37]/prediction)
assert len(p6)==17 and len(p9)==38 and p9[37]==prediction
print("PASS")
