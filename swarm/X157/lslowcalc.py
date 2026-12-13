import sympy as s
r,e,W,Y,M,V=s.symbols('r e W Y M V')
F=8*Y**3/(3*W**2)-e*M*M/2
D=-36*Y**4/W-3*V*W*M**3-e*(-3*W*F/4+4*M*Y**2)
A=3*V*W*M*M+e*(2*W*Y+Y*Y)/4
A0=s.solve(A,V)[0]
def sub(P):
    return s.factor(P.subs(V,A0).subs(W,Y/r).subs(Y,-e*M/(8*r)).subs(M,1+2*r))
print(sub(A0),sub(D))
