"""M40 t9: at the points of E_q on a line (non-symmetric invariant stage-9 jets with s = 0, q = 0, e3_2 != 0, line
parameter tt algebraic) decide stage 10 directly (m40_ext10): does any of them extend to an invariant stage-10 jet?
The re-centring mechanism says nothing there (the prescribed velocity vanishes).  usage: t9_Eq_ext10.py p h g dh dg"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red, m40_point as mp, m40_ext10
p = int(sys.argv[1]); h, g, dh, dg = sys.argv[2:6]
M9 = Model(p, 9, verbose=False); M10 = Model(p, 10, verbose=False)
params = {'tt': (dh, dg, 0)}
B = M9.build(h, g, 0, params=params, verbose=False, extra_vars=['zz', 'zg'])
B10 = M10.build(h, g, 0, params=params, verbose=False)
assert M10.validate(B10, verbose=False)
assert sorted(str(f) for st, mon, f in B['inv']) == sorted(str(f) for st, mon, f in B10['inv'] if st <= 9)
ctx, gens, names = B['ctx'], B['gens'], B['names']
imgs = list(ctx.gens()); imgs[names.index('e3_3')] = ctx.from_dict({})
inv = [f.compose(*imgs) for st, mon, f in B['inv']]
inv = [f for f in inv if not f.is_zero()]
R = m40_red.reduce_ff(inv, ctx, units=['e3_2'], params=['tt'], verbose=False)
gprod = gens['tt'] ** 0
for gd in R['guards']:
    gprod = gprod * gd
polys = list(R['polys']) + [gens['zz'] * gens['e3_2'] - 1, gens['zg'] * gprod - 1]
vs = ['zz', 'zg'] + [n for n in R['used'] if n != 'tt'] + ['tt']
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
t0 = time.time()
st, orbits = mp.solve_points(polys, vs, p, os.path.join(RUNS, 't9_%d.ms' % os.getpid()))
print('E_q on the line (%s,%s)+tt(%s,%s), p=%d: %s, %d points in orbits of degrees %s' % (h, g, dh, dg, p, st, sum(o.deg for o in orbits), [o.deg for o in orbits]), flush=True)
elim_names = [e[0] for e in R['elim']]
free = [n for n in M9.enames if n not in elim_names and n not in R['used'] and n != 'e3_3']
print('free even coordinates at stage 9 on this chart:', free)
for ob in orbits:
    K = ob.K

    def point_fn(fr, ob=ob, K=K):
        vals = {n: ob.coords[n] for n in R['used']}
        vals['e3_3'] = K(0)
        for n in free:
            vals[n] = fr.get(n, K(0))
        cache = {}
        for v, num, cf in reversed(R['elim']):
            vals[v] = mp.eval_poly(num, names, vals, K) * mp.eval_poly(cf, names, vals, K).inverse()
        return vals
    v0 = point_fn({})
    # the point satisfies ALL stage <= 9 even conditions (unreduced), also with other values of the free coordinates
    ok9 = all(mp.eval_poly(f, names, v0, K).is_zero() for st_, mon, f in B['inv'])
    v1 = point_fn({n: K(3 + 2 * i) for i, n in enumerate(free)})
    ok9b = all(mp.eval_poly(f, names, v1, K).is_zero() for st_, mon, f in B['inv'])
    qv = K(2) * mp.eval_poly(B['extras']['u2_200'], names, v0, K)
    uyv = K(2) * mp.eval_poly(B['extras']['u1_200'], names, v0, K)
    r = m40_ext10.ext10_at_point(M10, B10, point_fn, free, K)
    print('   orbit of degree %d: stage <= 9 conditions hold: %s / %s; q = 0: %s; u_y\'\' = 0: %s; stage 10: rank A %d, rank [A|b] %d, affine %s -> EXTENDS: %s (%.1fs)'
          % (ob.deg, ok9, ok9b, qv.is_zero(), uyv.is_zero(), r['rankA'], r['rankAb'], r['affine_ok'], r['consistent'], time.time() - t0), flush=True)
