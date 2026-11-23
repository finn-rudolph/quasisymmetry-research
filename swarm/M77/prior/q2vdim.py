"""M77 prior-art check (I48): does the FULL normalized stage-10 fibre equal X41's constructed nine at F_p-points?

For each (h0, g0) in F_p^2 off X41's chart guards: the system {J10(h0, g0, a) v = 0, v_s0 = 1} in (a2..a6, v) with a7
fixed (a product coordinate), from the tables of q2build.py; msolve -g 2 mod p; prints the points where the answer is
not "vdim 9" (positive dimension, another length, no answer). X41 REVIEW verdict 9: full = constructed over Q(h0, g0);
at special (h0, g0) open.
usage: q2vdim.py TABLE.pkl p [hmin hmax]
"""
import sys, os, time, pickle, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

tab, p = sys.argv[1], int(sys.argv[2])
lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, p)
D = pickle.load(open(tab, 'rb'))
yv, xs, NR = D['yv'], D['xs'], len(D['labels'])
assert yv[-1] == 'a7v' and xs[0] == 's0'
names = yv[2:-1] + ['v_' + x for x in xs[1:]]          # a2..a6, v_s1..
NA = len(yv) - 3
a7 = 12345 % p
work = os.path.join(ROOT, 'swarm', 'M77', 'scratch', 'vdim_tmp_p%d.ms' % p)


def system(h, g):
    rows = [dict() for _ in range(NR)]
    for i, j, ye, c in D['J']:
        cc = c * pow(h, ye[0], p) * pow(g, ye[1], p) * pow(a7, ye[-1], p) % p
        if cc == 0:
            continue
        ex = list(ye[2:-1]) + [0] * (len(xs) - 1)
        if j > 0:
            ex[NA + j - 1] = 1                 # v_s0 = 1: column s0 contributes no v factor
        ex = tuple(ex)
        rows[i][ex] = (rows[i].get(ex, 0) + cc) % p
    return [{k: x for k, x in r.items() if x} for r in rows if any(r.values())]


t0 = time.time()
tally, odd = {}, []
for h in range(lo, hi):
    for g in range(p):
        if (h * g * (g + 8 * h) * (g + 16 * h) * (g - 2 * h) * (g - 8 * h) * (6 * h + g)) % p == 0:
            continue
        polys = system(h, g)
        msolve.write_input(work, polys, p, names)
        ans = msolve.run_msolve(work, timeout=120, mode='g2', threads=1).answer
        if not ans.ok:
            key = 'no answer'
        elif ans.is_unit:
            key = 'unit'
        else:
            key = 'vdim %s' % ans.vdim()
        tally[key] = tally.get(key, 0) + 1
        if key != 'vdim 9':
            odd.append((h, g, key))
            print('(%d, %d): %s' % (h, g, key), flush=True)
for f in (work, work + '.out'):
    if os.path.exists(f):
        os.remove(f)
print('p=%d, h0 in [%d, %d): %s; %.0fs' % (p, lo, hi, tally, time.time() - t0))
