"""X41 prior-art test (I3): where do the stage-L sheets of (AX)(i) go as s0 -> 0, at one (h0, g0), mod p?

Raw stage-L conditions (qexp, h0 and g0 numeric, s0 symbolic) in the unknowns s0, a_n, s_j, nr_j, ni_j.
Step 1 (sat): msolve -e 1 on the system plus z*s0 - 1 (z first): the reduced basis of I : s0^oo, the closure C of
         the part over s0 != 0.
Step 2 (lim): C + <s0>: the limit points of the sheets at s0 = 0 at finite distance (vdim), and
         C + <s0> + <all s_j, n_j> (the limits on the symmetric family L).
usage: closure.py L h0 g0 p [timeout]
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
from qslib import msolve
import qexp

L, h0, g0, p = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
TO = float(sys.argv[5]) if len(sys.argv) > 5 else 1200
t0 = time.time()
E = qexp.QEng(L, h0, g0, 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
occ = [n for n in names if any(f.degrees()[names.index(n)] for st, lab, f in E.conditions)]
assert 'zg' not in occ and not any(n.startswith('c') for n in occ), occ
x = [n for n in occ if n != 's0' and not n.startswith('a')]
av = [n for n in occ if n.startswith('a')]
var = ['z', 's0'] + av + x
print('built %.1fs: %d conditions, unknowns %s' % (time.time() - t0, len(E.conditions), var[1:]), flush=True)
idx = [names.index(n) for n in var[1:]]
polys = []
for st, lab, f in E.conditions:
    d = {}
    for m, c in f.to_dict().items():
        e = (0,) + tuple(m[i] for i in idx)
        d[e] = c
    polys.append(d)
zs = [0] * len(var); zs[0] = 1; zs[1] = 1
polys.append({tuple(zs): 1, tuple([0] * len(var)): -1})
tag = 'clo_L%d_%s_%s_p%d' % (L, h0.replace('/', 'o').replace('-', 'm'), g0.replace('/', 'o').replace('-', 'm'), p)
path = os.path.join(HERE, 'runs', tag + '_sat.ms')
info = msolve.write_input(path, polys, p, var)
run = msolve.run_msolve(path, timeout=TO, mode='g2', threads=3, elim=1)
ans = run.answer
print('sat: sha256 %s, %.1fs, maxrss %s kB: %s' % (info.sha256[:12], run.seconds, run.max_rss_kb,
      ('%d basis elements' % len(ans.basis)) if ans.ok else 'NO ANSWER (%s)' % ans.reason), flush=True)
if not ans.ok:
    sys.exit(0)
var2 = var[1:]
G = ans.elimination_ideal()        # the elements free of z: a basis of I : s0^oo
for name, extra in (('lim', ['s0']), ('limL', ['s0'] + x)):
    pth = os.path.join(HERE, 'runs', '%s_%s.ms' % (tag, name))
    info2 = msolve.write_input(pth, [str(g) for g in G] + extra, p, var2)
    r2 = msolve.run_msolve(pth, timeout=TO, mode='g2', threads=3)
    a2 = r2.answer
    if not a2.ok:
        res = 'NO ANSWER (%s)' % a2.reason
    elif a2.is_unit:
        res = '[1] (empty)'
    else:
        res = 'vdim %s, %d basis elements' % (a2.vdim(), len(a2.basis))
    print('%s: %.1fs: %s' % (name, r2.seconds, res), flush=True)
