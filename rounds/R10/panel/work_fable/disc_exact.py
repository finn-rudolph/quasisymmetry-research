"""Hypotheses of the integrality lemma (answer_fable.md, Route 3) at a rational point P of D_ell.
(1) vdim of the stage-9 core core[0..4] at P mod p (two primes), (2) the degree of the stage-9 fibre at P over Q
(msolve, characteristic 0, parametrisation), (3) the stage-10 core core[0..18] at P mod p: unit ideal?
If (1) = (2) = 536 and (3) is the unit ideal at one prime, the lemma gives: no invariant stage-10 jet over P in
characteristic 0, relative to CORE10.  Read-only use of swarm/M46/m46lib.py; inputs by qslib.msolve.write_input.
usage: disc_exact.py h g s   (rationals, e.g. 1 6 3/5)"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/M46')
import m46lib as L
from qslib.msolve import write_input, run_msolve, UNIT
P = tuple(Fraction(a) for a in sys.argv[1:4])
core = L.load_core('stage10')
WORK = 'rounds/R10/panel/work_fable/tmp'
os.makedirs(WORK, exist_ok=True)
X = tuple(L.X)
h, g, s = P
assert g * s != 0 and g * (g - 4 * h + 4 * s) > 0, 'P is not in D_ell'
print('P = (%s, %s, %s): g v = %s > 0, in D_ell' % (h, g, s, g * (g - 4 * h + 4 * s)))
spec = [L.clear(L.specialise(q, P)) for q in core]            # primitive integer polynomials in x at P
for p in (65521, 65519, 2147483629):
    assert all(c.denominator % p for c in P) and (h * g * s).numerator % p
    red = [{e: c % p for e, c in q.items() if c % p} for q in spec]
    out = []
    for tag, rows in (('stage 9  core[0..4] ', range(5)), ('stage 10 core[0..18]', range(19))):
        f = os.path.join(WORK, 'de_%d_%s.ms' % (p, tag[:8].strip().replace(' ', '')))
        write_input(f, [red[j] for j in rows], p, X, keep_unused=True)
        t0 = time.time()
        r = run_msolve(f, mode='g1', timeout=300, threads=4, cores='0-3')
        a = r.answer
        res = 'NO ANSWER (%s)' % a.reason[:60] if not a.ok else ('unit ideal' if a.status == UNIT else 'vdim %s' % a.vdim())
        out.append('%s: %s (%.1f s)' % (tag, res, time.time() - t0))
        for q_ in (f, f + '.out'):
            if os.path.exists(q_):
                os.remove(q_)
    print('mod %d | ' % p + ' | '.join(out), flush=True)
f = os.path.join(WORK, 'de_Q_s9.ms')
write_input(f, [spec[j] for j in range(5)], 0, X, keep_unused=True)
t0 = time.time()
r = run_msolve(f, mode='solve', param=1, timeout=900, threads=4, cores='0-3')
a = r.answer
print('over Q  | stage 9 core[0..4]: %s (%.1f s, maxrss %s kB)' % (
    'NO ANSWER (%s)' % a.reason[:80] if not a.ok else 'dimension %s, degree %s' % (a.dimension, a.degree),
    time.time() - t0, r.max_rss_kb), flush=True)
for q_ in (f, f + '.out'):
    if os.path.exists(q_):
        os.remove(q_)
