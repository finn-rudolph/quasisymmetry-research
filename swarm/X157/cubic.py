import sympy as s
V,W=s.symbols('V W')
c=4*(2/V-V)
F=-W**3+(4-V**2)*W**2-2*V*c*W-c**2
print('F',s.factor(F))
print('disc',s.factor(s.discriminant(F,W)))
print('triple',s.factor(s.gcd(s.discriminant(F,W),s.discriminant(F.diff(W),W))))

