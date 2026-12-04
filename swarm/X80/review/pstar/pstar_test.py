"""Referee test of X80's near-axis equations E, J, K on M132's P* (graph 42a45e8c, 828a3af9).

P* is a real non-Killing solution of levels <= 4 with a helical axis (curvature 1, torsion (51/14) gam, W = 4 gam),
found and refereed with M126's engine (independent of X80). X80's E (level 3) and J, K (level 4), restricted to a
helical axis by helical_export.sing (l = -sigma, torsion constant, sigma a free Riccati solution), must vanish
identically in sigma at P*'s data, translated to X80's normalisation h_F = -1 (length scale m = sqrt(-h_F)).
Constants: A = 4 omF - 2, B = 4 omG m = 0, H = 2 hFF/(-hF), a = 8 (omF^2 + lFF), b = 0, d0 = 8 lGG (-hF),
h0 = (4/3) hFFF/(-hF), h1 = 0 (omG = lFG = 0); h2, h3 (h_FGG, h_GGG) are solved for from J, K.
Run: python3 pstar_test.py (in this directory, after Singular -q helical_export.sing).
"""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import sympy as sp
mp.mp.dps = 60
pt = json.load(open('../../../M132/lane/exact_point.json'))
D = pt['D']
syms = sp.symbols('C A B H a b d0 h0 h1 h2 h3 v w S T')
names = [str(s) for s in syms]
def load(fn):
    s = open(fn).read().strip().replace('^', '**')
    return sp.sympify(s, locals={n: s_ for n, s_ in zip(names, syms)})
E, J, K = load('Eh.txt'), load('Jh.txt'), load('Kh.txt')
C, A, B, H, a, b, d0, h0, h1, h2, h3, v, w, S, T = syms
for sign in (+1, -1):
    r = sign * mp.sqrt(D)
    val = {k: (mp.mpf(sp.Rational(c[0]).p) / sp.Rational(c[0]).q + mp.mpf(sp.Rational(c[1]).p) / sp.Rational(c[1]).q * r)
           for k, c in pt['coords'].items()}
    gam2, hF = val['gam*gam'], val['hF']
    print(f'embedding r = {"+" if sign > 0 else "-"}sqrt(D): gam^2 = {mp.nstr(gam2, 12)}, hF = {mp.nstr(hF, 12)}')
    if gam2 <= 0 or hF >= 0:
        print('  not the real elliptic embedding; skipped'); continue
    for nsgn in (+1, -1):
        nu = nsgn * mp.sqrt(gam2 / (-hF))
        sub = {v: nu, w: 1 / nu, T: mp.mpf(51) / 14 * nu, C: gam2 / nu**3, A: 4 * val['omF'] - 2, B: 0,
               H: 2 * val['hFF'] / (-hF), a: 8 * (val['omF']**2 + val['lFF']), b: 0, d0: 8 * val['lGG'] * (-hF),
               h1: 0}
        hFFF = mp.mpf('-1.38970288619894')   # Xi_4(P*) as quoted in the graph (14 digits)
        out = {}
        for nm, P in (('E', E), ('J', J), ('K', K)):
            Pp = sp.Poly(sp.expand(P), S)
            out[nm] = [(m[0], c.subs({s_: sp.Float(str(x_), 60) for s_, x_ in sub.items()})) for m, c in zip(Pp.monoms(), Pp.coeffs())]
        print(f'  nu = {mp.nstr(nu, 10)}, tau = {mp.nstr(51 * nu / 14, 10)}, C = {mp.nstr(gam2 / nu**3, 10)}')
        print('  E coefficients in sigma:', [(d, sp.N(c, 5)) for d, c in out['E']])
        # J, K are affine in h0, h2, h3: solve the linear system and report the residual
        eqs = [c for _, c in out['J']] + [c for _, c in out['K']]
        eqs = [sp.expand(e) for e in eqs]
        unk = [x for x in (h0, h2, h3) if any(sp.diff(e, x) != 0 for e in eqs)]
        print('  unknowns appearing in J, K:', unk)
        for e in eqs:
            print('    ', sp.N(e, 12))
        A_ = sp.Matrix([[sp.N(sp.diff(e, x), 60) for x in unk] for e in eqs])
        r_ = sp.Matrix([sp.N(-e.subs({x: 0 for x in unk}), 60) for e in eqs])
        sol = (A_.T * A_).LUsolve(A_.T * r_)
        resid = (A_ * sol - r_).norm()
        print('  least-squares', dict(zip(unk, [sp.N(x, 15) for x in sol])), ' residual', sp.N(resid, 5), ' scale', sp.N(r_.norm(), 5))
        print('  h0 predicted from Xi_4(P*): (4/3) hFFF/(-hF) =', mp.nstr(mp.mpf(4) / 3 * hFFF / (-hF), 15))
        print('  h2 predicted from div B = 0 (M126 Sec. 5): 4 (lFF - lGG (-hF)) =', mp.nstr(4 * (val['lFF'] - val['lGG'] * (-hF)), 15),
              '; h3 = (4/3)(2 lFG + omF omG) = 0')
