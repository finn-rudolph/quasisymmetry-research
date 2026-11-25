# Last updated 2026-11-25 09:28 by M86 (Claude Fable 5.2)
"""M86: is U a nonzerodivisor on Sbar/(Ibar + T) at the corner points over t0 (family modulo P)?  (Remark after
Proposition K, theorem.md Sec. 3: if so, no associated prime of Sbar_q/(Ibar + T U)_q contains both T and U, and
Theorem L applies in its transfer form, Corollary T, at q: every associated prime of the special fibre is the sheet c
or a prime of Ibar + T that does not contain U.) Not needed for Proposition K; it is the (L1)-type information.
J1 := Ibar + (T) + (zg g - 1), degrevlex basis (msolve); Singular: Qa := (J1 : U), An := (J1 : Qa) (the annihilator
of (J1 : U)/J1: U is a nonzerodivisor exactly off V(An)); An + (U, t - t0); the minimal primes of An that meet U = 0
over t0.
usage: alpha.py P UNIT t0 [threads]"""
import sys, time
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit
from chartlib import toric_setup
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P); th = int(sys.argv[4]) if len(sys.argv) > 4 else 2
V, bd, A = toric_setup(spec(unit)); T, U = bd
order = [v for v in V if v not in bd] + [U, 'zg', T, 't']
polys = fam_polys(P, unit, order, drop=(1, [T]), extra=[T])
run = ms_basis(P, polys, order, 'J1_%s_%d' % (unit, P), threads=th, timeout=600)
an = run.answer
print('== alpha.py: p = %d, chart %s, J1 = Ibar + (%s) + guard, order %s: msolve %s' % (P, unit, T, ','.join(order), run.summary()), flush=True)
if not an.ok:
    print('   msolve NO ANSWER (%s): unfinished' % an.reason); sys.exit(3)
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (P, ','.join(order), ',\n'.join(g.replace(' ', '') for g in an.basis))
        + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
        + 'ideal Qa = std(quotient(G, ideal(%s)));\n' % U + emit('eq', 'size(reduce(Qa, G)) == 0')
        + 'ideal An = std(quotient(G, Qa));\n' + emit('An', 'string(dim(An)) + " " + string(mult(An))')
        + 'ideal A0 = std(An + ideal(%s, t - %d));\n' % (U, t0) + emit('A0', 'string(dim(A0)) + " " + string(mult(A0))') + emit('A0u', 'size(reduce(1, A0)) == 0')
        + 'string s = ""; int i; if (dim(A0) >= 0) { list L = minAssGTZ(A0); for (i = 1; i <= size(L); i++) { ideal q = std(L[i]); s = s + "[" + string(dim(q)) + "," + string(mult(q)) + "] " + string(q) + " ;; "; } }\n' + emit('pts', 's'))
t1 = time.time(); r = sing(code, timeout=700)
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far %s' % (r.reason, {k: v[:80] for k, v in r.raw_values.items()})); sys.exit(3)
v = r.values
print('   Singular %s, %.0f s. J1: elements, dim, mult = %s;  (J1 : %s) = J1 on the whole chart: %s;  An = (J1 : (J1 : %s)): dim, mult = %s' % (r.version, time.time() - t1, v['G'], U, v['eq'], U, v['An']))
print('   An + (%s, t - t0), t0 = %s: unit ideal: %s (dim, mult = %s)   [1: %s is a nonzerodivisor on Sbar_q/(Ibar + %s)_q at every corner point q over t0]' % (U, a, v['A0u'], v['A0'], U, T))
for q in v['pts'].split(' ;; '):
    if q.strip(): print('      where it fails over t0 [dim, mult]: ' + q[:300])
