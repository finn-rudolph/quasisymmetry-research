# Referee check of M126 (S4.1) and (LM): the derivative identities behind the two loop identities, from (L2) only.
# (L2): K' = g - 2 Kb Q, g' = hF K - 2 gb Q (and conjugates); Kb, gb, Qb independent symbols (complexified).
import sympy as sp
K, Kb, g, gb, Q, Qb, hF = sp.symbols('K Kb g gb Q Qb hF')
D = {K: g - 2*Kb*Q, Kb: gb - 2*K*Qb, g: hF*K - 2*gb*Q, gb: hF*Kb - 2*g*Qb}
def d(expr):   # derivative along the axis, Q and Qb treated as given functions with derivatives dQ, dQb
    return sum(sp.diff(expr, v)*D[v] for v in D)
# (S4.1): d/ds Re(Kb g) = |K'|^2 + hF |K|^2 - 4 |K|^2 |Q|^2,  with K' = g - 2 Kb Q
ReKbg = (Kb*g + K*gb)/2
Kp, Kbp = D[K], D[Kb]
lhs = sp.expand(d(ReKbg)); rhs = sp.expand(Kp*Kbp + hF*K*Kb - 4*K*Kb*Q*Qb)
print('(S4.1) derivative identity:', sp.simplify(lhs - rhs) == 0)
# (LM): mu = g/K, d/ds mu = hF - mu^2 + 4 i om0 Q/K^2 with om0 = Im(Kb g) = (Kb g - K gb)/(2i)
mu = g/K; om0 = (Kb*g - K*gb)/(2*sp.I)
print('(LM) Riccati for g/K:', sp.simplify(sp.expand(d(mu) - (hF - mu**2 + 4*sp.I*om0*Q/K**2))) == 0)
# Killing check: K = k e^{i t s}, Q = q e^{2 i t s}: |K'|^2 = k^2 t^2 -> hF = 4|q|^2 - t^2
