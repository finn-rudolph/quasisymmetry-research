"""M136: the Bishop slope a = g/K along the X-orbit at the symmetry point (Fix, k = 1), from the field equations
of build_l5.py (K' = g - 2 Kb Q, g' = hF K - 2 gb Q, conjugates alike, Q' = Q1, Q1' = Q2(...)).
Checks Da = KC1 at Fix, and D^2 a on {KC1 = 0} against KC2 (D^2 a needs only Q1, not Q2)."""
import sympy as sp
K, Kb, g, gb, Q, Qb, Q1, Qb1, hF, gam, bet, rho = sp.symbols('K Kb g gb Q Qb Q1 Qb1 hF gam bet rho')
F = {K: g - 2 * Kb * Q, Kb: gb - 2 * K * Qb, g: hF * K - 2 * gb * Q, gb: hF * Kb - 2 * g * Qb, Q: Q1, Qb: Qb1}
D = lambda f: sum(sp.diff(f, v) * r for v, r in F.items())
fix = {K: 1, Kb: 1, g: sp.I * gam, gb: -sp.I * gam, Q: sp.I * bet, Qb: -sp.I * bet, Q1: rho, Qb1: rho}
a = g / K
KC1 = hF + gam ** 2 - 4 * bet * gam
KC2 = rho + 2 * bet * gam - 4 * bet ** 2
Da = sp.simplify(D(a).subs(fix))
print('Da at Fix =', sp.expand(Da), '   Da - KC1 =', sp.expand(Da - KC1))
D2a = sp.expand(D(D(a)).subs(fix).subs(hF, sp.solve(KC1, hF)[0]))
print('D^2 a at Fix on KC1 = 0 =', D2a, '   / KC2 =', sp.factor(D2a / KC2))
D2ab = sp.expand(D(D(gb / Kb)).subs(fix).subs(hF, sp.solve(KC1, hF)[0]))
print('D^2 b at Fix on KC1 = 0 =', D2ab, '   / KC2 =', sp.factor(D2ab / KC2))
