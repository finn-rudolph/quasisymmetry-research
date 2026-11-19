"""M40 t6: chart B (s = 0, q = 0, u_y'' != 0) of the invariant stage-9 jets with symbolic parameters.
On s = 0: q = -2 e3_3, so chart B is {e3_3 = 0, u_y'' != 0}.  Fraction-free elimination with unit pivots (monomials in
the chart unit) and parameter pivots (guards), then msolve: [1] <=> no such jet for any parameter value off the guards.
usage: t6_chartB.py p MODE [args]
   MODE line h g dh dg     (h, g) + tt (dh, dg)
   MODE plane              h = hh, g = gg both symbolic
env: TMO (seconds, default 600), UNIT (default e3_2)
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red
from qslib import msolve
p = int(sys.argv[1]); mode = sys.argv[2]
M = Model(p, 9, verbose=False)
if mode == 'line':
    h, g, dh, dg = sys.argv[3:7]
    params = {'tt': (dh, dg, 0)}
    B = M.build(h, g, 0, params=params, verbose=False, extra_vars=['zz'])
    tag = ('t6_line_%s_%s_%s_%s_p%d' % (h, g, dh, dg, p)).replace('/', 'o').replace('-', 'm')
else:
    params = {'hh': (1, 0, 0), 'gg': (0, 1, 0)}
    B = M.build(0, 0, 0, params=params, verbose=False, extra_vars=['zz'])
    tag = 't6_plane_p%d' % p
assert M.validate(B, verbose=False)
ctx, gens, names = B['ctx'], B['gens'], B['names']
q = 2 * B['extras']['u2_200']; uy = 2 * B['extras']['u1_200']
print('q =', q, '| uy2 =', uy)
assert str(q).replace(' ', '') in ('%d*e3_3' % (p - 2),), 'q is not -2 e3_3'
imgs = list(ctx.gens()); imgs[names.index('e3_3')] = ctx.from_dict({})
inv = [f.compose(*imgs) for st, mon, f in B['inv']]
inv = [f for f in inv if not f.is_zero()]
uy0 = uy.compose(*imgs)
print('on q = 0: uy2 =', uy0)
unit = os.environ.get('UNIT', 'e3_2')
R = m40_red.reduce_ff(inv, ctx, units=[unit], params=list(params))
print('guards:', [str(gd) for gd in R['guards']])
for v, num, cf in R['elim']:
    if not cf.is_constant():
        print('   pivot of %s: %s' % (v, str(cf)[:80]))
uyr = uy0
# express uy on the reduced variables (substitute the eliminated ones, clearing pivots)
polys = list(R['polys']) + [gens['zz'] * gens[unit] - 1]
vs = ['zz'] + [n for n in R['used'] if n not in params] + list(params)
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
info = msolve.write_input(os.path.join(RUNS, tag + '.ms'), polys, p, variables=vs)
print('input %s: %d polys, variables %s' % (os.path.basename(info.path), info.n_polys, info.variables), flush=True)
run = msolve.run_msolve(info.path, timeout=int(os.environ.get('TMO', '600')), mode='g2', threads=4, max_pairs=2000)
a = run.answer
print('msolve: %s%s; %.1fs, peak %s kB' % (a.status, '' if a.ok else ' (' + a.reason + ')', run.seconds, run.max_rss_kb), flush=True)
if a.ok and not a.is_unit:
    print('basis size', len(a.basis))
    for b in a.basis[:8]:
        print('   ', b[:300])
try:
    os.remove(info.path + '.out')
except OSError:
    pass
