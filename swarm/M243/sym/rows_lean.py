"""linear_combination coefficients for the two pointwise row identities in Lean form (M243)."""
import sympy as sp
k, x0, x1, x2, t0, t1, t2, lam, gam, E = sp.symbols('k x0 x1 x2 t0 t1 t2 lam gamma E')
w = k**2
y0 = t0 - lam / 2
R0 = x0**2 + y0**2 + w / 4 - E
R1 = 2 * x0 * x1 + 2 * y0 * t1 + w * x0 / 2
R2 = 2 * x1**2 + 2 * x0 * x2 + 2 * t1**2 + 2 * y0 * t2 + w * x0**2 + w * x1 / 2
# V row: FV = -8 S' - 6 (w tau)'
FV = -4 * (4 * w * t0 * x0 + 2 * w * t1 + 2 * lam**2 * t1 - 10 * lam * t0 * t1 - 2 * lam * x0 * x1
           + lam * x2 + 12 * t0**2 * t1 + 8 * t0 * x0 * x1 - 2 * t0 * x2 + 4 * t1 * x0**2 + 2 * t2 * x0)
Sp = x0 * t2 - y0 * x2 + (2 * x0 * x1 + 2 * y0 * t1) * y0 + (E + x0**2 + y0**2) * t1
wtp = 2 * w * x0 * t0 + w * t1
resV = sp.expand(FV - (-8 * Sp - 6 * wtp))
q, rem = sp.reduced(resV, [R1, R0], x2, t2, x1, t1, E, k, x0, t0, lam, gam, order='lex')
print('V: coefficients of (R1, R0):', q, ' remainder', rem)
# W row
FW = (2 * lam * gam - 4 * t0 * gam + 16 * w - 2 * lam**2 - 16 * lam * t0 + 32 * t0**2 + 24 * x0**2 - 8 * x1
      + (4 * lam**2 * t0**2 - 4 * lam**2 * x0**2 - 4 * lam**2 * x1 - 16 * lam * t0**3 + 16 * lam * t0 * x0**2
         + 24 * lam * t0 * x1 - 24 * lam * t1 * x0 + 4 * lam * t2 + 16 * t0**4 - 32 * t0**2 * x1
         + 64 * t0 * t1 * x0 - 8 * t0 * t2 - 16 * x0**4 + 32 * x0**2 * x1 - 8 * x0 * x2) / w)
Sc = x0 * t1 - y0 * x1 + (E + x0**2 + y0**2) * y0
G = 2 * E**2 - lam**2 * E / 2 + w**2 / 16 - (x1 - 2 * y0**2)**2 - (t1 + 2 * x0 * y0)**2 - lam * Sc
C = lam - gam / 2
h = 18 * w - 12 * lam * t0 + 18 * t0**2 + 6 * x0**2 - 6 * x1 + 30 * E - 3 * lam**2 / 2
resW = sp.expand((FW + 2 * (4 * E + 3 * w) + 8 * (G / w - C * y0) - h) * w)
q, rem = sp.reduced(resW, [R2, R1, R0], x2, t2, x1, t1, E, k, x0, t0, lam, gam, order='lex')
print('W: coefficients of (R2, R1, R0):', [sp.factor(c) for c in q], ' remainder', rem)
# Z2 (identity)
C3W = -3 * (6 * w * x0 - 2 * lam * t0 * x0 - 3 * lam * t1 + 4 * t0**2 * x0 + 8 * t0 * t1 + 2 * x0 * x1 - x2)
x3 = sp.symbols('x3')
hp = 36 * w * x0 - 12 * lam * t1 + 36 * t0 * t1 + 12 * x0 * x1 - 6 * x2
print('Z2:', sp.simplify(-2 * C3W - 12 * y0 * wtp / w - hp))
