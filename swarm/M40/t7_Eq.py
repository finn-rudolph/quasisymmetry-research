"""M40 t7: E_q on a line: the values of the line parameter at which a NON-SYMMETRIC invariant stage-9 jet with s = 0
has q = 0 (chart B: e3_3 = 0, e3_2 != 0; there u_y'' = -(16h + g) e3_2 / 3).  Fraction-free elimination with unit
and parameter pivots; the guards are inverted (Rabinowitsch), so the result is E_q off the guard values.
Output: the number of points (t, jet), the polynomial in tt whose roots are E_q on the line (product over the
Galois orbits of the characteristic polynomial of tt), its factor degrees, its roots in F_p.
usage: t7_Eq.py p h g dh dg       line (h, g) + tt (dh, dg)
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red, m40_point as mp
from flint import fmpz_mod_poly_ctx, fmpz_mod_ctx
p = int(sys.argv[1]); h, g, dh, dg = sys.argv[2:6]
M = Model(p, 9, verbose=False)
params = {'tt': (dh, dg, 0)}
B = M.build(h, g, 0, params=params, verbose=False, extra_vars=['zz', 'zg'])
assert M.validate(B, verbose=False)
ctx, gens, names = B['ctx'], B['gens'], B['names']
q = 2 * B['extras']['u2_200']
assert str(q).replace(' ', '') == '%d*e3_3' % (p - 2)
imgs = list(ctx.gens()); imgs[names.index('e3_3')] = ctx.from_dict({})
inv = [f.compose(*imgs) for st, mon, f in B['inv']]
inv = [f for f in inv if not f.is_zero()]
R = m40_red.reduce_ff(inv, ctx, units=['e3_2'], params=['tt'])
print('guards:', [str(gd) for gd in R['guards']])
gprod = gens['tt'] ** 0
for gd in R['guards']:
    gprod = gprod * gd
polys = list(R['polys']) + [gens['zz'] * gens['e3_2'] - 1, gens['zg'] * gprod - 1]
vs = ['zz', 'zg'] + [n for n in R['used'] if n != 'tt'] + ['tt']
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
tag = ('t7_%s_%s_%s_%s_p%d' % (h, g, dh, dg, p)).replace('/', 'o').replace('-', 'm')
t0 = time.time()
st, orbits = mp.solve_points(polys, vs, p, os.path.join(RUNS, tag + '.ms'), timeout=int(os.environ.get('TMO', '600')))
print('solve: %s; %d points (t, jet) in %d orbits, degrees %s (%.1fs)' % (st, sum(o.deg * o.mult for o in orbits), len(orbits), [(o.deg, o.mult) for o in orbits], time.time() - t0), flush=True)
Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
tot = Rp([1])
roots = []
for ob in orbits:
    if ob.coords is None:
        print('   orbit with a multiple root: not evaluated'); continue
    tv = ob.coords['tt']
    cp = mp.charpoly_of(tv, ob.K, p)
    tot = tot * cp
    if ob.deg == 1:
        roots.append(int(tv.to_list()[0]) if hasattr(tv, 'to_list') else int(str(tv)))
sq = tot // tot.gcd(tot.derivative())
fac = sq.factor()[1]
print('polynomial of tt over the points: degree %d; squarefree part degree %d; factor degrees %s' % (tot.degree(), sq.degree(), sorted(f.degree() for f, e in fac)))
print('roots in F_p (tt values with an F_p-rational chart-B jet):', sorted(roots))
print('all roots of the squarefree part in F_p:', sorted(int(-f[0] / f[1]) for f, e in fac if f.degree() == 1))
json.dump(dict(p=p, line=[h, g, dh, dg], guards=[str(gd) for gd in R['guards']], npoints=sum(o.deg * o.mult for o in orbits),
               orbit_degrees=[o.deg for o in orbits], Eq_squarefree=[int(c) for c in sq.coeffs()]), open(os.path.join(RUNS, tag + '.json'), 'w'))
