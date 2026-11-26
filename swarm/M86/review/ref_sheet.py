# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: a second engine for hypothesis (B2) of Proposition K (swarm/M86/theorem.md Sec. 3), not through
Lemma S: in the corner chart itself, modulo q, t a variable, Singular alone, own chart transform (reflib.py).
  E = Ibar + (U) + (zg g - 1) (the rows with the terms divisible by U dropped); Sat = (E : T^infinity) (iterated
  quotients); V(Sat) is the closure of V(E) minus {T = 0}. By Lemma D (3) of theorem.md, (B2) holds at a bad point q
  (where (B1) holds) iff some prime P with Ibar + U in P, T not in P lies in q, i.e. iff q lies in V(Sat).
  For each bad point over t0 (the minimal primes of ((Ibar + (T^2, T U)) : T) + (t - t0)): Sat in q?
usage: ref_sheet.py UNIT q t0      (UNIT = utT, vtT)"""
import sys, time
sys.path.insert(0, 'swarm/M86/review')
from reflib import chart_rows, SPEC, GUARD
from qslib.singular import run, emit
unit, q, t0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
spec = SPEC[unit]
V, bd, rowsU, h = chart_rows(spec, q, drop_div=(SPEC[unit].split('bd=')[1].split(';')[0].split(',')[1], 1))
T, U = bd
_, _, rows2, _ = chart_rows(spec, q, drop_div=('T', 2))
others = [v for v in V if v not in bd]
order = [T, U] + others + ['zg', 't']
code = 'LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\n' % (q, ','.join(order))
code += 'ideal E = %s,\n%s, %s;\n' % (',\n'.join(rowsU), U, GUARD)
code += ('int tt = rtimer;\nideal Sa = std(E); ideal Sn = std(quotient(Sa, %s)); int e = 0;\n'
         'while (size(reduce(Sn, Sa)) > 0 and e < 60) { Sa = Sn; Sn = std(quotient(Sa, %s)); e++; }\n' % (T, T)
         + emit('Sat', 'string(e) + " " + string(size(Sa)) + " " + string(dim(Sa)) + " " + string(mult(Sa)) + " " + string(rtimer - tt)'))
code += 'ideal SaT = std(Sa + ideal(%s, t - %d));\n' % (T, t0) + emit('SaT', 'string(dim(SaT)) + " " + string(vdim(SaT))')
code += ('list LS = minAssGTZ(SaT); int i; string s = "";\n'
         'for (i = 1; i <= size(LS); i++) { s = s + string(std(LS[i])) + " ;; "; }\n' + emit('limits', 's'))
code += ('ideal J2 = %s,\n%s^2, %s*%s, %s;\n' % (',\n'.join(rows2), T, T, U, GUARD)
         + 'ideal B = std(std(quotient(std(J2), %s)) + ideal(t - %d));\nlist L = minAssGTZ(B); string r = ""; ideal pq;\n' % (T, t0)
         + 'for (i = 1; i <= size(L); i++) { pq = std(L[i]); r = r + string(pq) + " : Sat inside: " + string(size(reduce(Sa, pq)) == 0) + " ;; "; }\n'
         + emit('pts', 'r'))
t1 = time.time()
r = run(code, timeout=1500, max_rss_gb=2.5, cores='0-3')
print('== ref_sheet.py %s q=%d t0=%d; exact rows sha256 %s; own transform; Singular alone; %s' % (unit, q, t0, h, time.strftime('%Y-%m-%d %H:%M')))
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far: %s' % (r.reason, {a: b[:80] for a, b in r.raw_values.items()}))
    sys.exit(3)
v = r.values
print('   Sat = (Ibar + %s : %s^inf): quotient steps, size, dim, mult, seconds = %s' % (U, T, v['Sat']))
print('   V(Sat) ∩ {%s = 0, t = %d}: dim, vdim = %s; points: %s' % (T, t0, v['SaT'], v['limits'][:900]))
print('   bad points over t0 and whether V(Sat) passes through them ((B2)): %s' % v['pts'][:1200])
print('   [%.0f s in all]' % (time.time() - t1))
