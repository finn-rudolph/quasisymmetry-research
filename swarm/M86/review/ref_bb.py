# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: second engine for (B1) and (K1) of Proposition K (swarm/M86/theorem.md Sec. 3) at the corner
points over t0 where theta = T fails: Singular alone (no msolve), own chart transform (reflib.py), modulo q.
  J2 = Ibar + (T^2, T*U) + (zg g - 1)  (rows with the terms divisible by T^2 dropped), t a variable, degrevlex;
  Qb = (J2 : T): BB = V(Qb) is where (T1f) with theta = T fails (Lemma B); D = Qb ∩ F_q[t];
  B = Qb + (t - t0): the bad points over t0, their degrees; (B1): B reduced and (Qb : (t - t0)) + B = (1);
  (K1) by Corollary M'': T*U in K'' = Ibar + (T^2) + T*U*B (and T not in K'').
usage: ref_bb.py UNIT q t0      (UNIT = utT or vtT; the second boundary variable is U resp. W)"""
import sys, time
sys.path.insert(0, 'swarm/M86/review')
from reflib import chart_rows, SPEC, GUARD
from qslib.singular import run, emit
unit, q, t0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
V, bd, rows, h = chart_rows(SPEC[unit], q, drop_div=('T', 2))
T, U = bd
others = [v for v in V if v not in bd]
order = [T, U] + others + ['zg', 't']
elim = '*'.join(order[:-1])
code = 'LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\n' % (q, ','.join(order))
code += 'ideal J2 = %s,\n%s^2, %s*%s, %s;\n' % (',\n'.join(rows), T, T, U, GUARD)
code += 'int tt = rtimer;\nideal G = std(J2);\n' + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G)) + " " + string(rtimer - tt)')
code += 'ideal Qb = std(quotient(G, %s));\n' % T + emit('Qb', 'string(size(Qb)) + " " + string(dim(Qb)) + " " + string(vdim(Qb))')
code += 'ideal E = eliminate(Qb, %s);\n' % elim + emit('D', 'string(E)')
code += 'ideal B = std(Qb + ideal(t - %d));\n' % t0 + emit('B', 'string(dim(B)) + " " + string(vdim(B))')
code += ('list L = minAssGTZ(B); int i; int s = 0; string pts = ""; ideal pq;\n'
         'for (i = 1; i <= size(L); i++) { pq = std(L[i]); s = s + vdim(pq); pts = pts + string(vdim(pq)) + ": " + string(pq) + " ;; "; }\n'
         + emit('pts', 'pts') + emit('sumdeg', 's'))
code += 'ideal B1 = std(quotient(Qb, ideal(t - %d)) + B);\n' % t0 + emit('B1', 'string(size(reduce(1, B1)) == 0)')
code += ('ideal K = %s,\n%s^2, %s*%s*B, %s;\n' % (',\n'.join(rows), T, T, U, GUARD)
         + 'tt = rtimer;\nideal GK = std(K);\n' + emit('GK', 'string(size(GK)) + " " + string(dim(GK)) + " " + string(mult(GK)) + " " + string(rtimer - tt)')
         + emit('TU', 'string(reduce(%s*%s, GK) == 0)' % (T, U)) + emit('T', 'string(reduce(%s, GK) == 0)' % T)
         + emit('KJ2', 'string(size(reduce(G, GK)) == 0)'))
t1 = time.time()
r = run(code, timeout=1500, max_rss_gb=2.5, cores='0-3')
print('== ref_bb.py %s q=%d t0=%d; exact rows sha256 %s; own transform; Singular alone; %s' % (unit, q, t0, h, time.strftime('%Y-%m-%d %H:%M')))
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far: %s' % (r.reason, {k: v[:80] for k, v in r.raw_values.items()}))
    sys.exit(3)
v = r.values
print('   J2: size, dim, mult, seconds = %s' % v['G'])
print('   Qb = (J2 : %s): size, dim, vdim = %s' % (T, v['Qb']))
print('   D = Qb ∩ F_q[t] = %s' % v['D'][:400])
print('   B = Qb + (t - %d): dim, vdim = %s; sum of the degrees of its points = %s; points: %s' % (t0, v['B'], v['sumdeg'], v['pts'][:900]))
print('   (B1): (Qb : (t - t0)) + B = (1): %s; B reduced: %s' % (v['B1'], v['sumdeg'] == v['B'].split()[1]))
print('   K\'\' = Ibar + (%s^2) + %s*%s*B + guard: size, dim, mult, seconds = %s; K\'\' = J2: %s' % (T, T, U, v['GK'], v['KJ2']))
print('   (K1): %s*%s in K\'\': %s   (%s in K\'\': %s, must be 0)   [%.0f s in all]' % (T, U, v['TU'], T, v['T'], time.time() - t1))
