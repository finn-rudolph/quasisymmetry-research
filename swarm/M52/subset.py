"""M52: greedy minimal unit subset of a chart at sample points (to choose equations for line/plane runs).

Last updated 2026-11-19 09:00 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/subset.py A.ms B.ms ...   (point inputs of the SAME chart, same polynomial order,
       written by chart.py --at; the polynomial containing zt is the inverse and is always kept)
Removes polynomials in order of decreasing total degree (ties: more terms first) while every point stays [1].
A subset that is [1] at points is only a candidate: the line/plane run decides.
"""
import os, sys
sys.path.insert(0, '/home/d92/Code/mhd')
from qslib import msolve

files = sys.argv[1:]
P = [msolve.parse_input(open(f).read(), f) for f in files]
names = P[0].variables
zt = names.index('zt')
n = len(P[0].polys)
inv = [i for i in range(n) if any(m[zt] for m in P[0].polys[i])]
assert len(inv) == 1, inv
eqs = [i for i in range(n) if i not in inv]
deg = {i: max(sum(m) for m in P[0].polys[i]) for i in eqs}
size = {i: len(P[0].polys[i]) for i in eqs}


def test(keep):
    for k, pi in enumerate(P):
        path = 'swarm/M52/work/sub_%d_%d.ms' % (os.getpid(), k)
        msolve.write_input(path, [pi.polys[i] for i in keep] + [pi.polys[inv[0]]], pi.char, names)
        r = msolve.run_msolve(path, timeout=60, mode='g2', threads=4)
        for f in (path, path + '.out'):
            if os.path.exists(f):
                os.remove(f)
        if not (r.answer.ok and r.answer.is_unit):
            return False
    return True


keep = list(eqs)
assert test(keep), 'the full set is not [1] at the points'
for i in sorted(eqs, key=lambda i: (-deg[i], -size[i])):
    trial = [j for j in keep if j != i]
    if test(trial):
        keep = trial
        print('drop', i, 'deg', deg[i], 'terms', size[i], '-> still unit', flush=True)
    else:
        print('keep', i, 'deg', deg[i], 'terms', size[i], flush=True)
print('MINIMAL', ','.join(str(i) for i in keep), 'degrees', [deg[i] for i in keep], 'terms', [size[i] for i in keep])
