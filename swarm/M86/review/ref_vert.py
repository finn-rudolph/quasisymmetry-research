# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: second engine for Corollary V0 / Lemma V2 (swarm/M86/theorem.md Sec. 4): Singular alone (no
msolve), own chart transform (reflib.py), modulo q, t a variable, degrevlex.
  G = std(Jbar_k), Jbar_k = Ibar + (tau^k) + (zg g - 1)  (rows with the terms divisible by tau^k dropped);
  flat: (G : (t - t0)) = G  (no (t - t0)-torsion: Corollary V0 applies at every point over t0);
  if not flat: Sat = (G : (t - t0)^infinity), the support of Gamma = Sat/G over t0, B0 = ((Ibar + tau^2) : tau) + (t - t0),
  TEST (V2): (G : B0) ∩ Sat = G, and for each f in FLIST: (G : f) ∩ Sat = G (f a nonzerodivisor on Gamma).
usage: ref_vert.py UNIT k q t0 [FLIST]"""
import sys, time, os
sys.path.insert(0, 'swarm/M86/review')
from reflib import chart_rows, SPEC, GUARD
from qslib.singular import run, emit
unit, k, q, t0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
flist = [x for x in (sys.argv[5] if len(sys.argv) > 5 else '').split(',') if x]
V, bd, rows, h = chart_rows(SPEC[unit], q, drop_div=('tau', k))
_, _, rows2, _ = chart_rows(SPEC[unit], q, drop_div=('tau', 2))
order = [v for v in V if v != 'tau'] + ['zg', 'tau', 't']
ordr = '(dp(%d), dp(1))' % (len(order) - 1) if os.environ.get('REF_ORD') == 'block' else 'dp'
code = 'LIB "primdec.lib";\nring r = %d, (%s), %s;\noption(redSB);\n' % (q, ','.join(order), ordr)
code += 'ideal J = %s,\ntau^%d, %s;\n' % (',\n'.join(rows), k, GUARD)
code += 'int tt = rtimer;\nideal G = std(J);\n' + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G)) + " " + string(rtimer - tt)')
code += 'ideal Qt = std(quotient(G, ideal(t - %d)));\nint flat = (size(reduce(Qt, G)) == 0);\n' % t0 + emit('flat', 'string(flat)')
code += ('if (flat == 0) {\n ideal Sa = Qt; ideal Sn = std(quotient(Sa, ideal(t - %d))); int e = 1;\n'
         ' while (size(reduce(Sn, Sa)) > 0 and e < 30) { Sa = Sn; Sn = std(quotient(Sa, ideal(t - %d))); e++; }\n' % (t0, t0)
         + ' ' + emit('e', 'string(e) + " " + string(size(Sa)) + " " + string(dim(Sa)) + " " + string(mult(Sa))')
         + ' ideal An = std(quotient(G, Sa)); list L = minAssGTZ(An); int i; string s = "";\n'
         ' for (i = 1; i <= size(L); i++) { s = s + string(std(L[i])) + " ;; "; }\n ' + emit('An', 's')
         + ' ideal J2 = %s,\ntau^2, %s;\n' % (',\n'.join(rows2), GUARD)
         + ' ideal B0 = std(std(quotient(std(J2), tau)) + ideal(t - %d));\n' % t0 + ' ' + emit('B0', 'string(dim(B0)) + " " + string(mult(B0)) + " " + string(B0)')
         + ' ideal E0 = intersect(quotient(G, B0), Sa);\n ' + emit('V2', 'string(size(reduce(E0, G)) == 0)'))
for i, f in enumerate(flist):
    code += ' ideal F%d = intersect(quotient(G, ideal(%s)), Sa);\n ' % (i, f) + emit('f%d' % i, 'string(size(reduce(F%d, G)) == 0)' % i)
code += '}\n'
t1 = time.time()
r = run(code, timeout=float(os.environ.get("REF_TMO", 1500)), max_rss_gb=2.8, cores="0-3")
print('== ref_vert.py %s k=%d q=%d t0=%d; exact rows sha256 %s; own transform; Singular alone, order %s; %s' % (unit, k, q, t0, h, ordr, time.strftime('%Y-%m-%d %H:%M')))
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far: %s' % (r.reason, {a: b[:80] for a, b in r.raw_values.items()}))
    sys.exit(3)
v = r.values
print('   Jbar_%d: size, dim, mult, seconds = %s' % (k, v['G']))
print('   (Jbar_%d : (t - t0)) = Jbar_%d (no (t - t0)-torsion): %s' % (k, k, v['flat']))
if v['flat'] == '0':
    print('   Sat: e, size, dim, mult = %s; minimal primes of the support of Gamma: %s' % (v['e'], v['An'][:600]))
    print('   B0: dim, mult, gens = %s' % v['B0'][:400])
    print('   TEST (V2): (Jbar_%d : B0) ∩ Sat = Jbar_%d: %s' % (k, k, v['V2']))
    for i, f in enumerate(flist):
        print('   %s nonzerodivisor on Gamma: %s' % (f, v['f%d' % i]))
print('   [%.0f s in all]' % (time.time() - t1))
