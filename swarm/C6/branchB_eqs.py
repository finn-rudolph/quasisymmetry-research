"""Branch B: shift (alpha, beta) independent of s.  Metric in coordinates X = (psi, s, t):
   g = dpsi^2/Delta + U thu^2 + 2 C thu thB + b thB^2,  thu = ds + alpha dpsi, thB = dt + beta dpsi, Delta = U b - C^2,
   U(psi,s,t) unknown; alpha, beta, b functions of (psi,t); C(psi).
Computes the Ricci tensor (flat <=> Ricci = 0 in 3D), saves numerators as polynomials in jet symbols."""
import sympy as sp, pickle, time
psi, s, t = X = sp.symbols('psi s t')
U = sp.Function('U')(psi, s, t)
al = sp.Function('al')(psi, t); be = sp.Function('be')(psi, t); b = sp.Function('b')(psi, t); C = sp.Function('C')(psi)
Dl = U * b - C**2
g = sp.Matrix([[1 / Dl + al**2 * U + 2 * al * be * C + be**2 * b, al * U + be * C, al * C + be * b],
               [al * U + be * C, U, C],
               [al * C + be * b, C, b]])
N = sp.Matrix([1, -al, -be])
gi = Dl * N * N.T + sp.Matrix([[0, 0, 0], [0, b, -C], [0, -C, U]]) / Dl
assert sp.simplify(g * gi - sp.eye(3)) == sp.zeros(3, 3)
t0 = time.time()
Gl = [[[(sp.diff(g[a, i], X[j]) + sp.diff(g[a, j], X[i]) - sp.diff(g[i, j], X[a])) / 2 for j in range(3)] for i in range(3)] for a in range(3)]
Gam = [[[sp.together(sum(gi[k, a] * Gl[a][i][j] for a in range(3))) for j in range(3)] for i in range(3)] for k in range(3)]
print('Gamma done', round(time.time() - t0, 1))
def Riem(i, j, k, l):
    return (sp.diff(Gam[i][j][l], X[k]) - sp.diff(Gam[i][j][k], X[l])
            + sum(Gam[i][k][m] * Gam[m][j][l] - Gam[i][l][m] * Gam[m][j][k] for m in range(3)))
Ric = {}
for j in range(3):
    for l in range(j, 3):
        e = sp.together(sum(Riem(i, j, i, l) for i in range(3)))
        num = sp.numer(e)
        Ric[(j, l)] = sp.expand(num)
        print('Ric', j, l, 'terms', len(Ric[(j, l)].args), 'denominator', sp.factor(sp.denom(e)), round(time.time() - t0, 1), flush=True)
pickle.dump(Ric, open('swarm/C6/branchB_ric.pkl', 'wb'))
