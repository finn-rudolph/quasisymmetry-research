"""Normal form II on U (G != 0): coordinates (psi, F, chi), F a coordinate, free function G(psi,F) = B.grad F,
   unknowns p = |grad psi|^2, n = grad psi . grad F / p as functions of (psi, F, chi):
   g = dpsi^2/p + dchi^2/F + (p/F) (dchi - (F/G)(dF - n dpsi))^2.   u = d_chi."""
import sympy as sp, pickle, time
psi, Fv, chi = sp.symbols('psi F chi', positive=True)
X = [psi, Fv, chi]
p = sp.Function('p')(psi, Fv, chi)
n = sp.Function('n')(psi, Fv, chi)
G = sp.Function('G')(psi, Fv)
def metric(p, n, G):
    e1 = [1/sp.sqrt(p), 0, 0]
    e3 = [0, 0, 1/sp.sqrt(Fv)]
    c = sp.sqrt(p/Fv)
    e2 = [c*Fv*n/G, -c*Fv/G, c]
    g = sp.zeros(3, 3)
    for e in (e1, e2, e3):
        for i in range(3):
            for j in range(3):
                g[i, j] += e[i]*e[j]
    return g.applyfunc(sp.simplify)
if __name__ == '__main__':
    from nf_ricci import ricci
    t0 = time.time()
    g = metric(p, n, G)
    ginv, Gam, Ric = ricci(g, X)
    print('ginv =', ginv)
    print('det g =', sp.simplify(g.det()))
    Ric = Ric.applyfunc(lambda e: sp.factor(sp.together(e)))
    lab = ['psi', 'F', 'chi']
    for i in range(3):
        for j in range(i, 3):
            num, den = sp.fraction(Ric[i, j])
            print('Ric', lab[i], lab[j], 'terms', len(sp.Add.make_args(sp.expand(num))), 'den', sp.factor(den))
    pickle.dump({'g': g, 'ginv': ginv, 'Ric': Ric}, open('swarm/M20/runs/nf2_ricci.pkl', 'wb'))
    print('time', time.time() - t0)
