"""M40 t5: chart B on a line with a symbolic parameter: is {invariant stage-9 jets, s = 0, q = 0, u_y'' != 0} empty
for ALL values of the line parameter (over the algebraic closure of F_p)?  No parameter-dependent pivot is used
(constant pivots only), so there are no guards: [1] is a statement on the whole line (mod p).
usage: t5_lineB.py p h g dh dg [target]   line (h, g) + tt (dh, dg), s = 0;  target: uy (default) | q | none
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red
from qslib import msolve
p = int(sys.argv[1]); h, g, dh, dg = sys.argv[2:6]
target = sys.argv[6] if len(sys.argv) > 6 else 'uy'
M = Model(p, 9, verbose=False)
B = M.build(h, g, 0, params={'tt': (dh, dg, 0)}, verbose=False, extra_vars=['zz'])
assert M.validate(B, verbose=False)
Rd = m40_red.reduce_even(B)
q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
uy = 2 * m40_red.compose(B['extras']['u1_200'], Rd['esub'])
print('q =', str(q)[:100]); print('uy2 =', str(uy)[:100])
zz = B['gens']['zz']
if target == 'uy':
    polys = list(Rd['inv']) + [q, zz * uy - 1]
elif target == 'q':
    polys = list(Rd['inv']) + [uy, zz * q - 1]
else:
    polys = list(Rd['inv']) + [q, uy]
vs = ['zz'] + Rd['ev'] + ['tt']
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
tag = ('t5_%s_%s_%s_%s_%s_p%d' % (h, g, dh, dg, target, p)).replace('/', 'o').replace('-', 'm')
info = msolve.write_input(os.path.join(RUNS, tag + '.ms'), polys, p, variables=vs)
print('input: %d polys, variables %s' % (info.n_polys, info.variables), flush=True)
t0 = time.time()
run = msolve.run_msolve(info.path, timeout=int(os.environ.get('TMO', '600')), mode='g2', threads=4, max_pairs=2000)
a = run.answer
print('msolve: %s%s; %.1fs, peak %s kB' % (a.status, '' if a.ok else ' (' + a.reason + ')', run.seconds, run.max_rss_kb), flush=True)
if a.ok and not a.is_unit:
    print('basis size', len(a.basis), 'vdim', a.vdim())
    for b in a.basis[:6]:
        print('   ', b[:200])
