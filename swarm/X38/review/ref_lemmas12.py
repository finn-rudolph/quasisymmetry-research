# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Referee's sympy check of X38 theorem.md Lemmas 1-2 against M46 theorem.md Sec. 3 (C1, C2, C4)."""
import sympy as sp
h, g, s, t = sp.symbols('h g s t')
# M46's C2 (chart nr2 = 1), copied from swarm/M46/theorem.md Proposition 1
S1 = -4*(g*t**2 - g + 8*h*t**2)/(g*h)
S2 = -8*(t-1)**2*(3*g*t**2 - 2*g*t - g + 16*h*t**2)/(g*h**3)
N3 = 4*(t-1)**2*(2*t+1)/(3*h**2)
I2 = 2*(g*t**2 - g + 16*h*t**2)/(g*h)
# X38's displayed forms agree with M46's
assert sp.simplify(S1 - (4/h - 4*(g+8*h)*t**2/(g*h))) == 0
assert sp.simplify(I2 - (-2/h + 2*(g+16*h)*t**2/(g*h))) == 0
assert sp.simplify(N3 - 4*(1 - 3*t**2 + 2*t**3)/(3*h**2)) == 0
# identity (1)
rhs = 24*(g+4*h)*N3/(g*h) - 2*(3*g+16*h)*(g*I2-32)**2/(h*g*(g+16*h)**2)
print('Lemma 1 identity (1):', sp.simplify(S2 - rhs) == 0)
# at g = -4h the projection (S1, I2, S2) is even in t
sub = {g: -4*h}
print('g = -4h: S1, I2, S2 even in t:',
      all(sp.simplify(e.subs(sub) - e.subs(sub).subs(t, -t)) == 0 for e in (S1, I2, S2)),
      '; N3 not:', sp.simplify(N3 - N3.subs(t, -t)) != 0)
print('g = -4h forms:', [sp.factor(e.subs(sub)) for e in (S1, I2, S2)])
# Lemma 2: C4 cone representative with weights (2,4,1,3,2) on (s1, s2, nr2, nr3, ni2)
q = sp.symbols('q')
gg = q + 2*h
C4 = [-8*(5*gg - 10*h + 8*s)/q**2, 64*(15*gg - 30*h + 32*s)/q**4, 1, 16/(3*q**2), 4*(9*gg - 18*h + 16*s)/q**2]
X = [sp.expand(sp.simplify(c*q**w)) for c, w in zip(C4, (2, 4, 1, 3, 2))]
print('Lemma 2 X(q,s):', X, 'X(0):', [e.subs(q, 0) for e in X])
assert X == [sp.expand(-40*q - 64*s), sp.expand(960*q + 2048*s), q, sp.Rational(16, 3)*q, sp.expand(36*q + 64*s)]
