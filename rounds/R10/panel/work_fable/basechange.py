"""Degree of the stage-9 cover X9 = V(core[0..4]) over other coordinate 3-planes.
For a triple B of the 8 coordinates (s1v, s2v, nr2, nr3, ni2, h0, g0, s0) fix the coordinates in B to random values
mod p and compute vdim of core[0..4] in the other five (guard: product of the unknown parameters among h0, g0, s0 is
invertible).  Base (h0, g0, s0) gives 536.  Read-only use of swarm/M46/m46lib.py; msolve inputs are written by
qslib.msolve.write_input (linted by run_msolve).  usage: basechange.py p timeout 'i,j,k' ['i,j,k' ...]
(indices into the 8 coordinates)."""
import sys, os, random, time
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/M46')
import m46lib as L
from qslib.msolve import write_input, run_msolve, UNIT
p, TO = int(sys.argv[1]), float(sys.argv[2])
NAMES = L.X + L.PARS
core = L.load_core('stage10')[:5]
rng = random.Random(20261122)
WORK = 'rounds/R10/panel/work_fable/tmp'
os.makedirs(WORK, exist_ok=True)
for arg in sys.argv[3:]:
    base = tuple(int(a) for a in arg.split(','))
    unk = [i for i in range(8) if i not in base]
    val = {i: rng.randrange(2, p - 1) for i in base}
    polys = []
    for q in core:
        d = {}
        for e, cp in q.items():
            for a, c in cp.items():
                full = tuple(e) + tuple(a)
                co = c % p
                for i in base:
                    co = co * pow(val[i], full[i], p) % p
                key = tuple(full[i] for i in unk)
                d[key] = (d.get(key, 0) + co) % p
        polys.append({k: v for k, v in d.items() if v})
    names = [NAMES[i] for i in unk]
    guards = []
    gp = [unk.index(i) for i in (5, 6, 7) if i in unk]
    if gp:
        e = [0] * 5
        for j in gp:
            e[j] = 1
        guards = [{tuple(e): 1}]
    f = os.path.join(WORK, 'bc_%s.ms' % '_'.join(map(str, base)))
    write_input(f, polys, p, names, guards=guards, keep_unused=True)
    t0 = time.time()
    r = run_msolve(f, mode='g1', timeout=TO, threads=4, cores='0-3')
    if not r.answer.ok:
        res = 'NO ANSWER (%s)' % r.answer.reason[:70]
    elif r.answer.status == UNIT:
        res = 'unit'
    else:
        res = 'vdim %s' % r.answer.vdim()
    print('base (%s) = %s | unknowns (%s): %s; %.1f s, maxrss %s kB' % (', '.join(NAMES[i] for i in base),
          tuple(val[i] for i in base), ', '.join(names), res, time.time() - t0, r.max_rss_kb), flush=True)
    for q_ in (f, f + '.out'):
        if os.path.exists(q_):
            os.remove(q_)
