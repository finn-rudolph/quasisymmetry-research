"""Referee of M64: result.md Sec. 3 item 6 (M52's N17 is M63's Omega_0 modulo the stage-5 condition), redone in sympy.
Inputs: Omega_0 = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) (M63 REVIEW verdict 6); the 2-jet dictionary at s0 = 0,
[x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2, q = 2 nr2 (ref_u2jet_sym.py: exact, h0 and g0 symbolic); qexp's stage-5
condition at s0 = 0 (D[0,0,1], printed by qexp); M52's N17: the full polynomial of swarm/M52/REVIEW.md verdict 2
(exact; result.md Sec. 2 prints it with "- ..." for the last term) and the ratio-chart form on h0 = 1 (result.md Sec. 2)."""
import sympy as sp
h, g, s1, ni2, nr2, t = sp.symbols('h0 g0 s1v ni2 nr2 t')
Omega0 = -6720 * h * (2 * (-ni2) + 3 * (2 * s1 + 2 * ni2) - 20 * h * (2 * nr2))
D001 = 32*h**2*nr2 - 16*h*g*nr2 + 16*h*s1 + g*s1 - 32*nr2**2 + 16*h*ni2 + 2*g*ni2 - 4*nr2   # qexp, s0 = 0
ni2sol = sp.solve(D001, ni2)[0]
bracket = -(4*h + g)*s1 + (96*h**2 + 2*h*g - 2)*nr2 - 16*nr2**2
d = sp.simplify(Omega0.subs(ni2, ni2sol) - 26880*h/(8*h + g)*bracket)
print('Omega_0 - 26880 h0/(8h0+g0) * bracket  modulo D[0,0,1] (ni2 eliminated):', d)
printed = 96*h**2*nr2 + 2*h*g*nr2 - 4*h*s1 - g*s1 - 16*nr2**2        # M52 result.md's printed terms ("- ...")
print('bracket - M52 result.md printed terms:', sp.expand(bracket - printed), '(the omitted "..." term)')
N17 = 96*h**2*nr2 + 2*h*g*nr2 - 4*h*s1 - g*s1 - 16*nr2**2 - 2*nr2      # M52 REVIEW verdict 2, all h0, g0
print('bracket - N17 (M52 REVIEW verdict 2):', sp.expand(bracket - N17))
m52_h1 = (g + 4)*t - 2*g + 16*nr2 - 94                                 # M52, h0 = 1, ratio chart s1v = nr2 t
print('bracket(h0=1, s1v = nr2 t) + nr2 * N17_M52(h0=1):', sp.expand(bracket.subs({h: 1, s1: nr2*t}) + nr2*m52_h1))
