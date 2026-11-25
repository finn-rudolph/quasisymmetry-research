# Last updated 2026-11-25 09:21 by M86 (Claude Fable 5.2)
"""M86: a sanity check (evidence, not a proof) of Lemma D / (B2) on thickenings: for t = t0 + s, s^m = 0, the local
length at the bad points over t0 of  O/((Ibar(t0 + s) + (T*U) + (s^m)) : T).
With (Jbar : T) = c + (T^n) and O/c a discrete valuation ring in which s = unit * T^e, the length of
O/((Jbar : T) + (s^m)) is min(n, e*m) per geometric point, and the ideal computed here contains (Jbar : T) + (s^m): so
length_m <= min(n, e*m). A length that grows like e*m for all m tested says n >= that length (it never proves
n = infinity; Lemma S does).
usage: thickn.py P UNIT t0 mmax PT     (PT: generators of the ideal of the bad points in the fibre, Singular syntax,
e.g. "R,V-14560,(Q^2+4278)*(Q^2+20080)"; T, U and s are added)"""
import sys, time
sys.path.insert(0, 'swarm/M86/work')
from lib86 import chart_rows, rowstr_s, res, sing, emit
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P); mmax = int(sys.argv[4]); pt = sys.argv[5]
V, bd, rows = chart_rows(P, unit); T, U = bd
out = []
for m in range(1, mmax + 1):
    gens = ',\n'.join(rowstr_s(r, V, P, t0, m) for r in rows if r)
    code = ('LIB "elim.lib";\nring r = %d, (%s,s), dp;\nideal J = %s;\nJ = J, %s*%s, s^%d;\nideal Js = std(J);\nideal Qm = std(quotient(Js, ideal(%s)));\n' % (P, ','.join(V), gens, T, U, m, T)
            + emit('Q', 'string(dim(Qm)) + " " + string(mult(Qm))')
            + 'ideal pz = %s, %s, %s, s;\nlist sa = sat(Qm, pz);\nideal Sa = std(sa[1]);\n' % (pt, T, U) + emit('S', 'string(dim(Sa)) + " " + string(mult(Sa))') + emit('npt', 'mult(std(pz))'))
    r = sing(code, timeout=300)
    if not r.ok:
        out.append('m = %d: no answer (%s)' % (m, r.reason)); break
    v = r.values; dq, mq = v['Q'].split(); ds, ms = v['S'].split()
    out.append('m = %d: (J_m : %s): dim %s mult %s; off the bad points: mult %s; local length at the %s bad points: %d' % (m, T, dq, mq, ms, v['npt'], int(mq) - (int(ms) if ds != '-1' else 0)))
print('== thickn.py: p = %d, chart %s, t = %s + s, J_m = Ibar + (%s*%s) + (s^m); bad points: %s' % (P, unit, a, T, U, pt))
for l in out: print('   ' + l)
