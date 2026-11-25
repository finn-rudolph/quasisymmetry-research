# Last updated 2026-11-25 12:40 by M86 (Claude Fable 5.2)
"""M86: a unit with one boundary variable theta (wt-charts) and order k at a residue t0: WHERE over t0 does the
family modulo P, Sbar/Jbar_k with Jbar_k = Ibar + (theta^k), have (t - t0)-torsion, and does that locus meet the set
BB_1 where the order of theta is larger than 1?   (theorem.md Sec. 4.)
  G_k := degrevlex basis of Jbar_k + (zg g - 1), t a variable (msolve).
  Singular: Qt := (G_k : (t - t0)); An := (G_k : Qt) (the annihilator of the (t - t0)-torsion: every associated prime
  of Sbar/Jbar_k that contains t - t0 contains An); A0 := An + (t - t0); its minimal primes.
  G_2' := degrevlex basis of Ibar + (theta^2) + guard (msolve); BB1 := (G_2' : theta)  (theta is in Ibar_q iff q is
  not in V(BB1): Lemma B of Sec. 3 with one boundary variable); BB1 + (t - t0): its minimal primes;
  A0 + BB1: the unit ideal iff no associated prime over t0 lies in BB_1.
usage: vert.py P UNIT k t0 [threads] [timeout]      (M86_BLOCK=1: block order instead of degrevlex)"""
import sys, time, os
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit
from chartlib import toric_setup
P = int(sys.argv[1]); unit = sys.argv[2]; k = int(sys.argv[3]); a = sys.argv[4]; t0 = res(a, P)
th = int(sys.argv[5]) if len(sys.argv) > 5 else 4; tmo = float(sys.argv[6]) if len(sys.argv) > 6 else 700
V, bd, A = toric_setup(spec(unit)); assert len(bd) == 1; th_ = bd[0]
order = [v for v in V if v not in bd] + ['zg', th_, 't']
BLOCK = os.environ.get('M86_BLOCK', '') == '1'      # block order (chart variables, then t), as M83's families
sb = lambda b: ',\n'.join(g.replace(' ', '') for g in b)
bases = {}
for kk in sorted({k, 2}):
    run = ms_basis(P, fam_polys(P, unit, order, drop=(kk, [th_]), extra=['%s^%d' % (th_, kk)]), order, 'Jk%s_%s_k%d_%d' % ('b' if BLOCK else '', unit, kk, P), threads=th, timeout=tmo, elim=(len(order) - 1 if BLOCK else 0))
    print('== vert.py: p = %d, chart %s, Jbar_%d = Ibar + (%s^%d) + guard, order %s (%s): msolve %s' % (P, unit, kk, th_, kk, ','.join(order), 'block order, t last' if BLOCK else 'degrevlex', run.summary()), flush=True)
    if not run.answer.ok:
        print('   msolve NO ANSWER (%s): unfinished' % run.answer.reason); sys.exit(3)
    bases[kk] = run.answer.basis
lst = ('string s; int i; list L; ideal q;\nproc pts(ideal B) { string s = ""; if (dim(B) >= 0) { list L = minAssGTZ(B); int i; ideal q; for (i = 1; i <= size(L); i++) { q = std(L[i]); '
       's = s + "[" + string(dim(q)) + "," + string(mult(q)) + "] " + string(q) + " ;; "; } } return(s); }\n')
code = ('LIB "primdec.lib";\nring r = %d, (%s), %s;\n' % (P, ','.join(order), '(dp(%d), dp(1))' % (len(order) - 1) if BLOCK else 'dp') + lst
        + 'ideal G = %s;\nattrib(G, "isSB", 1);\n' % sb(bases[k]) + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
        + 'ideal Qt = std(quotient(G, ideal(t - %d)));\n' % t0 + emit('flat', 'size(reduce(Qt, G)) == 0')
        + 'ideal An = std(quotient(G, Qt));\nideal A0 = std(An + ideal(t - %d));\n' % t0 + emit('A0', 'string(dim(A0)) + " " + string(mult(A0))') + emit('A0p', 'pts(A0)')
        + 'ideal G2 = %s;\nattrib(G2, "isSB", 1);\nideal BB = std(quotient(G2, ideal(%s)));\n' % (sb(bases[2]), th_) + emit('BB', 'string(dim(BB)) + " " + string(mult(BB))')
        + 'ideal B0 = std(BB + ideal(t - %d));\n' % t0 + emit('B0', 'string(dim(B0)) + " " + string(mult(B0))') + emit('B0p', 'pts(B0)')
        + 'ideal AB = std(A0 + BB);\n' + emit('AB', 'string(dim(AB)) + " " + string(mult(AB)) + " " + string(size(reduce(1, AB)) == 0)') + emit('ABp', 'pts(AB)'))
t1 = time.time(); r = sing(code, timeout=tmo)
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far: %s' % (r.reason, {x: y[:70] for x, y in r.raw_values.items()})); sys.exit(3)
v = r.values
def show(s, n=6):
    q = [x.strip() for x in s.split(' ;; ') if x.strip()]
    return ''.join('\n         [dim, mult] %s' % x[:230] for x in q[:n]) + ('\n         ... %d more' % (len(q) - n) if len(q) > n else '')
print('   Singular %s, %.0f s. Jbar_%d: elements, dim, mult = %s;  (Jbar_%d : (t - t0)) = Jbar_%d on the whole chart (no (t - t0)-torsion): %s' % (r.version, time.time() - t1, k, v['G'], k, k, v['flat']))
print('   torsion locus over t0 = %s: A0 = (Jbar_%d : (Jbar_%d : (t - t0))) + (t - t0): dim, mult = %s; minimal primes:%s' % (a, k, k, v['A0'], show(v['A0p'])))
print('   BB_1 = V((Ibar + %s^2) : %s): dim, mult = %s; over t0: dim, mult = %s; minimal primes:%s' % (th_, th_, v['BB'], v['B0'], show(v['B0p'])))
print('   A0 + BB1: dim, mult, unit = %s   [unit 1: no associated prime of Sbar/Jbar_%d over t0 lies in BB_1]%s' % (v['AB'], k, show(v['ABp'])))
