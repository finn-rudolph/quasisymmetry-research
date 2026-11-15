"""Normal form of vacuum class (b): coordinates (psi, chi, t), unit Jacobian,
   g = dchi^2/F + dpsi^2/p + (p/F) (dchi - F dt + F mu dpsi)^2,  F = F(psi,t), p, mu functions of (psi,chi,t).
   Computes the Ricci tensor symbolically and pickles it."""
import sympy as sp, pickle, sys, time
psi, chi, t = sp.symbols('psi chi t', real=True)
X = [psi, chi, t]
p = sp.Function('p')(psi, chi, t)
mu = sp.Function('mu')(psi, chi, t)
F = sp.Function('F')(psi, t)

def metric(p, mu, F):
    # coframe coefficients in (dpsi, dchi, dt)
    e1 = [1/sp.sqrt(p), 0, 0]
    e2 = [sp.sqrt(p/F)*F*mu, sp.sqrt(p/F), -sp.sqrt(p/F)*F]
    e3 = [0, 1/sp.sqrt(F), 0]
    g = sp.zeros(3, 3)
    for e in (e1, e2, e3):
        for i in range(3):
            for j in range(3):
                g[i, j] += e[i]*e[j]
    return g.applyfunc(sp.simplify)

def ricci(g, X):
    n = 3
    ginv = g.inv().applyfunc(sp.simplify)
    Gam = [[[0]*n for _ in range(n)] for _ in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(i, n):
                s = 0
                for l in range(n):
                    s += ginv[k, l]*(sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l]))
                Gam[k][i][j] = Gam[k][j][i] = sp.together(s/2)
    Ric = sp.zeros(n, n)
    for i in range(n):
        for j in range(i, n):
            s = 0
            for k in range(n):
                s += sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j])
                for l in range(n):
                    s += Gam[k][k][l]*Gam[l][i][j] - Gam[k][j][l]*Gam[l][i][k]
            Ric[i, j] = Ric[j, i] = sp.together(s)
    return ginv, Gam, Ric

if __name__ == '__main__':
    t0 = time.time()
    g = metric(p, mu, F)
    print('g =', g)
    print('det g =', sp.simplify(g.det()))
    ginv, Gam, Ric = ricci(g, X)
    print('ginv =', ginv)
    Ric = Ric.applyfunc(lambda e: sp.factor(sp.together(e)))
    for i in range(3):
        for j in range(i, 3):
            num, den = sp.fraction(Ric[i, j])
            print('Ric', i, j, 'terms', len(sp.Add.make_args(sp.expand(num))), 'den', sp.factor(den))
    pickle.dump({'g': g, 'ginv': ginv, 'Ric': Ric}, open('swarm/M20/runs/nf_ricci.pkl', 'wb'))
    print('time', time.time()-t0)
