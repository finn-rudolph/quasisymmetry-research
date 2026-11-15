"""Exact symbolic check: second variation of E(gamma) = 2 kappa_gamma - N^-1 Lap_gamma N along a pointwise hyperbolic
   geodesic of metrics with fixed area form: gamma_eps = gamma + eps h + (eps^2/2)(|h|^2/2) gamma + O(eps^3), tr_gamma h = 0.
   Claim:  d^2/d eps^2 E(gamma_eps)|_0 = s E - N^-1 div(N grad s) - (1/s) h(grad s, div h) + |grad s|^2/(2 s),   s = |h|^2/2,
   and     d/d eps E(gamma_eps)|_0     = div div h + N^-1 div(h grad N)   (all with respect to gamma).
   Isothermal coordinates gamma = e^(2w)(dx^2+dy^2), h = e^(2w)(a(dx^2-dy^2) + 2b dx dy), generic w, a, b, N."""
import sympy as sp
x, y, eps = sp.symbols('x y epsilon')
w = sp.Function('w')(x, y); a = sp.Function('a')(x, y); b = sp.Function('b')(x, y); N = sp.Function('N')(x, y)
X = [x, y]
g0 = sp.exp(2*w)*sp.eye(2)
h = sp.exp(2*w)*sp.Matrix([[a, b], [b, -a]])
def raise2(T, gi): return gi*T*gi
def tr(T, gi): return (gi*T).trace()
gi0 = g0.inv()
s = sp.simplify(tr(h*gi0*h, gi0)/2)             # |h|^2/2 = a^2 + b^2
ge = g0 + eps*h + eps**2/2*s*g0
def christ(g):
    gi = g.inv()
    return gi, [[[sum(gi[k, l]*(sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l])) for l in range(2))/2
                  for j in range(2)] for i in range(2)] for k in range(2)]
def curvature(g):
    gi, G = christ(g)
    def Riem(l, k, i, j):
        r = sp.diff(G[l][k][j], X[i]) - sp.diff(G[l][k][i], X[j])
        for q in range(2):
            r += G[l][i][q]*G[q][k][j] - G[l][j][q]*G[q][k][i]
        return r
    R1212 = sum(g[0, l]*Riem(l, 1, 0, 1) for l in range(2))
    return R1212/g.det()
def lap(g, f):
    gi, G = christ(g)
    return sum(gi[i, j]*(sp.diff(f, X[i], X[j]) - sum(G[k][i][j]*sp.diff(f, X[k]) for k in range(2))) for i in range(2) for j in range(2))
def E(g): return 2*curvature(g) - lap(g, N)/N
def ser(expr, n):
    return sp.simplify(sp.diff(expr, eps, n).subs(eps, 0))
Ee = E(ge)
E0 = sp.simplify(Ee.subs(eps, 0)); E1 = ser(Ee, 1); E2 = ser(Ee, 2)
# right-hand sides with respect to g0
gi, G = christ(g0)
def cov1(v):   # nabla_i v_j for a 1-form
    return sp.Matrix(2, 2, lambda i, j: sp.diff(v[j], X[i]) - sum(G[k][i][j]*v[k] for k in range(2)))
def div1(v):   # divergence of a 1-form
    return tr(cov1(v), gi)
def div2(T):   # divergence of a symmetric (0,2) tensor -> 1-form
    out = []
    for j in range(2):
        r = 0
        for l in range(2):
            for i in range(2):
                r += gi[l, i]*(sp.diff(T[i, j], X[l]) - sum(G[q][l][i]*T[q, j] + G[q][l][j]*T[i, q] for q in range(2)))
        out.append(r)
    return out
grad = lambda f: [sp.diff(f, v) for v in X]
dh = div2(h)
hN = [sum(h[i, j]*gi[j, k]*grad(N)[k] for j in range(2) for k in range(2)) for i in range(2)]
rhs1 = div1(dh) + div1(hN)/N
print('first variation: E1 - [div div h + N^-1 div(h grad N)] =', sp.simplify(E1 - rhs1))
gs = grad(s)
term_div = div1([N*gs[i] for i in range(2)])/N
term_h = sum(h[i, j]*gi[i, k]*gs[k]*gi[j, l]*dh[l] for i in range(2) for j in range(2) for k in range(2) for l in range(2))/s
term_g = sum(gi[i, j]*gs[i]*gs[j] for i in range(2) for j in range(2))/(2*s)
rhs2 = s*E0 - term_div - term_h + term_g
print('second variation: E2 - [s E - N^-1 div(N grad s) - h(grad s, div h)/s + |grad s|^2/(2s)] =', sp.simplify(E2 - rhs2))
# Weitzenboeck identity for a trace-free symmetric tensor on a surface:  Lap log|h| = 2 kappa + div( h(div h)/sigma^2 ),  sigma^2 = |h|^2/2
kap0 = sp.simplify(curvature(g0))
hd = [sum(h[i, j]*gi[j, k]*dh[k] for j in range(2) for k in range(2))/s for i in range(2)]
lhsW = lap(g0, sp.log(s)/2)
print('Weitzenboeck: Lap log sigma - 2 kappa - div(h div h / sigma^2) =', sp.simplify(lhsW - 2*kap0 - div1(hd)))
# tau_3 in "square" form (used with Codazzi): d^2/d eps^2 (2 kappa) = -2 kappa sigma^2 - 2 |grad sigma - h(div h)/(2 sigma)|^2 + |div h|^2/2 - 2 div(h div h)
sig = sp.sqrt(s)
v = [sp.diff(sig, X[i]) - hd[i]*sig/2 for i in range(2)]            # h(div h)/(2 sigma) = (h div h / s) * sigma/2
sq = sum(gi[i, j]*v[i]*v[j] for i in range(2) for j in range(2))
dd = sum(gi[i, j]*dh[i]*dh[j] for i in range(2) for j in range(2))
hdd = [sum(h[i, j]*gi[j, k]*dh[k] for j in range(2) for k in range(2)) for i in range(2)]
K2 = ser(2*curvature(ge), 2)
print('square form: (2 kappa)_2 - [-2 kappa s - 2|grad sigma - h div h/(2 sigma)|^2 + |div h|^2/2 - 2 div(h div h)] =',
      sp.simplify(K2 - (-2*kap0*s - 2*sq + dd/2 - 2*div1(hdd))))
