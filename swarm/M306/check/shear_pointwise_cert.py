"""Cofactor for the last step of `shear_pointwise`: the goal printed by Lean after the
substitutions (file given as argv[1]) is lhs = rhs, polynomial in P, e, W, sm, sv; we find q with
lhs - rhs = q * (P^2 sm^4 (sv^4 + 4 sv^2 + 4 e^2) - 16) and print `linear_combination q * hS2`."""
import sys, re, sympy as sp
txt = open(sys.argv[1]).read()
goal = txt.split('⊢', 1)[1]
goal = goal.split('scratch/', 1)[0]
goal = ' '.join(goal.split())
lhs, rhs = goal.split(' = ')
P, e, W, sm, sv = sp.symbols('P e W sm sv')
loc = {'P': P, 'e': e, 'W': W, 'sm': sm, 'sv': sv}
def parse(s):
    s = s.replace('^', '**')
    return sp.sympify(s, locals=loc)
L = parse(lhs); R = parse(rhs)
f = sp.expand(L - R)
S2 = sp.expand(P**2*(sm**2)**2*((sv**2)**2 + 4*sv**2 + 4*e**2) - 16)
print('terms', len(f.as_ordered_terms()))
q, r = sp.div(f, S2, P, sm, sv, W, e)
print('remainder zero', sp.expand(r) == 0)
q = sp.factor(q)
print('LEAN linear_combination (' + sp.sstr(q).replace('**', '^') + ') * hS2')
