"""Branch A (U_s = 0, C != 0, normalised label W_s = 0): s-derivative of the Codazzi equations.
Claim: with Lam := Delta*beta_s,   (A2) Lam_tt = (b U''/Delta) Lam,   (A1) (Delta Lam_s)_t = C U'' Lam.
Also the C = 0 = D case: with lam := alpha_s:  (U^2 lam_t)_t = 0,  (U^2 b lam_s)_t = 0.
Everything symbolic (exact identities)."""
import sympy as sp, pickle
s, t = sp.symbols('s t'); C, D, P = sp.symbols('C D P')
eqs = pickle.load(open('swarm/C6/branchA_eqs.pkl', 'rb'))
U = sp.Function('U')(t); b = sp.Function('b')(t)
beta = sp.Function('beta')(s, t); Lam = sp.Function('Lam')(s, t)
Delta = U * b - C**2
c1s = sp.diff(eqs['cod1'], s); c2s = sp.diff(eqs['cod2'], s)
rep = lambda e: sp.simplify(e.subs(beta, sp.Integral(Lam / Delta, s)).doit())
# substitute beta_s = Lam/Delta: the s-differentiated equations contain beta only through beta_s
c1s = c1s.subs(sp.Derivative(beta, s), Lam / Delta).doit(); c2s = c2s.subs(sp.Derivative(beta, s), Lam / Delta).doit()
assert not c1s.has(beta) and not c2s.has(beta)
A2 = sp.diff(Lam, t, 2) - b * sp.diff(U, t, 2) / Delta * Lam
A1 = sp.diff(Delta * sp.diff(Lam, s), t) - C * sp.diff(U, t, 2) * Lam
r2 = sp.simplify(c2s / A2); r1 = sp.simplify(c1s / A1)
print('d_s(Codazzi 2) / A2 =', r2, '   [free of Lam: ', not r2.has(Lam), ']')
print('d_s(Codazzi 1) / A1 =', r1, '   [free of Lam: ', not r1.has(Lam), ']')

# ---- C = 0 (and D = 0): unknown alpha(s,t), beta = w/b
al = sp.Function('alpha')(s, t); w = sp.Function('w')(t); U1 = sp.Function('U1')(t); b1 = sp.Function('b1')(t)
be = w / b; V = al * U; Dl = U * b
l = 2 * sp.diff(V, s) - U1 - al * 0 + be * sp.diff(U, t); m = sp.diff(V, t) - al * sp.diff(U, t); n = 2 * P + b1 - be * sp.diff(b, t)
sq = sp.sqrt(Dl); L, M, N = [sq / 2 * e for e in (l, m, n)]
X = [s, t]; h = sp.Matrix([[U, 0], [0, b]]); hi = h.inv()
Gam = lambda k, i, j: sum(hi[k, a] * (sp.diff(h[a, i], X[j]) + sp.diff(h[a, j], X[i]) - sp.diff(h[i, j], X[a])) for a in range(2)) / 2
cod1 = sp.diff(L, t) - sp.diff(M, s) - (L * Gam(0, 0, 1) + M * (Gam(1, 0, 1) - Gam(0, 0, 0)) - N * Gam(1, 0, 0))
cod2 = sp.diff(M, t) - sp.diff(N, s) - (L * Gam(0, 1, 1) + M * (Gam(1, 1, 1) - Gam(0, 0, 1)) - N * Gam(1, 0, 1))
lam = sp.Function('lam')(s, t)
c1s = sp.diff(cod1, s).subs(sp.Derivative(al, s), lam).doit(); c2s = sp.diff(cod2, s).subs(sp.Derivative(al, s), lam).doit()
assert not c1s.has(al) and not c2s.has(al)
print('C=0: d_s(Cod2) / (U^2 lam_t)_t =', sp.simplify(c2s / sp.diff(U**2 * sp.diff(lam, t), t)))
print('C=0: d_s(Cod1) / (U^2 b lam_s)_t =', sp.simplify(c1s / sp.diff(U**2 * b * sp.diff(lam, s), t)))
