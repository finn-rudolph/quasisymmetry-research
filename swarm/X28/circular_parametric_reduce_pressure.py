"""Equivalent all-minors ideal with P-degree <=2, no new saturated divisors.
F is cubic in P with leading coefficient a nonzero rational times w^3.
"""
import pickle,sympy as s,json,time
from sympy.polys.rings import ring
start=time.time()
raw=pickle.load(open('swarm/X28/runs/circular_parametric_normalized.pkl','rb'))
x,P,w=s.symbols('x P w');F=raw['F']
Dp=s.QQ.poly_ring(x,w);Fp=s.Poly(F,P,domain=Dp)
lc=s.factor(Fp.LC());print('F degree P',Fp.degree(),'leading coefficient',lc,flush=True)
assert Fp.degree()==3 and s.simplify(lc/w**3).is_Rational
R,X,PP,W=ring('x,P,w',s.QQ)
def clean(expr):
    pol=R.from_expr(expr)
    for unit in (X,W,W-1):
        while pol:
            quotient,rem=pol.div(unit)
            if rem:break
            pol=quotient
    if pol:
        _,pol=pol.primitive()
        if pol.LC<0:pol=-pol
    return pol
out=[]
for i,(ids,expr) in enumerate(zip(raw['indices'],raw['minors'])):
    poly=s.Poly(expr,P,domain=Dp)
    rem=clean(poly.prem(Fp).as_expr())
    assert s.degree(rem.as_expr(),P)<=2 or not rem
    out.append(rem)
    print(i,ids,'terms',len(rem),'degrees',rem.degrees(),'seconds',time.time()-start,flush=True)
obj={'parameters':['x','P','w'],'guard':'x*w*(w-1)','method':'pseudo-remainder in P modulo F','F_leading_coefficient_in_P':str(lc),'F':str(F),'rows':[{'indices':list(ids),'polynomial':str(pol.as_expr())} for ids,pol in zip(raw['indices'],out)]}
txt=json.dumps(obj,indent=2);assert len(txt)<2000000
with open('swarm/X28/runs/circular_parametric_reduced_pressure.json','w') as fp:fp.write(txt)
pols=[F]+[r.as_expr() for r in out if r]
sing='ring r=0,(sat,x,P,w),dp;\nideal I='+',\n'.join(s.sstr(e).replace('**','^') for e in pols)+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=slimgb(I);\nsize(G);\nG;\nquit;\n'
assert len(sing)<2000000
with open('swarm/X28/runs/circular_parametric_reduced_pressure.sing','w') as fp:fp.write(sing)
print('JSON bytes',len(txt),'Singular bytes',len(sing),'COMPLETE',time.time()-start,flush=True)
