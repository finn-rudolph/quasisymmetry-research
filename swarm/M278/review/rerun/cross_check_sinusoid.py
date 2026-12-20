"""M278. Second-engine check of the sinusoid rows (levels 2 and 3).

Engine 1 = sinusoid.py (X87 recurrence on the sinusoid ring), engine 2 = X162's Cartesian disk (ACCEPTED b29712d1)
with free shear, evaluated with mpmath (50 digits) on the explicit data
    T = e/2 + R cos(n l),  Z = R sin(n l),  R^2 = e^2/4 + e M,  e = 1 - c^2,
    K = (T^2 - T - M)/(M c),  x = n (T - 1) Z/(T^2 - T - M),  tau as printed by sinusoid.py.
At a real point of the level-2 surface {G1 = G2 = 0} with the profile constants solved by sinusoid_solve.py:
  (a) Q2 must vanish in engine 2;
  (b) C32 and Q3 must agree between the engines, and are NOT zero (the level-3 constraints fail).
"""
import sys
import json
sys.path.insert(0, "swarm/X162")
import mpmath as mp
import sympy as s
import cartesian as C

mp.mp.dps = 50
c_, M_, n_, I2_ = s.symbols('c M n I2')
eqs = json.load(open('swarm/M278/review/rerun/sinusoid_eqs_2,3,4_13.json'))
sol = json.load(open('swarm/M278/review/rerun/sinusoid_solved_2,3,4_13.json'))
names = eqs['names']
env0 = {nm: s.Symbol(nm) for nm in names}
env0.update(ci=1/c_, Mi=1/M_, ni=1/n_, c=c_, M=M_, n=n_, I2=I2_)

G1 = s.sympify(sol['rem']['Q2 0 0 0 1'])
G2 = s.sympify(sol['rem']['Q2 0 0 1 0'])
g1 = s.lambdify((c_, M_, n_, I2_), G1, 'mpmath')
g2 = s.lambdify((c_, M_, n_, I2_), G2/n_**2, 'mpmath')


def real_arc(cv, Mv):
    e = 1 - cv*cv
    R2 = e*e/4 + e*Mv
    if R2 <= 0:
        return False
    R = mp.sqrt(R2)
    for j in range(201):
        T = e/2 + R*mp.cos(mp.pi*j/200)
        if (T*T - T - Mv)/(Mv*cv) <= 0:
            return False
    return True


def find_point():
    for cv, Mv in [(2, '1/2'), (2, '1/4'), (3, '1/2'), ('3/2', '1/3'), ('1/2', -1), ('1/2', '-1/2'), ('1/3', -2),
                   (-2, '-1/2'), (-2, -1), ('-1/2', 1), ('-1/2', 2), (-3, -1), ('3/2', '1/10'), (4, 1), ('1/2', -3)]:
        cv, Mv = mp.mpf(s.Rational(cv).p)/s.Rational(cv).q, mp.mpf(s.Rational(Mv).p)/s.Rational(Mv).q
        if not real_arc(cv, Mv):
            continue
        for n0 in ('0.3', '0.7', '1.5', '3'):
            for r0 in ('-2', '-0.5', '0.3', '1', '3'):
                try:
                    nv, Iv = mp.findroot(lambda a, b: (g1(cv, Mv, a, b), g2(cv, Mv, a, b)),
                                         (mp.mpf(n0), mp.mpf(n0)*mp.mpf(r0)))
                except Exception:
                    continue
                if abs(mp.im(nv)) + abs(mp.im(Iv)) == 0 and nv > mp.mpf('0.01'):
                    return cv, Mv, mp.re(nv), mp.re(Iv)
    raise SystemExit('no real point found on the level-2 surface in the trial list')


cv, Mv, nv, Iv = find_point()
print(f'point of the level-2 surface: c={cv} M={Mv} n={mp.nstr(nv, 25)} I2={mp.nstr(Iv, 25)}')
print('   G1, G2 =', mp.nstr(g1(cv, Mv, nv, Iv), 5), mp.nstr(g2(cv, Mv, nv, Iv), 5))
prof = {}
for nm in ('b11', 'b20', 'b02', 'pp', 'c21', 'c30', 'c12', 'I4', 'j2'):
    e = s.sympify(sol['sol'][nm]).subs(s.Symbol('c03'), 0)
    prof[nm] = s.lambdify((c_, M_, n_, I2_), e, 'mpmath')(cv, Mv, nv, Iv)*mp.mpf(1)
    print(f'   {nm} = {mp.nstr(prof[nm], 20)}')

e = 1 - cv*cv
R = mp.sqrt(e*e/4 + e*Mv)
Tf = lambda l: e/2 + R*mp.cos(nv*l)
Zf = lambda l: R*mp.sin(nv*l)
N0 = lambda l: Tf(l)**2 - Tf(l) - Mv
Kf = lambda l: N0(l)/(Mv*cv)
kf = lambda l: mp.sqrt(Kf(l))
xf = lambda l: nv*(Tf(l) - 1)*Zf(l)/N0(l)
tauf = lambda l: (-Tf(l)*cv*nv/2 - cv*Mv*nv)/N0(l) + (Tf(l) - 1)*(cv - 1/cv)*nv/(4*Mv) + Iv
pf = lambda l: mp.diff(kf, l)/kf(l) + xf(l)
yf = lambda l: tauf(l) - Iv + nv/Kf(l)

rows2 = {k: v for k, v in C.raw(4, plateau=False).items() if k in ('Q2', 'C32', 'Q3')}
worst_q2, worst_diff, least_l3 = mp.mpf(0), mp.mpf(0), mp.inf
for l0 in (mp.mpf('0.37'), mp.mpf('1.21'), mp.mpf('2.6')):
    k0 = kf(l0)
    ric = mp.diff(xf, l0) - (xf(l0)**2 + nv**2*(1 - 1/Kf(l0)**2) + 2*nv*yf(l0)/Kf(l0))
    env = dict(prof)
    env.update(k=k0, ki=1/k0, nu=nv, ni=1/nv, x=xf(l0), I2=Iv, c03=mp.mpf(0))
    tp, ty = mp.taylor(pf, l0, 7), mp.taylor(yf, l0, 7)
    for i in range(8):
        env[f'P{i}'] = tp[i]*mp.factorial(i)
        env[f'T{i}'] = ty[i]*mp.factorial(i)
    val2 = {}
    for key, poly in rows2.items():
        tot = mp.mpf(0)
        for mon, cf in poly.to_dict().items():
            term = mp.mpf(int(cf.p))/int(cf.q)
            for name, ex in zip(C.names, mon):
                if ex:
                    term *= env.get(name, mp.mpf(0))**int(ex)
            tot += term
        val2[key] = tot
    # engine 1: sum of coefficient equations times the basis monomials
    num = dict(prof)
    num.update(c=cv, M=Mv, n=nv, I2=Iv, ci=1/cv, Mi=1/Mv, ni=1/nv, c03=mp.mpf(0))
    basis = dict(z=Zf(l0), k=k0, Di=1/N0(l0), T=Tf(l0))
    val1 = {}
    for key, txt in eqs['eqs'].items():
        row, i, j, a, b = key.split()
        if row not in ('Q2', 'C32', 'Q3'):
            continue
        expr = s.sympify(txt.replace('^', '**'), locals=env0)
        fs = sorted(expr.free_symbols, key=str)
        co = s.lambdify(fs, expr, 'mpmath')(*[{'c': cv, 'M': Mv, 'n': nv, 'I2': Iv}.get(str(t), num.get(str(t), mp.mpf(0))) for t in fs])
        val1[row] = val1.get(row, mp.mpf(0)) + co*basis['z']**int(i)*basis['k']**int(j)*basis['Di']**int(a)*basis['T']**int(b)
    print(f'l={mp.nstr(l0, 3)}: Riccati defect of the data {mp.nstr(ric, 3)}')
    for row in ('Q2', 'C32', 'Q3'):
        print(f'      {row}: engine 2 = {mp.nstr(val2[row], 20)}   engine 1 = {mp.nstr(val1[row], 20)}   '
              f'difference {mp.nstr(val2[row] - val1[row], 3)}')
        worst_diff = max(worst_diff, abs(val2[row] - val1[row]))
    worst_q2 = max(worst_q2, abs(val2['Q2']))
    least_l3 = min(least_l3, max(abs(val2['C32']), abs(val2['Q3'])))
print('worst |Q2| in engine 2:', mp.nstr(worst_q2, 3), '; worst engine difference:', mp.nstr(worst_diff, 3),
      '; least max(|C32|,|Q3|):', mp.nstr(least_l3, 5))
assert worst_q2 < mp.mpf(10)**(-30) and worst_diff < mp.mpf(10)**(-30) and least_l3 > mp.mpf(10)**(-6)
print('PASS: engines agree on the sinusoid; Q2 = 0 on the level-2 surface; the level-3 rows do not vanish there')
