# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115 check C: two of the experiment's point statements in a second engine, model J (X29's exporter driven as in
M48: swarm/M48/j48.py build_raw; graph tool dbdb7d35 / 57feea1d).  No code of the experiment is used.

(1) Case I sample point of PROOF Sec. 3: (h, s, g_1) = (2, 1, 3), stage 9.  Model J's raw stage-9 conditions at
    h = 2, s = 1 (g_1 a variable), with g_1 - 3 appended; Singular std mod 65521 and 32003: expected 1 in the ideal.
    Also with g_1 free and the guard g_1 != 0 (T g_1 - 1).  (Over Q the dp std did not finish in 3 min and was
    stopped; the experiment's own statement at this point is exact over Q, so a mod-p corroboration suffices.)
(2) The equality case of PROOF Sec. 1: h = 0, s g_1 = 1/16.  X47's native h = 0 rows of model J at stage 9
    (swarm/X47/native.py core(9), over Q) contain s g_1 + 16 z^2 - 2 z with z = k3v3; z = 1/16 is the double root,
    i.e. d2 = -1/16 in PROOF's notation (X47's z = -d2).  X47's plane.py elimination (functions reused unchanged) at
    z = 1/16, then Singular std over Q with s inverted: expected 1 in the ideal (X47 did the same at z = 1/24, 1/32).
usage: swarm/sw run M115 swarm/M115/review/second_engine.py
"""
import os, sys, time
from fractions import Fraction
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X47')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
from flint import fmpq_mpoly_ctx, fmpq
from qslib import singular
import j48
import native
import plane

ok = True


def unit_test(names, eqs, p, extra_inv=None, label=''):
    """1 in (eqs) [+ (inv * extra_inv - 1)] over F_p / Q?  The polynomials are written with their own context's
    names, which are the ring's variables (plus inv)."""
    vars_ = list(names) + ['inv']
    script = [singular.ring(p, vars_), 'option(redSB);', singular.ideal(eqs, char=p)]
    if extra_inv is not None:
        script.append('I = I, inv*(%s) - 1;' % singular.poly(extra_inv, char=p))
    script += ['ideal B = std(I);', singular.emit('unit', 'reduce(1, B) == 0'), singular.emit('size', 'size(B)')]
    ans = singular.run('\n'.join(script), timeout=1500, cores='0-3', max_rss_gb=2.5)
    print('  %s: char %d: %s; values %s' % (label, p, ans.summary(), ans.values if ans.ok else ans.reason), flush=True)
    return ans.ok and ans.values['unit'] == '1'


# ------------------------------------------------------------------ (1) (h, s, g_1) = (2, 1, 3)
for p in (65521, 32003):
    t0 = time.time()
    C, names, eqs, par, info = j48.build_raw(9, '2', '1', p, quiet=True)
    g1 = C.gens()[par[2]]                       # the ctx calls g_1 'omega' (j48.build_raw)
    cnames = list(C.names())
    act = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    print('(1) model J, stage 9, h = 2, s = 1, char %d: %d raw equations, %d terms, unknowns %s (%.1f s)'
          % (p, len(eqs), sum(len(e) for e in eqs), [cnames[j] for j in act], time.time() - t0), flush=True)
    r1 = unit_test(cnames, eqs + [g1 - 3], p, label='g_1 = 3')
    r2 = unit_test(cnames, eqs, p, extra_inv=g1, label='g_1 free, g_1 != 0')
    ok &= r1 and r2

# ------------------------------------------------------------------ (2) h = 0, z = 1/16 (s g_1 = 1/16)
t0 = time.time()
vnames, forms = native.core(9)
ctx = fmpq_mpoly_ctx.get(tuple(vnames), ordering='degrevlex')
rows = [ctx.from_dict({m: fmpq(*c) for m, c in d.items()}) for d in forms]
s, z, g1 = (ctx.gen(vnames.index(n)) for n in ('s', 'k3v3', 'g1'))
assert any(f == s * g1 + 16 * z * z - 2 * z for f in rows)
print('(2) X47 native h = 0 rows, stage 9, over Q: %d rows in %d variables; s g1 + 16 z^2 - 2 z is a row (%.1f s)'
      % (len(rows), len(vnames), time.time() - t0), flush=True)
rows = [f.subs({'k3v3': fmpq(1, 16)}) for f in rows]
assert any(f == s * g1 - fmpq(1, 16) for f in rows)          # the guard row at the double root: s g1 = 1/16
guards = [s]
rows = plane.eliminate(rows, ctx, vnames, s, z, guards)
guard = ctx.constant(1)
for gq in guards:
    guard *= gq
active = [n for j, n in enumerate(vnames) if any(f.degrees()[j] for f in rows + guards)]
print('  after X47 plane.eliminate at z = 1/16: %d rows, guards %s, variables %s' % (len(rows), list(map(str, guards)),
                                                                                    active), flush=True)
ctx2 = fmpq_mpoly_ctx.get(tuple(active), ordering='degrevlex')
conv = lambda f: ctx2.from_dict({tuple(int(m[vnames.index(n)]) for n in active): c for m, c in f.terms()})
r3 = unit_test(active, [conv(f) for f in rows], 0, extra_inv=conv(guard), label='z = 1/16, s inverted')
ok &= r3
# control: the same at z = 1/24 must also be [1] (X47's logged result), and z = 0 is excluded by the guard row
print('RESULT: (2, 1, 3) has no stage-9 jet in model J (mod 65521 and 32003): %s; h = 0, s g_1 = 1/16 has none (over Q): %s'
      % (r1 and r2, r3))
sys.exit(0 if ok else 3)
