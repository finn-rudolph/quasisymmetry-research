"""Referee check of X60 (9), (10), (10a) and the trace identity behind (16)-(17), against M126's C3.

Own loader and own derivation rule; does not import the lane's check_levels.py or polys/ring.py.
C3 is M126's level-3 polynomial (swarm/M126/review/lanepolys/C3.txt, ACCEPTED: two independent derivations).
Conventions: polys/README.md (Bishop frame, K = k, g = Dk, M v = 2 Q conj(v)).
"""
import os, sys, time
import sympy as sp

t0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'M126', 'review', 'lanepolys', 'C3.txt')

K, Kb, g, gb, u, ub = sp.symbols('K0 Kb0 g0 gb0 u0 ub0')
hF, hFF, omF, omG = sp.symbols('hF hFF omF omG')
Q = sp.symbols('Q0:8')
Qb = sp.symbols('Qb0:8')
loc = {str(s): s for s in (K, Kb, g, gb, u, ub, hF, hFF, omF, omG) + Q + Qb}
loc['I'] = sp.I
C3 = sp.sympify(open(SRC).read().strip(), locals=loc).subs({u: 1/K, ub: 1/Kb})

# derivation along the axis with level 2: K' = g - 2 conj(K) Q, g' = hF K - 2 conj(g) Q
RULE = {K: g - 2*Kb*Q[0], Kb: gb - 2*K*Qb[0], g: hF*K - 2*gb*Q[0], gb: hF*Kb - 2*g*Qb[0]}
for j in range(7):
    RULE[Q[j]] = Q[j+1]; RULE[Qb[j]] = Qb[j+1]

def d(e):
    return sum(sp.diff(e, v)*r for v, r in RULE.items())

def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0

kap2 = K*Kb
y = 1/kap2
p = (Kb*g + K*gb)/2*y                      # <k, g>/|k|^2
om0 = (Kb*g - K*gb)/(2*sp.I)               # omega(k, Dk) = Im(conj(K) g)
q = om0*y
tau = (Kb*d(K) - K*d(Kb))/(2*sp.I)*y       # omega(k, nabla k)/|k|^2

# --- (8): p' = b - p^2 - q^2 + 2 q tau
assert zero(d(p) - (hF - p**2 - q**2 + 2*q*tau)), '(8) fails'
print('(8) Riccati form of level 2: OK')

# --- (9): C3 = kappa^4 (A - hFF - omF U0 - omG V0), A free of the level-3 constants
U0 = p**2 - 3*q**2 + 4*q*tau
V0 = 2*hF*p + 4*p*q*tau + 2*q*d(q)
C3e = sp.expand(C3)
A0 = C3e.subs({hFF: 0, omF: 0, omG: 0})
assert zero(sp.diff(C3e, hFF) + kap2**2), 'hFF coefficient'
assert zero(sp.diff(C3e, omF) + kap2**2*U0), 'omF coefficient (U0)'
assert zero(sp.diff(C3e, omG) + kap2**2*V0), 'omG coefficient (V0)'
assert zero(C3e - A0 + kap2**2*(hFF + omF*U0 + omG*V0)), 'C3 not affine in the constants'
print('(9) A = hFF + omF U0 + omG V0 with A = C3|_{const=0}/kappa^4: OK')
A = A0*y**2

# --- Q'' enters A only through (|Q|^2)'' (needed for the distributional limit)
QQ = Q[0]*Qb[0]
rest = sp.expand(A0 - 8*kap2*d(d(QQ)))
assert all(sp.diff(rest, v) == 0 for v in (Q[2], Qb[2])), 'Q2 outside (|Q|^2)"'
print("A_0 = 8 kappa^2 (|Q|^2)'' + (no Q'' terms): OK")

# --- (10a): 2 kappa^2 A = t' + 2 tr(M E_G) + b(kappa^2 - 2 m^2) - 2<g,Mk> - |g|^2
# symmetric maps v -> alpha v + beta conj(v), alpha real; tr(E1 E2) = 2(alpha1 alpha2 + Re(beta1 conj(beta2)))
m2 = 4*QQ
aF = 3*kap2/2 + m2                          # E_F = 3 k(x)k + nabla M + m^2 Id
bF = 3*K**2/2 + 2*Q[1]
bFb = 3*Kb**2/2 + 2*Qb[1]
tt = (Kb*d(K) + K*d(Kb)) + 7*(Kb*g + K*gb)/2 + 4*d(m2)   # t = 2<k,nabla k> + 7<k,g> + 4(m^2)'
aG = tt/2

def EG_beta(extra, extrab):
    # E_G(J k) = E_F(J g) - om0 k + extra ; J v = i v ; E(iK) = i a K - i b conj(K)
    rhs = sp.I*aF*g - sp.I*bF*gb - om0*K + extra
    rhsb = -sp.I*aF*gb + sp.I*bFb*g - om0*Kb + extrab
    beta = (rhs - sp.I*aG*K)/(-sp.I*Kb)
    betab = (rhsb + sp.I*aG*Kb)/(sp.I*K)
    return beta, betab

bG, bGb = EG_beta(0, 0)
trMEG = 2*Q[0]*bGb + 2*Qb[0]*bG             # 2 Re(2 Q conj(beta_G))
gMk = gb*Q[0]*Kb + g*Qb[0]*K                # <g, M k> with M k = 2 Q conj(K)
rhs10a = d(tt) + 2*trMEG + hF*(kap2 - 2*m2) - 2*gMk - g*gb
assert zero(2*kap2*A - rhs10a), '(10a) fails'
print('(10a) trace identity at general level-2 data: OK')

# --- the same with the level-3 constants (general form of (16)-(17)):
# E_G Jk = E_F Jg - om0 k + 2 om0 (omF k + omG g);
# 2 C3/kappa^2 = t' + 2 tr(M E_G) + b(kappa^2-2m^2) - 2<g,Mk> - |g|^2 - 2 hFF kappa^2 - 4 b omG kappa^2 p - 2 omF |g|^2
bG2, bGb2 = EG_beta(2*om0*(omF*K + omG*g), 2*om0*(omF*Kb + omG*gb))
trMEG2 = 2*Q[0]*bGb2 + 2*Qb[0]*bG2
rhs17 = (d(tt) + 2*trMEG2 + hF*(kap2 - 2*m2) - 2*gMk - g*gb
         - 2*hFF*kap2 - 4*hF*omG*kap2*p - 2*omF*g*gb)
assert zero(2*C3e/kap2 - rhs17), 'general (17) fails'
print('(16)-(17) in general-curvature form, with the constants: OK')

# --- (10): at g = 0, hF = 0:  A = 2 (y E')',  E = |nabla k|^2/kappa^2 + kappa^2/4
E = d(K)*d(Kb)*y + kap2/4
lim = {g: 0, gb: 0, hF: 0}
assert all(sp.expand(d(v).subs(lim)) == 0 for v in (g, gb)), 'g = 0, hF = 0 not invariant'
lhs = sp.together(A.subs(lim))
rhs = sp.together((2*d(y*d(E))).subs(lim))
assert zero(lhs - rhs), '(10) fails'
print("(10) A|_{g=0,b=0} = 2 (y E')': OK")
# beta = y E' at g = 0
beta = sp.together((sp.diff(K, K)*0 + y*d(E)).subs(lim))
assert zero(beta - (sp.Rational(1, 4)*d(kap2)*y + y*d(m2)).subs(lim)), 'beta formula'
print("beta = kappa'/(2 kappa) + y (m^2)' at g = 0: OK")

# --- the regularised basis (Section 2, proof of (11)): exact algebra
w, Ps, vw, yy, ta, bb, yp = sp.symbols('w P_* v_w y tau b yprime')
pp = Ps + w*vw; qq = w*yy
U0s = pp**2 - 3*qq**2 + 4*qq*ta
V0s = 2*bb*pp + 4*pp*qq*ta + 2*qq*(w*yp)
X1 = sp.expand((U0s - Ps**2)/w)
X2 = sp.expand((V0s - Ps*U0s - 2*bb*Ps + Ps**3)/w**2)
assert sp.expand(X1 - (2*Ps*vw + w*(vw**2 - 3*yy**2) + 4*yy*ta)) == 0
assert sp.expand(X2 - (2*(bb - Ps**2)/w*vw + 4*vw*yy*ta + 2*yy*yp + Ps*(3*yy**2 - vw**2))) == 0
c1, c2 = sp.symbols('c1 c2')
# omF U0 + omG V0 = (omF + P_* omG) (w X1 + P_*^2) + w^2 omG X2 + const
assert sp.expand(omF*U0s + omG*V0s - ((omF + Ps*omG)*(w*X1 + Ps**2) + w**2*omG*X2
                 + omG*(2*bb*Ps - Ps**3))) == 0
print('regularised basis X1, X2 and their coefficients w(omF + P_* omG), w^2 omG: OK')
print(f'all checks passed in {time.time()-t0:.1f} s')
