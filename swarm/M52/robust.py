"""M52: robust equation subsets of a chart, chosen at sample points.

Last updated 2026-11-19 09:05 by M52 (Claude Opus 5.5)
Why: a subset that is [1] at points but minimal there is, by dimension count, generically a NON-EMPTY finite set on a
line (one more variable) and a curve or points on the plane.  A subset S is called k-robust at the points if S minus
any k of its polynomials is still [1] at every point; k = 1 is the heuristic requirement for a line, k = 2 for the
plane (each parameter adds one dimension).  Robustness is a heuristic for choosing the subset; soundness of a [1] for
any subset is unconditional.
usage: swarm/sw run M52 swarm/M52/robust.py --k 2 POINT1.ms POINT2.ms ...   (chart.py --at files, ALL polynomials,
       same chart; the polynomial containing zt is the inverse and always kept)
Greedy: add polynomials in increasing (degree, terms) until S is k-robust; then drop, in decreasing degree, every
polynomial whose removal keeps S k-robust.  Prints the subset (indices into the chart, as chart.py --keep).
"""
import argparse, itertools, os, sys
sys.path.insert(0, '/home/d92/Code/mhd')
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--k', type=int, default=2)
ap.add_argument('--start', default='')      # optional starting subset (comma list)
ap.add_argument('--prio', default='')       # chart indices in priority order (e.g. by line/plane degree); default: point degree
ap.add_argument('files', nargs='+')
A = ap.parse_args()
P = [msolve.parse_input(open(f).read(), f) for f in A.files]
names = P[0].variables
zt = names.index('zt')
n = len(P[0].polys)
inv = [i for i in range(n) if any(m[zt] for m in P[0].polys[i])]
assert len(inv) == 1, inv
eqs = [i for i in range(n) if i not in inv]
# chart index = position among the non-inverse polynomials
pos = {i: j for j, i in enumerate(eqs)}
deg = {i: max(sum(m) for m in P[0].polys[i]) for i in eqs}
size = {i: len(P[0].polys[i]) for i in eqs}
cache = {}


def unit(keep):
    key = tuple(sorted(keep))
    if key in cache:
        return cache[key]
    ok = True
    for k, pi in enumerate(P):
        path = 'swarm/M52/work/rob_%d_%d.ms' % (os.getpid(), k)
        msolve.write_input(path, [pi.polys[i] for i in key] + [pi.polys[inv[0]]], pi.char, names)
        r = msolve.run_msolve(path, timeout=120, mode='g2', threads=1)
        for f in (path, path + '.out'):
            if os.path.exists(f):
                os.remove(f)
        if not (r.answer.ok and r.answer.is_unit):
            ok = False
            break
    cache[key] = ok
    return ok


def robust(S):
    if not unit(S):
        return False
    for rem in itertools.combinations(S, A.k):
        if not unit([i for i in S if i not in rem]):
            return False
    return True


order = [eqs[int(x)] for x in A.prio.split(',')] if A.prio else sorted(eqs, key=lambda i: (deg[i], size[i]))
rank = {i: r for r, i in enumerate(order)}
S = [eqs[int(x)] for x in A.start.split(',')] if A.start else []
for i in order:
    if robust(S):
        break
    if i not in S:
        S.append(i)
        print('add', pos[i], 'deg', deg[i], 'terms', size[i], flush=True)
assert robust(S), 'even all polynomials are not %d-robust at the points' % A.k
for i in sorted(S, key=lambda i: -rank[i]):
    T = [j for j in S if j != i]
    if robust(T):
        S = T
        print('drop', pos[i], 'deg', deg[i], flush=True)
S = sorted(S, key=lambda i: pos[i])
print('ROBUST k=%d' % A.k, ','.join(str(pos[i]) for i in S), 'degrees', [deg[i] for i in S], 'max', max(deg[i] for i in S),
      'msolve runs', len(cache))
