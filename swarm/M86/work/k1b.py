# Last updated 2026-11-25 09:08 by M86 (Claude Fable 5.2)
"""M86: (K1) of theorem.md Sec. 3 at the bad corner points over t0, in the form of Lemma M' (theorem.md Sec. 3):
under (B1) and (B2),   T*U in Ibar_q   <=>   T*U in (Ibar + (T^2))_q,
so only the rows modulo T^2 are needed. Steps:
  (1) msolve: degrevlex basis G' of J' := Ibar + (T^2) + (zg g - 1), t a variable (rows modulo T^2);
  (2) Singular: Qk := (J' : T*U); the bad points over t0: B := (J2 : T) + (t - t0) from the cached basis of
      work/badpts.py (same variable order); test: Qk + B is the unit ideal  <=>  T*U lies in (Ibar + T^2)_q at every
      bad point q over t0.
Also printed: T in J'_q at the bad points (it must be 0 there: they are bad), and dim Qk.
usage: k1b.py P UNIT t0 [threads] [timeout]     (UNIT = utT, vtT). Exit status 3 without an answer."""
import sys, time, os
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit, SCR
from chartlib import toric_setup
from qslib import msolve
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P)
th = int(sys.argv[4]) if len(sys.argv) > 4 else 4; tmo = float(sys.argv[5]) if len(sys.argv) > 5 else 800
V, bd, A = toric_setup(spec(unit)); T, U = bd
order = [v for v in V if v not in bd] + [U, 'zg', T, 't']      # the order of badpts.py
j2 = os.path.join(SCR, 'J2_%s_%d.ms.out' % (unit, P))
ans = msolve.read_answer(j2, 'g2')
if not ans.ok: raise SystemExit('run work/badpts.py %d %s %s first (%s)' % (P, unit, a, ans.reason))
polys = fam_polys(P, unit, order, drop=(2, [T]), extra=['%s^2' % T])
run = ms_basis(P, polys, order, 'JT2_%s_%d' % (unit, P), threads=th, timeout=tmo)
an = run.answer
print('== k1b.py: p = %d, chart %s, J\' = Ibar + (%s^2) + guard, order %s: msolve %s' % (P, unit, T, ','.join(order), run.summary()), flush=True)
if not an.ok:
    print('   msolve NO ANSWER (%s): unfinished' % an.reason); sys.exit(3)
sb = lambda b: ',\n'.join(g.replace(' ', '') for g in b)
code = ('ring r = %d, (%s), dp;\nideal G2 = %s;\nattrib(G2, "isSB", 1);\nideal B = std(std(quotient(G2, ideal(%s))) + ideal(t - %d));\n' % (P, ','.join(order), sb(ans.basis), T, t0)
        + emit('B', 'string(dim(B)) + " " + string(mult(B))')
        + 'ideal G = %s;\nattrib(G, "isSB", 1);\n' % sb(an.basis) + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))')
        + 'ideal Qk = std(quotient(G, ideal(%s*%s)));\n' % (T, U) + emit('Qk', 'string(size(Qk)) + " " + string(dim(Qk)) + " " + string(mult(Qk))')
        + 'ideal QB = std(Qk + B);\n' + emit('K1', 'size(reduce(1, QB)) == 0') + emit('QB', 'string(dim(QB)) + " " + string(mult(QB))')
        + 'ideal QT = std(std(quotient(G, ideal(%s))) + B);\n' % T + emit('TB', 'string(dim(QT)) + " " + string(mult(QT))'))
t1 = time.time(); r = sing(code, timeout=1500)
if not r.ok: print('   Singular: no answer (%s): unfinished' % r.reason); sys.exit(3)
v = r.values
print('   Singular %s, %.0f s. J\': elements, dim, mult = %s;  Qk = (J\' : %s*%s): elements, dim, mult = %s' % (r.version, time.time() - t1, v['G'], T, U, v['Qk']))
print('   bad points over t0 = %s: B = (J2 : %s) + (t - t0): dim, mult = %s' % (a, T, v['B']))
print('   Qk + B is the unit ideal: %s  (dim, mult = %s)   [1: %s*%s lies in (Ibar + %s^2)_q at every bad point over t0, i.e. (K1) there by Lemma M\'; 0: (K1) fails at the points of V(Qk + B)]' % (v['K1'], v['QB'], T, U, T))
print('   control: (J\' : %s) + B: dim, mult = %s   [= that of B: %s is not in (Ibar + %s^2)_q at any bad point, as it must]' % (T, v['TB'], T, T))
