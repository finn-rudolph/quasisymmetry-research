# Last updated 2026-11-25 08:42 by M86 (Claude Fable 5.2)
"""M86: (K1) of theorem.md Sec. 3 at the bad corner points over t0, by Lemma M: with Z := the points of
BB = V((Ibar + (T^2, U T)) : T) over t0 and pZ := their ideal ((J2 : T) + (t - t0), reduced: work/badpts.py),
      T*U in Ibar_q for every q in Z   <=>   T*U in K := Ibar + T*U*pZ   (in F_P[chart variables, zg, t]).
Steps: (1) the points: Singular on the cached basis of J2 (work/badpts.py must have run); (2) msolve: degrevlex basis
of K + (zg g - 1), t a variable; the rows are taken modulo (T^2 U, T U^2), which lies in T U pZ; (3) Singular:
reduce(T*U, basis) == 0.
usage: k1.py P UNIT t0 [threads] [timeout]     (UNIT = utT, vtT). Exit status 3 without an answer."""
import sys, time, os
sys.path.insert(0, 'swarm/M86/work')
from lib86 import fam_polys, ms_basis, spec, res, sing, emit, SCR
from chartlib import toric_setup
from qslib import msolve
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P)
th = int(sys.argv[4]) if len(sys.argv) > 4 else 4; tmo = float(sys.argv[5]) if len(sys.argv) > 5 else 800
V, bd, A = toric_setup(spec(unit)); T, U = bd
aff = [v for v in V if v not in bd]
order = aff + [U, 'zg', T, 't']                       # the order of badpts.py (its basis is read here)
j2 = os.path.join(SCR, 'J2_%s_%d.ms.out' % (unit, P))
ans = msolve.read_answer(j2, 'g2')
if not ans.ok: raise SystemExit('run work/badpts.py %d %s %s first (%s)' % (P, unit, a, ans.reason))
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\nideal Jq = std(quotient(G, ideal(%s)));\nideal B = std(Jq + ideal(t - %d));\n'
        % (P, ','.join(order), ',\n'.join(g.replace(' ', '') for g in ans.basis), T, t0) + emit('B', 'B') + emit('Bdm', 'string(dim(B)) + " " + string(mult(B))'))
r = sing(code, timeout=600)
if not r.ok: print('k1.py: Singular (points): no answer: %s' % r.reason); sys.exit(3)
B = [b.strip() for b in r.values['B'].split(',')]
print('== k1.py: p = %d, chart %s, t0 = %s (%d): pZ = (J2 : %s) + (t - t0): dim, mult = %s; generators: %s' % (P, unit, a, t0, T, r.values['Bdm'], ', '.join(B)), flush=True)
nv = len(order); pos = {v: i for i, v in enumerate(order)}; iT, iU = pos[T], pos[U]
polys = []
for d in fam_polys(P, unit, order):                   # the rows and the guard; rows modulo (T^2 U, T U^2)
    d2 = {e: c for e, c in d.items() if not ((e[iT] >= 2 and e[iU] >= 1) or (e[iT] >= 1 and e[iU] >= 2))}
    if d2: polys.append(d2)
for b in B:
    d = {}
    for e, c in msolve.parse_polynomial(b, order).items():
        ee = list(e); ee[iT] += 1; ee[iU] += 1; d[tuple(ee)] = int(c) % P
    polys.append(d)
run = ms_basis(P, polys, order, 'K1_%s_%d' % (unit, P), threads=th, timeout=tmo)
an = run.answer
print('   K = Ibar + %s*%s*pZ + guard, order %s: msolve %s' % (T, U, ','.join(order), run.summary()), flush=True)
if not an.ok:
    print('   msolve NO ANSWER (%s): unfinished' % an.reason); sys.exit(3)
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (P, ','.join(order), ',\n'.join(g.replace(' ', '') for g in an.basis))
        + emit('dm', 'string(size(G)) + " " + string(dim(G)) + " " + string(mult(G))') + emit('TU', 'reduce(%s*%s, G) == 0' % (T, U)) + emit('T', 'reduce(%s, G) == 0' % T))
r = sing(code, timeout=1200)
if not r.ok: print('   Singular (membership): no answer: %s' % r.reason); sys.exit(3)
v = r.values
print('   basis of K: elements, dim, mult = %s;  %s*%s in K: %s   [1: (K1) holds at every bad point over t0; 0: it fails at one of them]   (%s alone in K: %s)' % (v['dm'], T, U, v['TU'], T, v['T']))
