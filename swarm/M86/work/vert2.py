# Last updated 2026-11-25 13:36 by M86 (Claude Fable 5.2)
"""M86: hypothesis (V2) of Proposition V (theorem.md Sec. 4) for a unit with one boundary variable theta, order k,
at a residue t0, modulo P: does a VERTICAL associated prime of Sbar/Jbar_k (Jbar_k = Ibar + theta^k) lie in the set
BB_1 over t0 where the order of theta is larger than 1?
  G := degrevlex basis of Jbar_k + (zg g - 1), t a variable (msolve; the cached basis of work/vert.py is reused);
  s := t - t0;  Sat := (G : s^infinity) (iterated quotients);  Gamma := Sat/G, the s-torsion of Sbar/Jbar_k: its
  associated primes are exactly the associated primes of Sbar/Jbar_k that contain s (the vertical ones over t0).
  An := (G : Sat): V(An) is the support of Gamma; its minimal primes are printed.
  BB := ((Ibar + theta^2) : theta);  B0 := BB + (s)  (V(B0) = BB_1 over t0).
  TEST:  (G : B0) ∩ Sat = G   <=>   Hom(Sbar/B0, Gamma) = 0   <=>   no associated prime of Gamma contains B0
         <=>  no vertical associated prime over t0 lies in BB_1:  (V2) at every point over t0.
  If it fails: the annihilator of ((G : B0) ∩ Sat)/G and its minimal primes (where the bad associated primes are).
  For each f of FLIST the same test with (f) in place of B0 (f a nonzerodivisor on Gamma).
usage: vert2.py P UNIT k t0 [threads] [timeout] [FLIST, e.g. y2]"""
import sys, time, os
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit
from chartlib import toric_setup
P = int(sys.argv[1]); unit = sys.argv[2]; k = int(sys.argv[3]); a = sys.argv[4]; t0 = res(a, P)
th = int(sys.argv[5]) if len(sys.argv) > 5 else 4; tmo = float(sys.argv[6]) if len(sys.argv) > 6 else 700
flist = [x for x in (sys.argv[7] if len(sys.argv) > 7 else '').split(',') if x]
V, bd, A = toric_setup(spec(unit)); assert len(bd) == 1; th_ = bd[0]
order = [v for v in V if v not in bd] + ['zg', th_, 't']
sb = lambda b: ',\n'.join(g.replace(' ', '') for g in b)
bases = {}
for kk in sorted({k, 2}):
    run = ms_basis(P, fam_polys(P, unit, order, drop=(kk, [th_]), extra=['%s^%d' % (th_, kk)]), order, 'Jk_%s_k%d_%d' % (unit, kk, P), threads=th, timeout=tmo)
    print('== vert2.py: p = %d, chart %s, Jbar_%d = Ibar + (%s^%d) + guard, order %s (degrevlex): msolve %s' % (P, unit, kk, th_, kk, ','.join(order), run.summary()), flush=True)
    if not run.answer.ok:
        print('   msolve NO ANSWER (%s): unfinished' % run.answer.reason); sys.exit(3)
    bases[kk] = run.answer.basis
lst = ('proc pts(ideal B) { string s = ""; if (dim(B) >= 0) { list L = minAssGTZ(B); int i; ideal q; for (i = 1; i <= size(L); i++) { q = std(L[i]); '
       's = s + "[" + string(dim(q)) + "," + string(mult(q)) + "] " + string(q) + " ;; "; } } return(s); }\n')
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\n' % (P, ','.join(order)) + lst
        + 'ideal G = %s;\nattrib(G, "isSB", 1);\n' % sb(bases[k])
        + 'ideal Sa = G; ideal Sn = std(quotient(G, ideal(t - %d))); int e = 0;\nwhile (size(reduce(Sn, Sa)) > 0 and e < 30) { Sa = Sn; Sn = std(quotient(Sa, ideal(t - %d))); e++; }\n' % (t0, t0)
        + emit('e', 'e') + emit('Sat', 'string(size(Sa)) + " " + string(dim(Sa)) + " " + string(mult(Sa))') + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
        + 'ideal An = std(quotient(G, Sa));\n' + emit('An', 'string(dim(An)) + " " + string(mult(An))') + emit('Anp', 'pts(An)')
        + 'ideal G2 = %s;\nattrib(G2, "isSB", 1);\nideal B0 = std(std(quotient(G2, ideal(%s))) + ideal(t - %d));\n' % (sb(bases[2]), th_, t0) + emit('B0', 'string(dim(B0)) + " " + string(mult(B0))')
        + 'ideal E0 = intersect(quotient(G, B0), Sa);\n' + emit('V2', 'size(reduce(E0, G)) == 0')
        + 'ideal A2 = std(quotient(G, E0));\n' + emit('A2', 'string(dim(A2)) + " " + string(mult(A2))') + emit('A2p', 'pts(A2)'))
for i, f in enumerate(flist):
    code += 'ideal F%d = intersect(quotient(G, ideal(%s)), Sa);\n' % (i, f) + emit('f%d' % i, 'size(reduce(F%d, G)) == 0' % i)
t1 = time.time(); r = sing(code, timeout=tmo)
if not r.ok:
    print('   Singular: no answer (%s): unfinished; values so far: %s' % (r.reason, {x: y[:70] for x, y in r.raw_values.items()})); sys.exit(3)
v = r.values
def show(s, n=6):
    q = [x.strip() for x in s.split(' ;; ') if x.strip()]
    return ''.join('\n         [dim, mult] %s' % x[:230] for x in q[:n]) + ('\n         ... %d more' % (len(q) - n) if len(q) > n else '')
print('   Singular %s, %.0f s. Jbar_%d: elements, dim, mult = %s;  Sat = (Jbar_%d : (t - t0)^e), e = %s: elements, dim, mult = %s' % (r.version, time.time() - t1, k, v['G'], k, v['e'], v['Sat']))
print('   support of the (t - t0)-torsion Gamma = Sat/Jbar_%d, t0 = %s: An = (Jbar_%d : Sat): dim, mult = %s; minimal primes:%s' % (k, a, k, v['An'], show(v['Anp'])))
print('   B0 = ((Ibar + %s^2) : %s) + (t - t0): dim, mult = %s' % (th_, th_, v['B0']))
print('   TEST (V2): (Jbar_%d : B0) ∩ Sat = Jbar_%d: %s   [1: no vertical associated prime over t0 lies in BB_1; 0: some do, inside V(A2): dim, mult = %s]%s'
      % (k, k, v['V2'], v['A2'], show(v['A2p']) if v['V2'] == '0' else ''))
for i, f in enumerate(flist):
    print('   %s is a nonzerodivisor on Gamma ((Jbar_%d : %s) ∩ Sat = Jbar_%d): %s' % (f, k, f, k, v['f%d' % i]))
