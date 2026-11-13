"""Branch A (U_s = 0): single flux surface analysis.
Surface metric h = U(t) ds^2 + 2 C ds dt + b(t) dt^2, second fundamental form (sqrt(Delta)/2)(l,m,n) with
  l = 2 V_s - U1 + beta U',  m = V_t - alpha U' - D,  n = 2P + b1 - beta b'
  alpha = (w - b beta)/C, V = alpha U + beta C, w' = b1 + P   (normalised label: W_s = 0, C != 0)
Unknown: beta(s,t). Gauss + 2 Codazzi => overdetermined. Eliminate.
"""
import sympy as sp
s, t = sp.symbols('s t')
C, D, P = sp.symbols('C D P')
U = sp.Function('U')(t); b = sp.Function('b')(t); U1 = sp.Function('U1')(t); b1 = sp.Function('b1')(t)
w = sp.Function('w')(t)
beta = sp.Function('beta')(s, t)
Delta = U * b - C**2
alpha = (w - b * beta) / C
V = alpha * U + beta * C
l = 2 * sp.diff(V, s) - U1 + beta * sp.diff(U, t)
m = sp.diff(V, t) - alpha * sp.diff(U, t) - D
n = 2 * P + b1 - beta * sp.diff(b, t)
wsub = {sp.Derivative(w, t): b1 + P}
l, m, n = [sp.expand(e.doit().subs(wsub)) for e in (l, m, n)]
sq = sp.sqrt(Delta)
L, M, N = [sq / 2 * e for e in (l, m, n)]
# Christoffel symbols of h
X = [s, t]
h = sp.Matrix([[U, C], [C, b]]); hi = h.inv()
def Gam(k, i, j):
    return sum(hi[k, a] * (sp.diff(h[a, i], X[j]) + sp.diff(h[a, j], X[i]) - sp.diff(h[i, j], X[a])) for a in range(2)) / 2
G = [[[sp.simplify(Gam(k, i, j)) for j in range(2)] for i in range(2)] for k in range(2)]
# Gaussian curvature via R_{stst}
def Riem(a, bb, c, d):   # R^a_{b c d}
    return (sp.diff(G[a][bb][d], X[c]) - sp.diff(G[a][bb][c], X[d])
            + sum(G[a][c][e] * G[e][bb][d] - G[a][d][e] * G[e][bb][c] for e in range(2)))
R_stst = sum(h[0, a] * Riem(a, 1, 0, 1) for a in range(2))
KG = sp.simplify(R_stst / Delta)
print('K_G =', sp.factor(KG))
gauss = sp.expand(l * n - m**2 - 4 * KG)
cod1 = sp.diff(L, t) - sp.diff(M, s) - (L * G[0][0][1] + M * (G[1][0][1] - G[0][0][0]) - N * G[1][0][0])
cod2 = sp.diff(M, t) - sp.diff(N, s) - (L * G[0][1][1] + M * (G[1][1][1] - G[0][0][1]) - N * G[1][0][1])
cod1 = sp.simplify(cod1.subs(wsub) * 2 / sq); cod2 = sp.simplify(cod2.subs(wsub) * 2 / sq)
import pickle
pickle.dump({'gauss': gauss, 'cod1': cod1, 'cod2': cod2, 'l': l, 'm': m, 'n': n, 'KG': KG}, open('swarm/C6/branchA_eqs.pkl', 'wb'))
bs, bt, bss, bst, btt = sp.symbols('beta_s beta_t beta_ss beta_st beta_tt')
B0 = sp.Symbol('beta0')
def jet(e):
    e = e.subs({sp.Derivative(beta, s, s): bss, sp.Derivative(beta, s, t): bst, sp.Derivative(beta, t, t): btt})
    e = e.subs({sp.Derivative(beta, s): bs, sp.Derivative(beta, t): bt}).subs(beta, B0)
    return e
for name, e in [('gauss', gauss), ('cod1', cod1), ('cod2', cod2)]:
    je = sp.together(jet(e)); num = sp.numer(je)
    print(name, ': degree in (bs,bt,bss,bst,btt) =', [sp.degree(num, v) for v in (bs, bt, bss, bst, btt)], ' ops:', sp.count_ops(num))
print('l =', l); print('m =', m); print('n =', n)
