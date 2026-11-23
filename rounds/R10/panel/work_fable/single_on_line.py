"""Zeros of ONE stage-10 function on the stage-9 cover over a line: vdim of core[0..4] + core[j] on the line
P(t) = A + t B (t a variable), guard h0 g0 s0 invertible.  mode g1: vdim; mode solve: parametrisation mod p (degree).
Read-only use of swarm/M46/m46lib.py; inputs by qslib.msolve.write_input.
usage: single_on_line.py p j 'a1,a2,a3' 'b1,b2,b3' timeout [g1|solve]"""
import sys, os, time
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/M46')
import m46lib as L
from qslib.msolve import write_input, run_msolve, UNIT
p, j = int(sys.argv[1]), int(sys.argv[2])
A = [int(a) % p for a in sys.argv[3].split(',')]
B = [int(a) % p for a in sys.argv[4].split(',')]
TO = float(sys.argv[5]); mode = sys.argv[6] if len(sys.argv) > 6 else 'g1'
core = L.load_core('stage10')
from flint import nmod_poly
def lin(k):                                  # coefficient polynomial in t of (A + tB)^k componentwise product
    return None
def pw(i, k):
    return nmod_poly([A[i], B[i]], p) ** k
PW = [[pw(i, k) for k in range(30)] for i in range(3)]
def on_line(q):
    out = {}
    for e, cp in q.items():
        acc = nmod_poly([0], p)
        for a, c in cp.items():
            acc += nmod_poly([c % p], p) * PW[0][a[0]] * PW[1][a[1]] * PW[2][a[2]]
        for d, c in enumerate(acc.coeffs()):
            if int(c):
                out[tuple(e) + (d,)] = int(c)
    return out
rows = [on_line(core[i]) for i in (0, 1, 2, 3, 4, j)]
g = PW[0][1] * PW[1][1] * PW[2][1]
guard = {(0, 0, 0, 0, 0, d): int(c) for d, c in enumerate(g.coeffs()) if int(c)}
names = list(L.X) + ['t']
f = 'rounds/R10/panel/work_fable/tmp/sol_%d_%d.ms' % (p, j)
os.makedirs(os.path.dirname(f), exist_ok=True)
write_input(f, rows, p, names, guards=[guard], keep_unused=True)
t0 = time.time()
kw = dict(param=1) if mode == 'solve' else {}
r = run_msolve(f, mode=mode, timeout=TO, threads=4, cores='0-3', max_pairs=0, **kw)
a = r.answer
if not a.ok:
    res = 'NO ANSWER (%s)' % a.reason[:80]
elif a.status == UNIT:
    res = 'unit ideal'
elif mode == 'g1':
    res = 'vdim %s' % a.vdim()
else:
    res = 'dimension %s, degree %s' % (a.dimension, a.degree)
print('core[0..4] + core[%d] on the line (%s) + t (%s) mod %d: %s; %.1f s, maxrss %s kB' % (j, sys.argv[3], sys.argv[4],
      p, res, time.time() - t0, r.max_rss_kb), flush=True)
