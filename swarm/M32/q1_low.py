"""M32 q1: the lowest (AX) conditions over Q with (h0, g0, s0) symbolic, from M31's characteristic-0 exporter
(swarm/M31/qexp.py, imported by path; nothing is written to M31's directory).  Prints the conditions of stage <= L
(factorised when small) and dumps them to swarm/M32/runs/<tag>_L<L>.json."""
import sys, os, time, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(os.path.dirname(HERE), 'M31'))
from qexp import QEng
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=6)
ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='sym')
ap.add_argument('--n2zero', type=int, default=0)
ap.add_argument('--tag', default='q1')
ap.add_argument('--show', type=int, default=200)
A = ap.parse_args()
t0 = time.time()
E = QEng(A.L, A.h0, A.g0, A.s0, n2zero=bool(A.n2zero))
for w in range(5, A.L + 1):
    E.solve_stage(w)
for st, lab, f in E.conditions:
    used = [E.names[i] for i, d in enumerate(f.degrees()) if d]
    print('stage %d %s: %d terms, degree %d, vars %s' % (st, lab, len(f), f.total_degree(), used))
    if len(f) <= A.show:
        c, fs = f.factor()
        print('   factors:', c, [(len(q), e) for q, e in fs])
        print('   ', f)
path = os.path.join(HERE, 'runs', '%s_L%d.json' % (A.tag, A.L))
E.dump(path, extra=dict(h0=A.h0, g0=A.g0, s0=A.s0, n2zero=A.n2zero))
print('dumped', os.path.relpath(path, os.path.join(HERE, '..', '..')), '(%.1fs)' % (time.time() - t0))
