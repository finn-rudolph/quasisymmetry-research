"""M278. Second-engine check of a point of Sigma (quadratic-first transport with shear), here the closed example of
sigma_closed.py. Engine 2 = X162's Cartesian disk (ACCEPTED, b29712d1) with free shear (plateau=False) and the
quadratic kernel c (u^2 - v^2) + 2 d u v added to the particular beta_2. Six raw P5 rows evaluated with mpmath (50 digits)
on the explicit lambda = 1 conic data. Profiles from engine 1 (quad_shear.py pivots), y polished on F_q = 0.
Also prints the obstruction to the degree-4 radial equation: the resonant part of j2 q R beta_2 is 2 j2 q (c, d) != 0.
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun"); sys.path.insert(0, "swarm/X162")
import mpmath as mp
import sympy as s
import quad_shear as QS
import conic_solve as CSV
import cartesian as C

mp.mp.dps = 50
A_, v_, W_, y_ = s.symbols('A v W y')


def engine2():
    orig = C.data
    def data(top, plateau):
        S, beta, I, G, om = orig(top, plateau)
        g, u, v = C.g, C.u, C.v
        beta = dict(beta); beta[2] = beta[2] + g['c']*(u*u - v*v) + 2*g['d']*u*v
        return S, beta, I, G, om
    C.data = data
    rows = C.raw(4, plateau=False)
    C.data = orig
    return rows


def main(path):
    sol = json.load(open(path))
    rows = engine2()
    f = QS.Conic(True)
    f.add(2); f.add(3)
    f.auto("b11 b20 b02 pp c21 c30 c12 I4 a2C b2C")
    f.add(4)
    f.auto("e31 e13 e22 e40 e04 pp2")
    j2s = s.Symbol('j2')
    c42 = s.together(CSV.expr(f, f.eqs[('C42', 0, 0)], 1)).as_numer_denom()[0]
    j2e = s.solve(c42, j2s)[0]
    names = ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'e40', 'e31', 'e22', 'e13', 'e04', 'I4', 'pp', 'pp2', 'a2C', 'b2C')
    ex = {nm: s.lambdify((A_, v_, W_), CSV.expr(f, f.sub[nm], 1).subs(j2s, j2e).subs(s.Symbol('c03'), 0), 'mpmath') for nm in names}
    j2f = s.lambdify((A_, v_, W_), j2e, 'mpmath')
    Av, vv = mp.mpf(repr(sol['A'])), mp.mpf(repr(sol['v']))
    Fq = (A_**2 - 1)*(4*y_**2*v_**2*(3*A_*v_**2 + A_ - 2*v_) + 2*y_*(4*v_**2 - 1)) - 3*A_ + 8*v_
    yy = mp.findroot(s.lambdify(y_, Fq.subs({A_: Av, v_: vv}), 'mpmath'), mp.mpf(repr(sol['W']))**2)
    Wv = mp.sqrt(yy)
    subs = {nm: ex[nm](Av, vv, Wv) for nm in names}
    j2 = j2f(Av, vv, Wv)
    print(f"point of Sigma: A={mp.nstr(Av,17)} v={mp.nstr(vv,17)} W={mp.nstr(Wv,25)} j2={mp.nstr(j2,15)} V=b2C={mp.nstr(subs['b2C'],15)} "
          f"a2C={mp.nstr(subs['a2C'],5)} pp={mp.nstr(subs['pp'],15)} pp2={mp.nstr(subs['pp2'],12)}")
    for nm in ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'e40', 'e31', 'e22', 'e13', 'e04', 'I4'):
        print(f"   {nm} = {mp.nstr(subs[nm], 15)}")
    pair = mp.mpc(subs.pop('a2C'), subs.pop('b2C'))
    subs.update(c03=mp.mpf(0), j2=j2)
    n = Wv; I2 = Wv*vv
    rt = mp.sqrt(Av*Av - 1)
    K = lambda t: Av + rt*mp.cos(2*Wv*t)
    kf = lambda t: mp.sqrt(K(t))
    dk = lambda t: mp.diff(kf, t)
    xf = lambda t: -n*dk(t)/(Wv*kf(t))
    pf = lambda t: dk(t)/kf(t) + xf(t)
    Tf = lambda t: Wv*(vv - 1/K(t)) - I2 + n/K(t)
    worst = mp.mpf(0)
    for s0 in (mp.mpf('0.3'), mp.mpf('1.7'), mp.mpf('2.9')):
        env = dict(subs)
        k0 = kf(s0)
        env.update(k=k0, ki=1/k0, nu=n, ni=1/n, x=xf(s0), I2=I2)
        tp = mp.taylor(pf, s0, 9); tT = mp.taylor(Tf, s0, 9)
        for i in range(10):
            env[f"P{i}"] = tp[i]*mp.factorial(i); env[f"T{i}"] = tT[i]*mp.factorial(i)
        osc = pair*mp.mpc(K(s0) - Av, -k0*dk(s0)/Wv)
        env.update(c=osc.real, d=osc.imag)
        for key, fpoly in rows.items():
            tot = mp.mpf(0); size = mp.mpf(0)
            for mon, cf in fpoly.to_dict().items():
                term = mp.mpf(int(cf.p))/int(cf.q)
                for name, e in zip(C.names, mon):
                    if e: term *= env.get(name, mp.mpf(0))**int(e)
                tot += term; size = max(size, abs(term))
            print(f"      s={mp.nstr(s0,3)} {key}: residual {mp.nstr(tot, 5)}  (largest term {mp.nstr(size, 5)})")
            worst = max(worst, abs(tot)/max(size, 1))
    print("worst relative residual:", mp.nstr(worst, 5))
    assert worst < mp.mpf(10)**(-30)
    print("PASS: X162's six raw P5 rows vanish at this point of Sigma (50 digits)")
    print("degree-4 radial equation: resonant source j2 * q * R(pair) has amplitude 2*j2*|V|*sqrt(A^2-1) =",
          mp.nstr(2*j2*abs(pair)*rt, 12), "(nonzero: no periodic beta_4 exists)")


if __name__ == '__main__':
    main(sys.argv[1])
