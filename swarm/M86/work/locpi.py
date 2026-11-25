# Last updated 2026-11-25 08:07 by M86 (Claude Fable 5.2)
"""M86: the chart ideal modulo P of a corner chart in the SEMI-LOCAL ring along the plane
   Pi := {t = t0, T = U = 0, LOC = 0}   (LOC: further chart variables, e.g. R),
i.e. in O_Pi := F_P[GLOB][s, T, U, LOC] localised at 1 + (s, T, U, LOC), t = t0 + s. A standard basis for the mixed
order (dp(GLOB), ds(s, T, U, LOC)) (Singular, Mora) is a standard basis of Ibar O_Pi; reduce(f, std) == 0 is
membership in Ibar O_Pi, i.e. in Ibar_q for EVERY maximal ideal q on Pi (all t-adic orders at once: the family, not a
thickening). Tests:
  (a)  T*U in Ibar O_Pi                        ((T1f) for theta = T*U at every point of Pi)
  (b)  (Ibar : (T - U)) = Ibar in O_Pi         (no associated prime of the chart ideal mod P through a point of Pi
                                                contains T and U: hypothesis (C0) of theorem.md Sec. 3)
and, if (b) fails, where: the ideal Ann = (Ibar : (Ibar : (T - U))) + given point ideals.
usage: locpi.py P UNIT t0 LOCVARS [PTS]     LOCVARS e.g. R ; PTS: ';'-separated ideals (Singular) to test Ann against"""
import sys, time
sys.path.insert(0, 'swarm/M86/work')
from lib86 import chart_rows, rowstr_s, res, sing, emit
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P); loc = [x for x in sys.argv[4].split(',') if x]
pts = [x for x in (sys.argv[5] if len(sys.argv) > 5 else '').split(';') if x]
import os
tmo = float(os.environ.get('M86_TMO', 800)); gb = float(os.environ.get('M86_GB', 3))
V, bd, rows = chart_rows(P, unit)
T, U = bd
glob = [v for v in V if v not in bd and v not in loc]; locv = ['s', T, U] + loc
gens = ',\n'.join(rowstr_s(r, V, P, t0, None) for r in rows if r)
code = 'ring r = %d, (%s), (dp(%d), ds(%d));\nideal I = %s;\n' % (P, ','.join(glob + locv), len(glob), len(locv), gens)
code += 'option(redSB);\nideal Is = std(I);\n' + emit('size', 'size(Is)') + emit('dim', 'dim(Is)')
code += emit('TU', 'reduce(%s*%s, Is) == 0' % (T, U)) + emit('T', 'reduce(%s, Is) == 0' % T) + emit('U', 'reduce(%s, Is) == 0' % U)
code += 'ideal Qd = quotient(Is, ideal(%s - %s));\n' % (T, U) + emit('C0', 'size(reduce(Qd, Is)) == 0')
code += 'ideal An = std(quotient(Is, Qd));\n' + emit('An', 'string(dim(An)) + " " + string(size(reduce(1, An)) == 0)')
for i, q in enumerate(pts):
    code += 'ideal A%d = std(An + ideal(%s));\n' % (i, q) + emit('pt%d' % i, 'size(reduce(1, A%d)) == 0' % i)
t1 = time.time(); r = sing(code, timeout=tmo, max_rss_gb=gb, log='swarm/M86/scratch/locpi_%s_%d.log' % (unit, P))
print('== locpi.py: p = %d, chart %s, t = %s + s, ring F_p[%s][%s] localised at 1 + (%s), order (dp, ds); Singular %s, %.0f s, peak %.2f GB, ok %s %s' %
      (P, unit, a, ','.join(glob), ','.join(locv), ','.join(locv), r.version, time.time() - t1, (r.peak_rss_kb or 0) / 1e6, r.ok, '' if r.ok else r.reason))
if not r.ok:
    print('   no answer (unfinished): values so far %s' % {k: v[:60] for k, v in r.raw_values.items()}); sys.exit(3)
v = r.values
print('   standard basis of Ibar O_Pi: %s elements, dim %s' % (v['size'], v['dim']))
print('   (a) %s*%s in Ibar O_Pi: %s   (%s alone: %s, %s alone: %s)' % (T, U, v['TU'], T, v['T'], U, v['U']))
print('   (b) (Ibar : (%s - %s)) = Ibar in O_Pi: %s;  Ann = (Ibar : (Ibar : (%s - %s))): dim, unit = %s' % (T, U, v['C0'], T, U, v['An']))
for i, q in enumerate(pts):
    print('       Ann + (%s) is the unit ideal: %s   [1: (b) holds at that point]' % (q, v['pt%d' % i]))
