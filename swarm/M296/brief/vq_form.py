"""M296 brief first test. Regroup the V row Q=R20 (X157 vrows, X151 generators) by G=p^2+Y^2 and F=1/K+K x^2.
Q is copied from vq.py's output (vq.txt). Checks Q - form == 0 symbolically (sympy, exact)."""
import sympy as S
k,x,I2,b11,b20,pp=S.symbols('k x I2 b11 b20 pp')
P=S.symbols('P0:3'); T=S.symbols('T0:3')
ki=1/k
P0,P1,P2=P; T0,T1,T2=T
Q=(S.Rational(8,3)*ki**4*P0**2+S.Rational(8,3)*ki**4*T0**2-4*ki**2*P0**2*T0-S.Rational(8,3)*ki**2*P0**2*I2-S.Rational(4,3)*ki**2*P0*T1
 -4*ki**2*P0*b11+S.Rational(4,3)*ki**2*P1*T0-4*ki**2*T0**3-S.Rational(8,3)*ki**2*T0**2*I2+S.Rational(4,3)*ki**2*T0*I2**2-S.Rational(4,3)*ki**2*b20
 +S.Rational(2,3)*ki**2-S.Rational(4,3)*k**2*x**2*b20+S.Rational(2,3)*k**2*x**2-2*k**2*x*P0+S.Rational(2,3)*k**2*P1-S.Rational(4,3)*x*P0**3
 -S.Rational(4,3)*x*P0*P1-S.Rational(4,3)*x*P0*T0**2+S.Rational(4,3)*x*P0*I2**2-S.Rational(4,3)*x*T0*T1+4*x*T0*b11-S.Rational(16,3)*P0**2*P1
 +S.Rational(8,3)*P0*P2-S.Rational(16,3)*P0*T0*T1+S.Rational(8,3)*P1**2+S.Rational(8,3)*T0*T2+S.Rational(16,3)*T0*b20-4*T0+S.Rational(8,3)*T1**2
 +S.Rational(4,3)*I2-S.Rational(2,3)*pp)
K=k**2
G0=P0**2+T0**2; G1=2*(P0*P1+T0*T1); G2=2*(P1**2+P0*P2+T1**2+T0*T2)
F=1/K+K*x**2
d=2-4*b20
form=(S.Rational(4,3)*G2-(S.Rational(8,3)*P0+S.Rational(2,3)*x)*G1
 +G0*(S.Rational(8,3)/K**2-4*T0/K-S.Rational(8,3)*I2/K-S.Rational(4,3)*x*P0)
 -S.Rational(4,3)/K*(P0*T1-T0*P1)
 +d/3*F+S.Rational(2,3)*K*(P1-3*x*P0)
 +S.Rational(4,3)*I2**2*(T0/K+x*P0)
 -4*b11*(P0/K-x*T0)+(S.Rational(16,3)*b20-4)*T0+S.Rational(4,3)*I2-S.Rational(2,3)*pp)
res=S.expand(Q-form)
print('Q - [G-form + (d/3)F + (2/3)K(p\'-3xp) + affine(p,Y)] =',res)
print('PASS' if res==0 else 'FAIL')
