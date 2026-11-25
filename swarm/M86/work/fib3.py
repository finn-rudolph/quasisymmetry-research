# Last updated 2026-11-25 07:45 by M86 (Claude Fable 5.2)
"""M86: the FIBRE over a residue t0 of a corner chart modulo P: the chart ideal Ibar(t0) (23 rows), with T, with the
second boundary variable, with both (the corner locus): dimension, multiplicity, minimal primes (Singular minAssGTZ).
usage: fib3.py P UNIT t0     (UNIT = utT, vtT, rtT)"""
import sys, time
sys.path.insert(0, 'swarm/M86/work')
from lib86 import chart_rows, rowstr_s, res, sing, emit
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P)
V, bd, rows = chart_rows(P, unit)
T, U = bd
gens = ',\n'.join(rowstr_s(r, V, P, t0, 1) for r in rows if r)
code = 'LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal I = %s;\n' % (P, ','.join(V), gens)
code += 'ideal Is = std(I);\n' + emit('I', 'string(dim(Is)) + " " + string(mult(Is))')
code += emit('TUinI', 'reduce(%s*%s, Is) == 0' % (T, U)) + emit('TinI', 'reduce(%s, Is) == 0' % T) + emit('UinI', 'reduce(%s, Is) == 0' % U)
for nm, extra in (('IT', T), ('IU', U), ('ITU', T + '*' + U), ('C', T + ',' + U)):
    code += 'ideal K_%s = std(I + ideal(%s));\n' % (nm, extra) + emit(nm, 'string(dim(K_%s)) + " " + string(mult(K_%s))' % (nm, nm))
code += 'list L = minAssGTZ(K_C);\n' + emit('nC', 'size(L)')
code += 'int i; string s = "";\nfor (i = 1; i <= size(L); i++) { ideal q = std(L[i]); s = s + "[" + string(dim(q)) + "," + string(mult(q)) + "] " + string(q) + " ;; "; }\n' + emit('minC', 's')
t1 = time.time(); r = sing(code, timeout=800)
print('== fib3.py: p = %d, chart %s (vars %s), fibre over t0 = %s (%d); Singular %s, %.0f s, ok %s %s' % (P, unit, ','.join(V), a, t0, r.version, time.time() - t1, r.ok, '' if r.ok else r.reason))
if not r.ok:
    print('   no answer (unfinished): ' + r.output[-300:].replace('\n', ' | ')); sys.exit(3)
v = r.values
print('   Ibar(t0): dim, mult = %s;  %s*%s in Ibar(t0): %s;  %s in it: %s;  %s in it: %s' % (v['I'], T, U, v['TUinI'], T, v['TinI'], U, v['UinI']))
print('   Ibar(t0) + (%s): dim, mult = %s;  + (%s): %s;  + (%s*%s): %s;  corner locus Ibar(t0) + (%s, %s): %s' % (T, v['IT'], U, v['IU'], T, U, v['ITU'], T, U, v['C']))
print('   minimal primes of the corner locus (%s): [dim, mult] generators' % v['nC'])
for q in v['minC'].split(' ;; '):
    if q.strip(): print('      ' + q[:400])
