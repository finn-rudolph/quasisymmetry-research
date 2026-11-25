# Last updated 2026-11-25 08:41 by M86 (Claude Fable 5.2)
"""M86: WHERE does (T1f) with theta = T fail at the corner points of a corner chart, exactly (family modulo P)?
J2 := Ibar + (T^2, U*T) + (zg g - 1) in F_P[chart variables, zg, t] (the ideal of M83's certificate, localised at the
corner U = 0). For a maximal ideal q containing T and U:  T in Ibar_q  <=>  T in (J2)_q  <=>  q not in V(J2 : T)
(if T = i + T^2 a + U T b then (1 - T a - U b) T = i, and 1 - T a - U b is a unit at q; conversely Ibar is in J2).
So B := V(J2 : T) is the exact set of points at which (T1f) fails for theta = T. This script computes the degrevlex
basis of J2 (msolve), then in Singular Q := (J2 : T), its dimension, Q ∩ F_P[t] (= M83's D), and the points of B
over given residues t0 (minimal primes of Q + (t - t0)), and hypothesis (B1) of theorem.md Sec. 3 there: the fibre
Q + (t - t0) is reduced and t - t0 lies in Q locally at each of its points, so Q = m_q.
usage: badpts.py P UNIT t0[,t0...] [threads]     (UNIT = utT, vtT, rtT)"""
import sys, time
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit
from chartlib import toric_setup
P = int(sys.argv[1]); unit = sys.argv[2]; t0s = sys.argv[3].split(','); th = int(sys.argv[4]) if len(sys.argv) > 4 else 4
V, bd, A = toric_setup(spec(unit)); T, U = bd
order = [v for v in V if v not in bd] + [U, 'zg', T, 't']
polys = fam_polys(P, unit, order, drop=(2, [T]), extra=['%s^2' % T, '%s*%s' % (U, T)])
run = ms_basis(P, polys, order, 'J2_%s_%d' % (unit, P), threads=th)
a = run.answer
print('== badpts.py: p = %d, chart %s, J2 = Ibar + (%s^2, %s*%s) + guard, order %s: msolve %s' % (P, unit, T, U, T, ','.join(order), run.summary()))
if not a.ok:
    print('   msolve NO ANSWER (%s): unfinished' % a.reason); sys.exit(3)
gens = ',\n'.join(g.replace(' ', '') for g in a.basis)
code = 'LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (P, ','.join(order), gens)
code += emit('J2', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
code += 'ideal Jq = std(quotient(G, ideal(%s)));\n' % T + emit('Q', 'string(size(Jq)) + " " + string(dim(Jq)) + " " + string(mult(Jq))')
code += 'ideal E = eliminate(Jq, %s);\n' % '*'.join(order[:-1]) + emit('D', 'E')
code += 'int i; string s; list L; ideal B; ideal q;\n'
for a_ in t0s:
    k = a_.replace('/', '_').replace('-', 'm')
    code += 'B = std(Jq + ideal(t - %d));\n' % res(a_, P) + emit('B_' + k, 'string(dim(B)) + " " + string(mult(B))')
    code += 'ideal B1_%s = std(quotient(Jq, ideal(t - %d)) + B);\n' % (k, res(a_, P)) + emit('B1_' + k, 'size(reduce(1, B1_%s)) == 0' % k)
    code += ('s = "";\nif (dim(B) >= 0) { L = minAssGTZ(B);\nfor (i = 1; i <= size(L); i++) { q = std(L[i]); s = s + "[" + string(dim(q)) + "," + string(mult(q)) + "] " + string(q) + " ;; "; } }\n'
             + emit('pts_' + k, 's'))
t1 = time.time(); r = sing(code, timeout=800)
if not r.ok:
    print('   Singular: no answer (%s): unfinished; %s' % (r.reason, r.output[-300:].replace('\n', ' | '))); sys.exit(3)
v = r.values
print('   Singular %s, %.0f s. J2: elements, dim, mult = %s.  Q = (J2 : %s): elements, dim, mult = %s' % (r.version, time.time() - t1, v['J2'], T, v['Q']))
print('   Q ∩ F_p[t] (with the guard inverse; = the certificate polynomial D): %s' % v['D'][:300])
for a_ in t0s:
    k = a_.replace('/', '_').replace('-', 'm')
    print('   over t0 = %s (%d): Q + (t - t0): dim, mult = %s  [dim -1: (T1f) with theta = %s holds at every corner point over t0]' % (a_, res(a_, P), v['B_' + k], T))
    tot = 0
    for q in v.get('pts_' + k, '').split(' ;; '):
        if q.strip():
            print('      bad point [dim, mult]: ' + q[:300]); tot += int(q.split(']')[0].split(',')[1])
    if tot:
        mlt = int(v['B_' + k].split()[1]); red = (tot == mlt)
        print('      sum of the degrees of the points: %d, mult %d: the fibre of (J2 : %s) over t0 is %s;  ((J2 : %s) : (t - t0)) + (J2 : %s) + (t - t0) is the unit ideal: %s   => hypothesis (B1) ((J2 : %s) = m_q at every bad point over t0): %s'
              % (tot, mlt, T, 'reduced' if red else 'NOT reduced', T, T, v['B1_' + k], T, 'HOLDS' if red and v['B1_' + k] == '1' else 'FAILS'))
