"""M132: the real candidate (sigma+) in closed form along s, from the helical ansatz (helical_system.json) and the exact
point (exact_point.json). Prints gam, bet, rho, the constants, C = KC1, tau = w = gam - 2 bet = (51/14) gam,
W = 4 k gam, the pole of g/K, j(x) = J as a rational function of x = Re(g/K), and Xi_4 on the orbit.
Solution (k = 1, s = 0 the symmetry point): K = e^{i tau s}, g = K (x + i gam), x = -sqrt(-C) tan(sqrt(-C) s),
Q = K^2 (x + i gam - i tau)/2, Q' = K^2 q1(x), J = j(x)."""
import json
from fractions import Fraction
from pathlib import Path
import mpmath as mp
import sympy as sp
HERE = Path(__file__).resolve().parent
mp.mp.dps = 30
ex = json.loads((HERE / 'exact_point.json').read_text())
D = ex['D']


def val(name, emb=1):
    a, b, _ = ex['coords'][name]
    a, b = Fraction(a), Fraction(b)
    return mp.mpf(a.numerator) / a.denominator + emb * mp.mpf(b.numerator) / b.denominator * mp.sqrt(D)


for emb in (1, -1):
    g2 = val('gam*gam', emb)
    print('\n=== embedding sigma%s: gam^2 = %s' % ('+' if emb == 1 else '-', mp.nstr(g2, 15)))
    if g2 < 0:
        print('   gam imaginary: not a real point (with any k: gam/k^2 is dilation invariant)')
        continue
    gam = mp.sqrt(g2)            # the sign group maps (gam, bet) -> (-gam, -bet); take gam > 0
    bet = val('gam*bet', emb) / gam
    v = {k: val(k, emb) for k in ('rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')}
    C = v['hF'] + gam ** 2 - 4 * bet * gam
    tau = gam - 2 * bet
    print('   gam = %s, bet = %s (bet/gam = %s; -37/28 = %s)' % (mp.nstr(gam, 15), mp.nstr(bet, 15),
                                                                 mp.nstr(bet / gam, 15), mp.nstr(mp.mpf(-37) / 28, 15)))
    for k in v:
        print('   %-4s = %s' % (k, mp.nstr(v[k], 15)))
    print('   W = 4 k gam = %s;  tau = gam - 2 bet = %s (51/14 gam = %s)' % (mp.nstr(4 * gam, 12), mp.nstr(tau, 12),
                                                                          mp.nstr(51 * gam / 14, 12)))
    print('   C = KC1 = %s; x = -sqrt(-C) tan(sqrt(-C) s): first pole at s = %s' % (
        mp.nstr(C, 12), mp.nstr(mp.pi / (2 * mp.sqrt(-C)), 12)))
    print('   KC2 = rho + 2 bet gam - 4 bet^2 = %s (= KC1/2 = %s on the helical family)' % (
        mp.nstr(v['rho'] + 2 * bet * gam - 4 * bet ** 2, 12), mp.nstr(C / 2, 12)))
    S = json.loads((HERE / 'helical_system.json').read_text())
    xs, ws, ys = sp.symbols('x w y')
    cs = sp.symbols('hF hFF omF lFF lGG')
    loc = {'x': xs, 'w': ws, 'y': ys, **{str(c): c for c in cs}}
    sub = {ws: sp.Float(str(tau), 30), ys: sp.Float(str(gam), 30)}
    sub.update({c: sp.Float(str(v[str(c)]), 30) for c in cs})
    jr = sp.sympify(S['j_num'][0].replace('^', '**'), locals=loc).subs(sub)
    ji = sp.sympify(S['j_num'][1].replace('^', '**'), locals=loc).subs(sub)
    jn = sp.expand(jr + sp.I * ji)
    qb = (xs - sp.I * sub[ys] + sp.I * sub[ws]) / 2
    for a, b in S['j_den'] and [(S['j_den'][0], S['j_den'][1])]:
        jfun = sp.simplify(jn / ((xs + sp.I * sub[ys] - sp.I * sub[ws]) / 2) ** a / qb ** b)
    print('   J = j(x) =', sp.N(sp.simplify(jfun), 8))
    print('   j at x = 0, 0.5, 1:', [sp.N(jfun.subs(xs, t), 8) for t in (0, 0.5, 1)])
