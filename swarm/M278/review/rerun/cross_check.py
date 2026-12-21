"""M278. Second-engine check of Gamma_3 (and of the two lambda = 4/3 points).

Engine 1 (conic_solve.py / conic_solve43.py): X87's recurrence on the conic ring, pivots, F_s = G_s = 0.
Engine 2 (here): X162's Cartesian disk (swarm/X162/cartesian.py, ACCEPTED in b29712d1) with free shear and the cubic
kernel, as in brief/cubic_shear.py: six raw P5 rows as free-jet polynomials. They are evaluated numerically
(mpmath, 50 digits) on the explicit conic data at a point of the solution set, at several arclengths.
The jets D^i p, D^i T come from Taylor coefficients of the explicit functions, not from engine 1.
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun"); sys.path.insert(0, "swarm/X162")
import mpmath as mp
import sympy as s
from flint import fmpq
import conic_shear as CS
import conic_solve as CSV
import cartesian as C

mp.mp.dps = 50
A_, v_, W_ = s.symbols('A v W')


def engine2():
    orig = C.data
    def data(top, plateau):
        S, beta, I, G, om = orig(top, plateau)
        g, q, u, v = C.g, C.q, C.u, C.v
        ker3 = q*(g['a3']*u + g['b3']*v) + g['c3']*(u**3 - 3*u*v*v) + g['d3']*(3*u*u*v - v**3)
        beta = dict(beta); beta[3] = beta[3] + ker3
        return S, beta, I, G, om
    C.data = data
    rows = C.raw(4, plateau=False)
    C.data = orig
    return rows


def polish(F, G, A0, v0, y0):
    Ff = s.lambdify((A_, s.Symbol('v'), s.Symbol('y')), F, 'mpmath')
    Gf = s.lambdify((A_, s.Symbol('v'), s.Symbol('y')), G, 'mpmath')
    sol = mp.findroot(lambda vv, yy: (Ff(A0, vv, yy), Gf(A0, vv, yy)), (v0, y0))
    return sol[0], sol[1]


def evaluate(rows, lam, index, Av, vv, Wv, subs, pair):
    """subs: profile name -> mp value; pair: (aC, bC)."""
    n = lam*Wv
    I2 = Wv*(vv + (lam - 1)*Av)
    rt = mp.sqrt(Av*Av - 1)
    K = lambda t: Av + rt*mp.cos(2*Wv*t)
    kf = lambda t: mp.sqrt(K(t))
    dk = lambda t: mp.diff(kf, t)
    sig = lambda t: dk(t)/(Wv*kf(t))
    xf = lambda t: -n*sig(t)
    pf = lambda t: dk(t)/kf(t) + xf(t)
    Tf = lambda t: Wv*(vv - 1/K(t)) - I2 + n/K(t)
    worst = mp.mpf(0)
    for s0 in (mp.mpf('0.3'), mp.mpf('1.7')):
        env = dict(subs)
        k0 = kf(s0)
        env.update(k=k0, ki=1/k0, nu=n, ni=1/n, x=xf(s0), I2=I2)
        tp = mp.taylor(pf, s0, 9); tT = mp.taylor(Tf, s0, 9)
        for i in range(10):
            env[f"P{i}"] = tp[i]*mp.factorial(i)
            env[f"T{i}"] = tT[i]*mp.factorial(i)
        xi, eta = K(s0) - Av, -k0*dk(s0)/Wv
        Z = mp.mpc(xi, eta)**int(lam*index/2)
        osc = mp.mpc(*pair)*Z
        a, b = osc.real, osc.imag
        if index == 1:
            env.update(a3=a, b3=b, c3=0, d3=0)
        else:
            env.update(a3=0, b3=0, c3=a, d3=b)
        # Riccati check of the explicit data
        ric = mp.diff(xf, s0) - (xf(s0)**2 + n*n*(1 - k0**-4) + 2*n*Tf(s0)/k0**2)
        assert abs(ric) < mp.mpf(10)**(-30), ric
        for key, f in rows.items():
            tot = mp.mpf(0); size = mp.mpf(0)
            for mon, c in f.to_dict().items():
                term = mp.mpf(int(c.p))/int(c.q)
                for name, e in zip(C.names, mon):
                    if e:
                        term *= env.get(name, mp.mpf(0))**int(e)
                tot += term; size = max(size, abs(term))
            print(f"      s={mp.nstr(s0,3)} {key}: residual {mp.nstr(tot, 5)}  (largest term {mp.nstr(size, 5)})")
            worst = max(worst, abs(tot)/max(size, 1))
    return worst


def main():
    rows = engine2()
    print("engine 2 rows:", {k: len(f) for k, f in rows.items()})
    # lambda = 2, index one: Gamma_3
    f, out = CSV.main([1])
    F = s.together(out[('Q3', -2, 0)]).as_numer_denom()[0].subs(W_, s.sqrt(s.Symbol('y')))
    G = s.together(out[('Q4', -2, 0)]).as_numer_denom()[0].subs(W_, s.sqrt(s.Symbol('y')))
    names = [nm for nm in ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'e40', 'e31', 'e22', 'e13', 'e04', 'I4', 'pp', 'pp2', 'j2', 'aC', 'bC')]
    ex = {nm: s.lambdify((A_, s.Symbol('v'), W_), CSV.expr(f, f.sub[nm]).subs(s.Symbol('c03'), 0), 'mpmath') for nm in names}
    pts = json.load(open('swarm/M278/review/rerun/curve_points.json'))
    picks = []
    for target in (1.35, 2.25, 3.2):     # one point on each of the three branches seen
        cand = min(pts, key=lambda r: abs(r['A'] - target))
        picks.append(cand)
    for cand in picks:
        A0 = mp.mpf(repr(cand['A']))
        vv, yy = polish(F, G, A0, cand['v'], cand['W']**2)
        Wv = mp.sqrt(yy)
        subs = {nm: ex[nm](A0, vv, Wv) for nm in names}
        print(f"Gamma_3 point A={mp.nstr(A0,12)} v={mp.nstr(vv,20)} W={mp.nstr(Wv,20)} j2={mp.nstr(subs['j2'],12)} "
              f"pp={mp.nstr(subs['pp'],12)} bC={mp.nstr(subs['bC'],12)}")
        pair = (subs.pop('aC'), subs.pop('bC'))
        subs['c03'] = mp.mpf(0)
        worst = evaluate(rows, 2, 1, A0, vv, Wv, subs, pair)
        print("   worst relative residual:", mp.nstr(worst, 5))
        assert worst < mp.mpf(10)**(-30)
    print("PASS: X162's Cartesian rows vanish on Gamma_3 points (50 digits)")


if __name__ == '__main__':
    main()
