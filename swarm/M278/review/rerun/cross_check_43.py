"""M278. Second-engine check of the two real lambda = 4/3 points (index-three cubic pair, free shear).

Engine 1: conic_shear.build(4/3, [3]) with the pivots of conic_solve43.py. The points of res43.py (12 digits) are
polished with mpmath (50 digits) on the three generators Q3[-2,0], Q4[-2,0], Q4[0,0]; then ALL remaining engine-1
equations are evaluated there, and X162's six raw P5 rows (engine 2, cubic kernel) on the explicit conic data.
"""
import sys
sys.path.insert(0, "swarm/M278/review/rerun"); sys.path.insert(0, "swarm/X162")
import mpmath as mp
import sympy as s
from flint import fmpq
import conic_shear as CS
import conic_solve as CSV
import cross_check as CC
import cartesian as C

mp.mp.dps = 50
A_, v_, W_ = s.symbols('A v W')
LAM = s.Rational(4, 3)
POINTS = [(1.00008024386, 0.372188491660, 6.82590857371), (2.09728605032, 0.792792474799, 0.0828398728826)]


def evaluate(rows, Av, vv, Wv, subs, pair):
    lam = mp.mpf(4)/3
    n = lam*Wv
    I2 = Wv*(vv + Av/3)
    rt = mp.sqrt(Av*Av - 1)
    K = lambda t: Av + rt*mp.cos(2*Wv*t)
    kf = lambda t: mp.sqrt(K(t))
    dk = lambda t: mp.diff(kf, t)
    xf = lambda t: -n*dk(t)/(Wv*kf(t))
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
        osc = mp.mpc(*pair)*mp.mpc(K(s0) - Av, -k0*dk(s0)/Wv)**2      # index 3: Z^(3 lambda/2) = Z^2
        env.update(a3=0, b3=0, c3=osc.real, d3=osc.imag)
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
    rows = CC.engine2()
    f = CS.build(fmpq(4, 3), [3])
    f.pivot(('Q2', -2, 0), 'j2')
    for key, name in [(('C43', 4, 0), 'a3C'), (('C42', 4, 0), 'b3C'), (('C43', 0, 0), 'e13'),
                      (('C42', 1, 1), 'e31'), (('C43', 1, 1), 'e04'), (('C42', 0, 0), 'pp2'),
                      (('C42', 2, 0), 'e22'), (('Q4', 2, 0), 'e40')]:
        f.pivot(key, name)
    rem = {key: s.lambdify((A_, v_, W_), CSV.expr(f, val, LAM), 'mpmath') for key, val in f.eqs.items()}
    print('remaining engine-1 equations:', sorted(rem))
    gens = [rem[('Q3', -2, 0)], rem[('Q4', -2, 0)], rem[('Q4', 0, 0)]]
    names = ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'e40', 'e31', 'e22', 'e13', 'e04', 'I4', 'pp', 'pp2', 'j2', 'a3C', 'b3C')
    ex = {nm: s.lambdify((A_, v_, W_), CSV.expr(f, f.sub[nm], LAM).subs(s.Symbol('c03'), 0), 'mpmath') for nm in names}
    for A0, v0, y0 in POINTS:
        sol = mp.findroot(lambda a, b, c: [g(a, b, c) for g in gens], (mp.mpf(A0), mp.mpf(v0), mp.sqrt(mp.mpf(y0))))
        Av, vv, Wv = sol[0], sol[1], sol[2]
        print(f"point: A={mp.nstr(Av, 30)} v={mp.nstr(vv, 30)} y=W^2={mp.nstr(Wv**2, 30)}")
        print(f"   moved from the 12-digit input by {mp.nstr(abs(Av - A0), 3)}, {mp.nstr(abs(vv - v0), 3)}, {mp.nstr(abs(Wv**2 - y0), 3)}")
        worst1 = max(abs(g(Av, vv, Wv)) for g in rem.values())
        print('   largest of ALL remaining engine-1 equations:', mp.nstr(worst1, 5))
        assert worst1 < mp.mpf(10)**(-35)
        subs = {nm: ex[nm](Av, vv, Wv)*mp.mpf(1) for nm in names}
        print('   ' + ' '.join(f"{nm}={mp.nstr(subs[nm], 12)}" for nm in ('j2', 'pp', 'pp2', 'I4', 'a3C', 'b3C', 'b20', 'b02', 'c30', 'c12')))
        pair = (subs.pop('a3C'), subs.pop('b3C'))
        subs['c03'] = mp.mpf(0)
        worst = evaluate(rows, Av, vv, Wv, subs, pair)
        print('   worst relative residual in engine 2:', mp.nstr(worst, 5))
        assert worst < mp.mpf(10)**(-30)
    print("PASS: both lambda = 4/3 points solve all engine-1 equations and X162's six raw P5 rows (50 digits)")


if __name__ == '__main__':
    main()
