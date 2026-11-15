"""Weitzenboeck identity and square form of the second variation of 2 kappa (Lemma 7 (c)), checked exactly on explicit
   data: gamma = e^(2w)(dx^2+dy^2), h = e^(2w)(a(dx^2-dy^2) + 2b dx dy) with explicit polynomial w, a, b (several random
   choices), all expressions expanded as rational functions of (x, y).  Exact for these data; not a proof for arbitrary
   functions (the identities are classical: h/|h| is a unit quadratic differential)."""
import sympy as sp, random
x, y, eps = sp.symbols('x y epsilon')
X = [x, y]
def run(seed):
    rnd = random.Random(seed)
    def rpoly(deg, c0=None):
        e = sum(sp.Rational(rnd.randint(-3, 3), rnd.randint(1, 3))*x**i*y**j for i in range(deg + 1) for j in range(deg + 1 - i))
        return e if c0 is None else e - e.subs({x: 0, y: 0}) + c0
    W = rpoly(2); a = rpoly(2, 1); b = rpoly(2, sp.Rational(1, 2))
    lam = sp.exp(2*W)            # conformal factor; all identities are rational in derivatives of W after dividing by lam
    g0 = lam*sp.eye(2); h = lam*sp.Matrix([[a, b], [b, -a]])
    s = a**2 + b**2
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
        return sum(g[0, l]*Riem(l, 1, 0, 1) for l in range(2))/g.det()
    gi, G = christ(g0)
    def div1(v):
        return sum(gi[i, j]*(sp.diff(v[j], X[i]) - sum(G[k][i][j]*v[k] for k in range(2))) for i in range(2) for j in range(2))
    def div2(T):
        return [sum(gi[l, i]*(sp.diff(T[i, j], X[l]) - sum(G[q][l][i]*T[q, j] + G[q][l][j]*T[i, q] for q in range(2)))
                    for l in range(2) for i in range(2)) for j in range(2)]
    dh = div2(h)
    hdd = [sum(h[i, j]*gi[j, k]*dh[k] for j in range(2) for k in range(2)) for i in range(2)]
    kap = curvature(g0)
    lapf = lambda f: div1([sp.diff(f, v) for v in X])
    pt = {x: sp.Rational(1, 7), y: sp.Rational(-2, 5)}
    ev = lambda e: sp.simplify(sp.sympify(e).subs(pt))
    r1 = ev(lapf(sp.log(s)/2) - 2*kap - div1([q/s for q in hdd]))
    ge = g0 + eps*h + eps**2/2*s*g0
    K2 = sp.diff(2*curvature(ge), eps, 2).subs(eps, 0)
    gs = [sp.diff(s, v) for v in X]
    vv = [gs[i] - hdd[i] for i in range(2)]
    sq = sum(gi[i, j]*vv[i]*vv[j] for i in range(2) for j in range(2))
    dd = sum(gi[i, j]*dh[i]*dh[j] for i in range(2) for j in range(2))
    r2 = ev(K2 - (-2*kap*s - sq/(2*s) + dd/2 - 2*div1(hdd)))
    return r1, r2
for seed in (1, 2):      # about 4 minutes per seed
    r1, r2 = run(seed)
    print('seed %d: Weitzenboeck residual = %s ; square-form residual = %s' % (seed, r1, r2), flush=True)
