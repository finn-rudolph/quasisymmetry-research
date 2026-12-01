"""Item 3: Prop 7.14 (second order at frequency 2 nu, a_G = 0, exceptional constants), the resultant of Phi and Q_nu,
positivity of R, and an exact/high-precision rank check at one exceptional point. Independent referee code.
Reuses the setup part of linear.py (rings, circle values, first-order perturbation)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, 'linear.py')).read().split('# ================= C3 row and kernel')[0]
exec(src)
import mpmath as mp

A2, Bb2 = w['A2'], w['Bb2']
aFv = w['aF']
# kernel vector of the C3 row at aG = 0, normalisation of Props 7.11/7.13: (A, Bb) = t (2 Gam aF - k0 nu/2, 2 Gam aF + k0 nu/2)
vA = n2(2 * Gam * aFv - q(1, 2) * k0 * nu)
vB = n2(2 * Gam * aFv + q(1, 2) * k0 * nu)
d1v = {x: subsR2(d1[x], {'A': vA, 'Bb': vB}) for x in F}
# second-order perturbation at e^{2 i nu s} (limit derivation K' = -2 Kb Q, G' = -2 Gb Q)
Q2 = n2((-2 * I * nu * A2 + I * nu * vA * vB * k0i) * k0i * q(1, 2))
Qb2 = n2((-2 * I * nu * Bb2 + I * nu * vA * vB * k0i) * k0i * q(1, 2))
G2 = n2((-2 * gamb * Q2 + I * nu * gam * vA * vB * k0i ** 2) * (-I * nui * q(1, 2)))
Gb2 = n2((-2 * gam * Qb2 + I * nu * gamb * vA * vB * k0i ** 2) * (-I * nui * q(1, 2)))
d2 = {'K': A2, 'Kb': Bb2, 'u': n2(vA ** 2 * k0i ** 3 - A2 * k0i ** 2), 'ub': n2(vB ** 2 * k0i ** 3 - Bb2 * k0i ** 2),
      'G': G2, 'Gb': Gb2}
for j in range(6):
    d2[Qn[j]] = n2((2 * I * nu) ** j * Q2)
    d2[Qbn[j]] = n2((2 * I * nu) ** j * Qb2)
# check of the second-order fields against the limit derivation, at e^{2 i nu s}:
#   K2' + 2 k0 Q2 + 2 Kb1 Q1 = 0 and G2' + 2 gamb Q2 + 2 Gb1 Q1 = 0
check('second-order Q2 satisfies K2\' = -2(k0 Q2 + Kb1 Q1)', n2(2 * I * nu * A2 + 2 * k0 * Q2 + 2 * d1v['Kb'] * d1v['Q0']).is_zero())
check('second-order G2 satisfies G2\' = -2(gamb Q2 + Gb1 Q1)', n2(2 * I * nu * G2 + 2 * gamb * Q2 + 2 * d1v['Gb'] * d1v['Q0']).is_zero())

zero_aG = {'aG': R2.zero, 'al0': R2.zero}


def second(p):
    r = R2.zero
    for x in F:
        px = p.derivative(x)
        if px.is_zero():
            continue
        r = r + at_circle(px) * d2[x]
        for y in F:
            pxy = px.derivative(y)
            if pxy.is_zero():
                continue
            r = r + q(1, 2) * at_circle(pxy) * d1v[x] * d1v[y]
    return subsR2(n2(r), zero_aG)


names6 = ['D0I3', 'E3', 'E1', 'Eb1', 'E2', 'Eb2']
rows = {}
for nm in names6 + ['C3_0']:
    p = polys[nm]
    s2 = second(p)
    rA2, rB2 = s2.derivative('A2'), s2.derivative('Bb2')
    S = n2(s2 - rA2 * A2 - rB2 * Bb2)
    assert not R2.has(S, 'A2') and not R2.has(S, 'Bb2')
    r1 = subsR2(lin(p), zero_aG)
    rA1, rB1 = coefAB(r1)
    at2 = {'nu': n2(2 * nu), 'nui': n2(q(1, 2) * w['nui'])}
    ok = rA2 == subsR2(rA1, at2) and rB2 == subsR2(rB1, at2)
    check(f'7.14: second-order row of {nm} = first-order row at 2 nu', ok)
    absent = [x for x in ['aFF', 'eta'] if R2.has(s2, x) or R2.has(r1, x)]
    check(f'7.14: {nm} at aG = 0: aFF, eta do not occur (orders 1, 2)', not absent, str(absent))
    rows[nm] = (rA2, rB2, S)


def det3(r1_, r2_, r3_):
    (a, b, c), (d, e, f), (g, h, i) = r1_, r2_, r3_
    return n2(a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g))


a_ = sp.Symbol('a', real=True)
Qpoly = lambda y: 384 * y ** 2 + (64 * k0s ** 2 * nus ** 2 - 16 * nus ** 4) * y + k0s ** 2 * nus ** 6
QP = sp.Poly(Qpoly(a_ ** 2), a_)
N = nus ** 4 * (18 * nus ** 4 + sp.Rational(667, 8) * k0s ** 2 * nus ** 2 - sp.Rational(325, 16) * k0s ** 4)
D = 288 * nus ** 6 - 250 * k0s ** 2 * nus ** 4 - 4086 * k0s ** 4 * nus ** 2 + 754 * k0s ** 6
Phi = k0s ** 2 * N - a_ ** 2 * D
exc = {aFFFs: 3 * a_ ** 2 * (Gs ** 2 + grs ** 2) / (Gs ** 2 * k0s ** 2),
       dFGs: grs * nus ** 2 * (48 * a_ ** 2 - k0s ** 2 * nus ** 2) / (32 * Gs ** 3 * a_ * k0s),
       dGGs: -nus ** 2 * (48 * a_ ** 2 - k0s ** 2 * nus ** 2) / (32 * Gs ** 3 * a_)}
# the exceptional constants found by linear.py (asserted equal here)
import pickle
fo = pickle.load(open(os.path.join(HERE, 'first_order.pkl'), 'rb'))['solx']
for k_, v_ in exc.items():
    assert sp.simplify(sp.sympify(fo[str(k_)], locals={**SY, 'a': a_}) - v_) == 0, k_


def red(expr):
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    return sp.Poly(sp.expand(num), a_).rem(QP).as_expr(), den


expected = {'E1': -4 * nus ** 8, 'Eb1': 4 * nus ** 8, 'E2': sp.Rational(2, 3) * sp.I * nus ** 8 / k0s ** 3,
            'Eb2': sp.Rational(2, 3) * sp.I * nus ** 8 / k0s ** 3}
mins = {}
for third in ['E1', 'Eb1', 'E2', 'Eb2']:
    m = det3(rows['D0I3'], rows['E3'], rows[third])
    msp = to_sp(m).subs({aFs: a_ / Gs}).subs(exc)
    rnum, den = red(msp)
    target_num, target_den = red(Phi * den)   # Phi*den reduced; den may contain a
    c = sp.factor(sp.cancel(rnum / target_num))
    free = c.free_symbols & {a_, grs, Gs}
    mins[third] = c
    check(f'7.14: minor (D0I3, E3, {third}) = c * Phi mod Q_nu(a^2), c free of a, gr, Gam', not free, f'c = {c}')
    print(f'      lane: {expected[third]} * Phi;  ratio mine/lane = {sp.factor(sp.cancel(c / expected[third]))}', flush=True)
# also with the row of C3 (= 2 k0^4 D0I3) in place of D0I3, for the record
m = det3(rows['C3_0'], rows['E3'], rows['E1'])
rnum, den = red(to_sp(m).subs({aFs: a_ / Gs}).subs(exc))
for third in ['E1', 'Eb1', 'E2', 'Eb2']:
    m = det3(rows['C3_0'], rows['E3'], rows[third])
    rnum, den = red(to_sp(m).subs({aFs: a_ / Gs}).subs(exc))
    c = sp.factor(sp.cancel(rnum / red(Phi * den)[0]))
    check(f'7.14 with the row of M3 = C3 = 2|K|^4 D0I3: minor (M3, E3, {third}) = lane value * Phi mod Q_nu', sp.simplify(c - expected[third]) == 0, f'c = {c}')

# ---------------- resultant and positivity ----------------
x_, u_ = sp.symbols('x u')
Rx = 1714176 * x_ ** 4 + 3602688 * x_ ** 3 - 7925328 * x_ ** 2 + sp.Rational(7153887, 2) * x_ - 411684
lhs = sp.expand(sp.cancel(D ** 2 * Qpoly(k0s ** 2 * N / D)))  # polynomial: 384k0^4N^2 + (64k0^2nu^2-16nu^4)k0^2 N D + k0^2nu^6 D^2
assert sp.expand(lhs - (384 * k0s ** 4 * N ** 2 + (64 * k0s ** 2 * nus ** 2 - 16 * nus ** 4) * k0s ** 2 * N * D + k0s ** 2 * nus ** 6 * D ** 2)) == 0
check('D^2 Q_nu(k0^2 N/D) = nu^6 k0^14 R(nu^2/k0^2)', sp.expand(lhs - nus ** 6 * k0s ** 14 * Rx.subs(x_, nus ** 2 / k0s ** 2)) == 0)
res = sp.resultant(sp.Poly(Phi, a_), QP)
print('   resultant_a(Phi, Q_nu(a^2)) =', sp.factor(res), flush=True)
check('resultant_a(Phi, Q_nu(a^2)) is a constant times (D^2 Q_nu(k0^2N/D))^2',
      sp.cancel(res / lhs ** 2).free_symbols == set(), str(sp.factor(sp.cancel(res / lhs ** 2))))
coeffs = sp.Poly(sp.expand(Rx.subs(x_, 1 + u_)), u_).all_coeffs()[::-1]
print('   R(1+u) coefficients (u^0..u^4):', coeffs, flush=True)
check('R(1+u) has all coefficients positive, so R(x) > 0 for x >= 1', all(cf > 0 for cf in coeffs))
check('R(1+u) coefficients = 1113591/2, 10782111/2, 13167792, 10459392, 1714176',
      coeffs == [sp.Rational(1113591, 2), sp.Rational(10782111, 2), 13167792, 10459392, 1714176])
# where are the positive roots of Q_nu: (nu^2-4k0^2)^2 >= 6 k0^2 nu^2 and nu^2 > 4 k0^2
nmin = (sp.sqrt(6) + sp.sqrt(22)) / 2
print('   (sqrt6+sqrt22)/2 =', sp.N(nmin, 10), flush=True)
check('Q_nu has a positive root iff |nu| >= (sqrt6+sqrt22)/2 k0 (disc and root sum), boundary value is a root of nu^2-4 = sqrt6 nu',
      sp.simplify(nmin ** 2 - 4 - sp.sqrt(6) * nmin) == 0)
disc = sp.discriminant(Qpoly(sp.Symbol('y')), sp.Symbol('y'))
check('disc of Q_nu = 256 nu^4 [(nu^2-4k0^2)^2 - 6 k0^2 nu^2]', sp.expand(disc - 256 * nus ** 4 * ((nus ** 2 - 4 * k0s ** 2) ** 2 - 6 * k0s ** 2 * nus ** 2)) == 0)

# ---------------- one exceptional point: k0 = 1, nu = 4 (n = 4), both roots y, a = sqrt(y) ----------------
mp.mp.dps = 60
yv = sp.Symbol('y')
roots = sp.solve(Qpoly(yv).subs({k0s: 1, nus: 4}), yv)
print('   n = 4 exceptional y = a^2:', roots, flush=True)
for yr in roots:
    # exact: Phi at the point (in Q(sqrt3))
    Phi_pt = sp.nsimplify(sp.expand((k0s ** 2 * N - yr * D).subs({k0s: 1, nus: 4})))
    print(f'   y = {yr}: Phi = {sp.radsimp(Phi_pt)} = {sp.N(Phi_pt, 20)}', flush=True)
    for Gv, grv in [(1, sp.Rational(1, 3)), (sp.Rational(-3, 2), sp.Rational(-5, 7))]:
        av = sp.sqrt(yr)
        subsd = {k0s: 1, nus: 4, Gs: Gv, grs: grv}
        constd = {k: v.subs({a_: av}).subs(subsd) for k, v in exc.items()}
        Mnum = []
        for nm in names6:
            row = []
            for comp in rows[nm]:
                ex = to_sp(comp).subs({aFs: av / Gs}).subs(subsd).subs(constd)
                row.append(complex(sp.N(ex, 50)))
            Mnum.append(row)
        Mm = mp.matrix([[mp.mpc(z.real, z.imag) for z in r] for r in Mnum])
        # rank via singular values (60 digits; entries evaluated to 50 digits)
        sv = mp.svd_c(Mm, compute_uv=False)
        svl = [mp.nstr(s_, 8) for s_ in sv]
        print(f'      Gam={Gv}, gr={grv}: singular values of the 6x3 matrix (rA2, rB2, S): {svl}', flush=True)
        check(f'rank 3 at n=4, y={sp.N(yr,8)}, Gam={Gv}, gr={grv}', min(sv) > mp.mpf(10) ** -30, f'min sv {mp.nstr(min(sv), 5)}')
        # rank 2 of the 6x2 part (rA2, rB2) would be needed for solvability; show the 6x2 part has rank 2
        sv2 = mp.svd_c(Mm[:, 0:2], compute_uv=False)
        print(f'      6x2 (A2, Bb2) part singular values: {[mp.nstr(s_, 8) for s_ in sv2]}', flush=True)

print('\nSUMMARY:', sum(ok for _, ok in results), 'pass,', sum(not ok for _, ok in results), 'fail; time',
      round(time.time() - T0, 1), 's')
for lab, ok in results:
    if not ok:
        print('  FAILED:', lab)
