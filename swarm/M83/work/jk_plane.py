# Last updated 2026-11-23 20:05 by M83 (Claude Fable 5.2)
"""M83: the order-k boundary ideal J_k of the stage-10 rows of chart N (ratio form) as a family over the PLANE, in the
chart nr2 = 1/tau of weights w: h0, g0 are unknowns, block order (chart variables) >> (h0, g0) by msolve -e, mod p.
Rows: the plane .ms file written by swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p P --out plane_N10
(the inverse row is dropped). Prints the minimal leading monomials in the chart variables and the irreducible
factors in F_p[h0, g0] of the leading coefficients: off their zero curves (and the guard lines) J_k(Pbar) has the
generic leading ideal (Gianni-Kalkbrener), so the curves contain the special locus of the direction.
usage: jk_plane.py plane_N10.ms w_a2v,..,w_nr3 k SCRATCH [threads] [timeout]"""
import sys, os, time, hashlib
from qslib import msolve
from flint import nmod_mpoly_ctx, Ordering
src = sys.argv[1]; w = [int(x) for x in sys.argv[2].split(',')]; k = int(sys.argv[3]); scr = sys.argv[4]
threads = int(sys.argv[5]) if len(sys.argv) > 5 else 3; timeout = float(sys.argv[6]) if len(sys.argv) > 6 else 500
pi = msolve.parse_input(open(src).read(), src); assert pi.report.ok
P = pi.char; V = list(pi.variables); assert V == ['h0', 'g0', 'a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt'], V
jet = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; ji = [V.index(n) for n in jet]; c = jet.index('nr2'); assert w[c] == 1
order = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3', 'tau', 'h0', 'g0']
polys = []
for d in pi.polys:
    if any(e[V.index('zt')] for e in d): continue
    D = max(sum(a * e[i] for a, i in zip(w, ji)) for e in d)
    r = {}
    for e, co in d.items():
        ee = [e[i] for i in ji]
        i = D - sum(a * b for a, b in zip(w, ee))
        if i >= k: continue
        key = (ee[0], ee[1], ee[2], ee[4], i, e[0], e[1])
        r[key] = (r.get(key, 0) + int(co)) % P
    r = {kk: v for kk, v in r.items() if v}
    if r: polys.append(r)
polys.append({(0, 0, 0, 0, k, 0, 0): 1})
print('p = %d, w = %s, k = %d: %d generators, terms %s' % (P, w, k, len(polys), [len(r) for r in polys]), flush=True)
path = os.path.join(scr, 'jk_plane_%d_k%d.ms' % (P, k))
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=5)
a = run.answer
print('msolve -e 5: %s %s; %d elements; %.1f s; max RSS %s kB' % (a.status, a.reason, len(a.basis) if a.ok else 0, run.seconds, run.max_rss_kb), flush=True)
if not a.ok: sys.exit(0)
ctx = nmod_mpoly_ctx.get(['h0', 'g0'], P, Ordering.degrevlex)
lead = {}
for g in a.basis:
    d = msolve.parse_polynomial(g, order)
    top = max(set(e[:5] for e in d), key=lambda ee: (sum(ee), tuple(-x for x in reversed(ee))))
    if sum(top) == 0:
        print('element in h0, g0 alone (the family is empty off its zero set!):', g[:200]); continue
    lead.setdefault(top, []).append(ctx.from_dict({e[5:]: int(cc) % P for e, cc in d.items() if e[:5] == top}))
mins = [m for m in lead if not any(m2 != m and all(x <= y for x, y in zip(m2, m)) for m2 in lead)]
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in mins)
print('minimal leading monomials over F_p(h0, g0): %d; sha256 %s' % (len(mins), hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16]))
fac = {}
for m, cs in lead.items():
    for cpol in cs:
        if cpol.total_degree() == 0: continue
        for f, mult in cpol.factor()[1]:
            fac[str(f)] = f.total_degree()
print('irreducible factors of the leading coefficients (%d):' % len(fac))
for f, dg in sorted(fac.items(), key=lambda x: (x[1], x[0])):
    print('   degree %d: %s' % (dg, f[:150]))
