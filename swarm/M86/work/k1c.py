# Last updated 2026-11-25 09:13 by M86 (Claude Fable 5.2)
"""M86: (K1) of theorem.md Sec. 3 at the bad corner points over t0, in its cheapest form (Lemma M'', theorem.md
Sec. 3): with Z := the points of BB = V((Ibar + (T^2, U T)) : T) over t0 and pZ := their ideal,
under (B1) and (B2) at every q in Z:
      T*U in Ibar_q for every q in Z   <=>   T*U in K'' := Ibar + (T^2) + T*U*pZ   (a global ideal membership).
K'' lies between Ibar + (T^2) and J2 = Ibar + (T^2, T U), and J2/K'' is supported in Z; so its basis costs what J2's
costs (rows modulo T^2).
Steps: (1) pZ = (J2 : T) + (t - t0) from the cached basis of work/badpts.py (Singular); (2) msolve: degrevlex basis
of K'' + (zg g - 1), t a variable; (3) Singular: reduce(T*U, basis) == 0, and the multiplicities of K'' and J2.
usage: k1c.py P UNIT t0 [threads] [timeout]     (UNIT = utT, vtT). Exit status 3 without an answer."""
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
sb = lambda b: ',\n'.join(g.replace(' ', '') for g in b)
code = ('ring r = %d, (%s), dp;\nideal G2 = %s;\nattrib(G2, "isSB", 1);\nideal B = std(std(quotient(G2, ideal(%s))) + ideal(t - %d));\n'
        % (P, ','.join(order), sb(ans.basis), T, t0) + emit('B', 'B') + emit('Bdm', 'string(dim(B)) + " " + string(mult(B))') + emit('J2', 'string(dim(G2)) + " " + string(mult(G2))'))
r = sing(code, timeout=600)
if not r.ok: print('k1c.py: Singular (points): no answer: %s' % r.reason); sys.exit(3)
B = [b.strip() for b in r.values['B'].split(',')]; j2dm = r.values['J2']
print('== k1c.py: p = %d, chart %s, t0 = %s (%d): pZ = (J2 : %s) + (t - t0): dim, mult = %s; generators: %s' % (P, unit, a, t0, T, r.values['Bdm'], ', '.join(B)), flush=True)
nv = len(order); pos = {v: i for i, v in enumerate(order)}; iT, iU = pos[T], pos[U]
polys = fam_polys(P, unit, order, drop=(2, [T]), extra=['%s^2' % T])      # rows modulo T^2, T^2, the guard
for b in B:
    d = {}
    for e, c in msolve.parse_polynomial(b, order).items():
        ee = list(e); ee[iT] += 1; ee[iU] += 1
        if ee[iT] < 2: d[tuple(ee)] = int(c) % P                          # modulo T^2
    if d: polys.append(d)
run = ms_basis(P, polys, order, 'K1c_%s_%d' % (unit, P), threads=th, timeout=tmo)
an = run.answer
print('   K\'\' = Ibar + (%s^2) + %s*%s*pZ + guard, order %s: msolve %s' % (T, T, U, ','.join(order), run.summary()), flush=True)
if not an.ok:
    print('   msolve NO ANSWER (%s): unfinished' % an.reason); sys.exit(3)
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (P, ','.join(order), sb(an.basis))
        + emit('dm', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))') + emit('TU', 'reduce(%s*%s, G) == 0' % (T, U)) + emit('T', 'reduce(%s, G) == 0' % T)
        + 'ideal G2 = %s;\nattrib(G2, "isSB", 1);\n' % sb(ans.basis) + emit('sub', 'size(reduce(G, G2)) == 0') + emit('eq', 'size(reduce(G2, G)) == 0'))
r = sing(code, timeout=1200)
if not r.ok: print('   Singular (membership): no answer: %s' % r.reason); sys.exit(3)
v = r.values
print('   basis of K\'\': elements, dim, mult = %s (J2: dim, mult = %s);  K\'\' inside J2: %s;  J2 inside K\'\': %s' % (v['dm'], j2dm, v['sub'], v['eq']))
print('   %s*%s in K\'\': %s   [1: (K1) holds at every bad point over t0 (given (B1), (B2)); 0: it fails at one of them]   (%s alone in K\'\': %s, must be 0)' % (T, U, v['TU'], T, v['T']))
