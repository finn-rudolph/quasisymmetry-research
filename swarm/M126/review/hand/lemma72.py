# Referee check of M126 Lemma 7.2(a): the detuned family solves (L2): K' = g - 2 Kb Q, g' = hF K - 2 gb Q.
import sympy as sp
s, m0, tp, beta, delta = sp.symbols('s m0 tau_p beta delta', real=True)
nu0 = sp.sqrt(tp**2 - 4*beta**2); r0 = 2*beta/(tp + nu0); Om = nu0 - delta
E = sp.exp(sp.I*tp*s)
Q = sp.I*beta*sp.exp(2*sp.I*tp*s)
K = m0*E*(sp.exp(-sp.I*delta*s) - r0*sp.exp(sp.I*delta*s))
g = sp.I*Om*m0*E*(sp.exp(-sp.I*delta*s) + r0*sp.exp(sp.I*delta*s))
hF = -Om**2
cj = lambda e: sp.conjugate(e)
e1 = sp.simplify(sp.expand(sp.diff(K, s) - (g - 2*cj(K)*Q)))
e2 = sp.simplify(sp.expand(sp.diff(g, s) - (hF*K - 2*cj(g)*Q)))
num = {tp: sp.Rational(7,5), beta: sp.Rational(1,3), m0: sp.Rational(2,3), delta: sp.Rational(1,7)}
print('residuals (simplified):', e1, '|', e2)
print('numeric residuals at s=0.37:', [sp.N(x.subs(num).subs(s, sp.Rational(37,100))) for x in (e1, e2)])
# symmetry K(-s) = conj K(s), Q(-s) = -conj Q(s)
print('symmetry:', sp.simplify((K.subs(s,-s) - cj(K)).subs(num)), sp.simplify((Q.subs(s,-s) + cj(Q))))
