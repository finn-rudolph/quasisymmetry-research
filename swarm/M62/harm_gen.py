"""M62 Part B: the harmonised e50 export for a fixed-parameter qexp call (generalises prior/harm_sym.py).

qexp call QEng(L, h0, g0, s0, n2zero) as the certificates used it; its c-jet pivot rows are recorded with prior/harm_p0.py
QLog (a copy of qexp.QEng.solve_stage plus one logging line; diff: runs/a1_diff_copies.txt).  e50: M50's exporter with
(h0, g0, s0) symbolic (e50.Exporter(L, 'sym')), the fixed values substituted in its RAW rows before the c-jet
elimination (constants; g0 -> c h0 for qexp's line mode '*c'; s0 -> 0; nr2, ni2 -> 0 for n2zero), then the c-jet
elimination of prior/harm_sym.py LineForced.run (copy of swarm/M50/e50line.py Line.run) with P forced to qexp's rows.
The only hook: the instance's E.raw returns the substituted raw rows (no code copied here).
Writes the e50 conditions in e50line's .sing format (ideal RAW, intvec ST), like harm_sym.py --dump.

usage: harm_gen.py L h0 g0 s0 n2zero out.sing [--pivcall h0p g0p s0p]
  (h0, g0, s0: 'sym', a rational, or for g0 '*c').  --pivcall: take the c-jet pivot rows from QEng(L, h0p, g0p, s0p,
  n2zero) instead (for a symbolic export that a certificate specialises AFTER the elimination, e.g. h0 = 0).
"""
import sys, os, time, hashlib
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'prior'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
import harm_p0      # noqa: E402  (QLog; imports qexp from swarm/M31)
import harm_sym     # noqa: E402  (LineForced)
import e50line      # noqa: E402

L, h0, g0, s0, n2, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
pc = sys.argv[sys.argv.index('--pivcall') + 1:sys.argv.index('--pivcall') + 4] if '--pivcall' in sys.argv else [h0, g0, s0]
t0 = time.time()
Q = harm_p0.QLog(L, pc[0], pc[1], pc[2], n2zero=bool(n2), verbose=False)
for w in range(5, L + 1):
    Q.solve_stage(w)
piv = {w: [lab for u, lab in Q.pivlog.get(w, [])] for w in range(5, L + 1)}
print('qexp QEng(%d, %s, %s, %s, n2zero=%d) (pivot rows taken from this call): %d conditions, stage counts %s, pending %s (%.1fs)' % (
    L, pc[0], pc[1], pc[2], n2, len(Q.conditions), {w: sum(1 for c in Q.conditions if c[0] == w) for w in range(5, L + 1)},
    Q.pending, time.time() - t0), flush=True)
print('qexp c-jet pivot rows: %s' % piv, flush=True)
assert not Q.pending, 'pending c-jets: e50 does not implement them'
del Q

LN = harm_sym.LineForced('sym', None, L=L, verbose=False)
E = LN.E
imgs = list(E.ctx.gens())
for nm, v in (('h0', h0), ('g0', g0), ('s0', s0)):
    if v == 'sym':
        continue
    if v.startswith('*'):
        assert nm == 'g0' and h0 == 'sym'
        imgs[E.ix['g0']] = E.gen['h0'] * E.const(Fraction(v[1:]))
    else:
        imgs[E.ix[nm]] = E.const(Fraction(v))
if n2:
    imgs[E.ix['nr2']] = E.zero
    imgs[E.ix['ni2']] = E.zero
raw0 = E.raw()
spec = {w: [(lab, f.compose(*imgs)) for lab, f in rows] for w, rows in raw0.items()}
E.raw = lambda: spec                       # the hook
LN.forced = piv
LN.subst = ()
conds = LN.run()
polys, st = [], []
for w in sorted(conds):
    for lab, f in conds[w]:
        polys.append(e50line.sing_int_poly(f)); st.append(w)
with open(out, 'w') as fo:
    fo.write('// e50 conditions, QEng(%d, %s, %s, %s, n2zero=%d) specialisation, c-jet pivot rows of qexp %s, %d rows\n' % (
        L, h0, g0, s0, n2, pc, len(polys)))
    fo.write('ideal RAW =\n' + ',\n'.join(polys) + ';\n')
    fo.write('intvec ST = %s;\n' % ','.join(str(x) for x in st))
print('e50: %d conditions, stage counts %s, labels %s' % (len(polys), {w: st.count(w) for w in sorted(set(st))},
                                                         [(w, lab) for w in sorted(conds) for lab, f in conds[w]]))
print('wrote %s sha256 %s (%.1fs)' % (out, hashlib.sha256(open(out, 'rb').read()).hexdigest(), time.time() - t0))
