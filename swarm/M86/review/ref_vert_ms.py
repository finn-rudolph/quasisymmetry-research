# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: Corollary V0 (swarm/M86/theorem.md Sec. 4) for a unit with one boundary variable tau, on the
referee's own chart transform (reflib.py): msolve 0.11.0 (/usr/bin/msolve) degrevlex basis of
Jbar_k = Ibar + (tau^k) + (zg g - 1) with t a variable modulo q, then Singular: (G : (t - t0)) = G?
Same engine pair as the lane's work/vert.py, independent input generation (the variable order differs too).
usage: ref_vert_ms.py UNIT k q t0 [threads]"""
import sys, os, time, tempfile, hashlib
sys.path.insert(0, 'swarm/M86/review')
from reflib import chart_rows, SPEC
from qslib import msolve
from qslib.singular import run, emit
unit, k, q, t0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
th = int(sys.argv[5]) if len(sys.argv) > 5 else 2
V, bd, rows, h = chart_rows(SPEC[unit], q, drop_div=('tau', k))
order = [v for v in V if v != 'tau'] + ['zg', 'tau', 't']   # the variable order of the lane's vert.py (tau first was > 10 min)
gens = rows + ['tau^%d' % k, '8*zg*t^2+6*zg*t-1']
d = tempfile.mkdtemp(prefix='refvms_', dir=os.environ.get('REF_SCR', '/tmp'))
path = os.path.join(d, 'J.ms')
msolve.write_input(path, gens, q, order)
sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
t1 = time.time()
r = msolve.run_msolve(path, timeout=1500, mode='g2', threads=th, cores='0-3', executable='/usr/bin/msolve')
a = r.answer
print('== ref_vert_ms.py %s k=%d q=%d t0=%d; exact rows sha256 %s; own transform; input sha256 %s; %s'
      % (unit, k, q, t0, h, sha, time.strftime('%Y-%m-%d %H:%M')))
if not a.ok:
    print('   msolve NO ANSWER (%s): unfinished' % a.reason); sys.exit(3)
print('   msolve: %d elements, %.0f s' % (len(a.basis), time.time() - t1))
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (q, ','.join(order), ',\n'.join(b.replace(' ', '') for b in a.basis))
        + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
        + 'ideal Qt = std(quotient(G, ideal(t - %d)));\n' % t0 + emit('flat', 'string(size(reduce(Qt, G)) == 0)'))
t2 = time.time()
rs = run(code, timeout=900, max_rss_gb=2.0, cores='0-3')
if not rs.ok:
    print('   Singular: no answer (%s): unfinished' % rs.reason); sys.exit(3)
v = rs.values
print('   Singular: Jbar_%d size, dim, mult = %s; (Jbar_%d : (t - %d)) = Jbar_%d (no (t - t0)-torsion): %s  (%.0f s)'
      % (k, v['G'], k, t0, k, v['flat'], time.time() - t2))
