"""Compact independently reproducible mod101 Bezout certificate for z=0."""
import json,pickle,sympy as s
x,nu=s.symbols('x nu')
Rcoeff=[-9259272,-72736164,1060590672,2859128514,-47562931864,
110842260833,2760243384,-74347783671,22557495534,-5916441930,
1562077630,50117440,-133900496,283808,1636320]
Scoeff=[-172432800,-1703267352,26256389760,69460408332,-1539198823275,
4544160861493,-1079159159686,-3666867442283,2942552997584,-654874593505,
-105622045782,4478284852,-463078976,1023574688,179811552,4961280]
R=s.Poly(sum(c*x**i for i,c in enumerate(Rcoeff)),x)
S=s.Poly(sum(c*x**i for i,c in enumerate(Scoeff)),x)
data=pickle.load(open('swarm/X28/runs/audit_z0_extra.pkl','rb'))
A=2*nu**4+14*nu**2-3;H=10*nu**2+1
assert s.cancel(data['first']['det']+R.as_expr().subs(x,nu**2)/(8*nu**2*H**2*A**4))==0
assert s.cancel(data['det']+S.as_expr().subs(x,nu**2)/(120*nu*H**2*A**4))==0
assert s.gcd(R,S).degree()==0
p=101
r=s.Poly(R.as_expr(),x,modulus=p);t=s.Poly(S.as_expr(),x,modulus=p)
assert r.degree()==14 and t.degree()==15
u,v,h=s.gcdex(r,t)
assert h==s.Poly(1,x,modulus=p)
assert u*r+v*t==h
arrays={name:[int(poly.nth(i))%p for i in range(poly.degree()+1)] for name,poly in [('R',r),('S',t),('U',u),('V',v)]}
for name,coeff in arrays.items():print(name,'ascending mod101:',coeff,flush=True)
print('PASS: U*R+V*S=1 over F101[x]; original degrees preserved, so gcd_Q(R,S)=1.',flush=True)
json.dump({'prime':p,'R_integer_ascending':Rcoeff,'S_integer_ascending':Scoeff,**arrays},open('swarm/X28/runs/audit_z0_gcd.json','w'),indent=2)
