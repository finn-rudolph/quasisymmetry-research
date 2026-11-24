# Last updated 2026-11-23 19:39 by M83 (Claude Fable 5.2)
"""M83 check (n1) on the PLANE: the 23 stage-10 rows of chart N (ratio form; plane .ms file of
swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p P --out plane_N10) restricted to nr2 = 0, with h0, g0
unknowns and the guard product h0 g0 (8h0 + g0) inverted: is the ideal the unit ideal modulo p?  msolve -g 2
(qslib.msolve).  UNIT: no zero of the rows on nr2 = 0 over any point of the guarded plane mod p (stratum (n) void).
usage: n1_plane.py plane_N10.ms SCRATCH [threads] [timeout]"""
import sys, os, time
from qslib import msolve
src, scr = sys.argv[1], sys.argv[2]
threads = int(sys.argv[3]) if len(sys.argv) > 3 else 4
timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 1500
pi = msolve.parse_input(open(src).read(), src)
assert pi.report.ok, pi.report.summary()
P = pi.char; V = list(pi.variables); assert V == ['h0', 'g0', 'a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt'], V
i2, iz = V.index('nr2'), V.index('zt')
keep = ['h0', 'g0', 'a2v', 'a3v', 's1v', 'nr3']; ki = [V.index(n) for n in keep]
rows = []; ninv = 0
for d in pi.polys:
    if any(e[iz] for e in d):
        ninv += 1; continue
    r = {}
    for e, c in d.items():
        if e[i2]: continue
        key = (0,) + tuple(e[i] for i in ki)      # slot 0: zg
        r[key] = (r.get(key, 0) + int(c)) % P
    r = {k: v for k, v in r.items() if v}
    rows.append(r)
assert ninv == 1
print('p = %d; rows on nr2 = 0: %d of %d nonzero; terms %s' % (P, sum(1 for r in rows if r), len(rows), [len(r) for r in rows]), flush=True)
# guard: zg * h0 * g0 * (8 h0 + g0) - 1
guard = {(1, 2, 1, 0, 0, 0, 0): 8, (1, 1, 2, 0, 0, 0, 0): 1, (0, 0, 0, 0, 0, 0, 0): P - 1}
out = os.path.join(scr, 'n1_plane_%d.ms' % P)
info = msolve.write_input(out, [r for r in rows if r] + [guard], P, ['zg', 'a2v', 'a3v', 's1v', 'nr3', 'h0', 'g0'] if False else ['zg'] + keep)
t0 = time.time()
run = msolve.run_msolve(out, timeout=timeout, mode='g2', threads=threads, log_path=os.path.join(scr, 'n1_plane_%d.log' % P), verbose=1)
a = run.answer
print('plane, h0 and g0 unknowns, guards inverted: msolve %s %s; %.1f s; max RSS %s kB' % (a.status, ('(%s)' % a.reason) if not a.ok else '', time.time() - t0, run.max_rss_kb), flush=True)
if a.ok and not a.is_unit:
    print('   basis size %d; leading monomials: %s' % (len(a.basis), list(a.leading_monomials())[:20]))
