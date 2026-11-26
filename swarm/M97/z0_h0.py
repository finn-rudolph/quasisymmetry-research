"""M97: Z_0 on the plane h = 0 (the brief's item 3): M63's F1..F4 on (AX0)'s stage-9 jets of M40's model at g = 0 with
h = 0, s != 0, kappa_6 != 0, mod p.

prior/z0lib.py's core divides by powers of h (units hh, ss), so it does not hold on h = 0.  Here: the 19 equations of
prior/z0_build.py's pickle (constant pivots only, valid for all (h, s)), hh := 0, then m40_red.reduce_ff with pivots
constants x powers of ss only (unit ss); e5_1, e6_2 are NOT eliminated by kappa_6 pivots (kept as unknowns; kappa_6 is
a guard).  F1..F4, kappa_6, e3_3 are carried through the same substitutions (fraction-free, powers of s divided out).
msolve (guards s and kappa_6, Rabinowitsch) on
  A    the jets on h = 0 (s symbolic): solve mode (dimension: is the h = 0 slice finite?)
  Fi   jets + F_i                     g1 exact: positive controls (finite or empty)
  Z0   jets + F1..F4                  g1 -l 44: [1] expected  = Z_0 on h = 0 mod p (off s kappa_6 = 0)
  F1F2 jets + F1 + F2                 g1 -l 44
  F123 jets + F1 + F2 + F3            g1 -l 44  (F4 = a + b e7_5 with e7_5 free on h = 0: see below)
  Z0b  jets + F1..F3 + a + b          g1 -l 44  (the part of Z_0 where F4 does not depend on e7_5)
  Ag   jets                           g1 exact: dimension and degree
--s0 S: specialise s = S (the fibre over (0, S); guard kappa_6 only).
--hval H: h = H instead of 0 (positive control of the pipeline: the curve's 2311 points on h = 3).
--noguard: drop the guards s and kappa_6 (control: the jets with s kappa_6 = 0 must then appear).
--fix v=a/b: substitute v = a/b before the reduction (a guard locus of --promote).
--promote e3_3: treat e3_3 (and s) as parameters in reduce_ff: pivots (unit s^k) x (polynomial in e3_3, s) are used and
  their irreducible factors become guards (K58); each guard locus is then a separate statement (not covered here).
A `[1]` is a CLAIM mod p.  The fibre coordinates F1..F4 do not involve (prior/z0_build.py) are absent here as well.
usage: swarm/sw run M97 swarm/M97/z0_h0.py z0_P.pkl [TESTS] [--timeout S] [--threads T] [--write-only]
Last updated 2026-11-26 11:50 by M97 (Claude Opus 5.5)
"""
import os, sys, time, pickle, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
import m40_red
from qslib import msolve

args = sys.argv[1:]
src = args[0]
tests = args[1].split(',') if len(args) > 1 and not args[1].startswith('--') else ['A', 'F1', 'F2', 'F3', 'F4',
                                                                                       'F1F2', 'Z0']
TMO = float(args[args.index('--timeout') + 1]) if '--timeout' in args else 600
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 2
t0 = time.time()
D = pickle.load(open(src, 'rb'))
p, names = D['p'], D['names']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
mk = ctx.from_dict
ih, is_ = names.index('hh'), names.index('ss')
sub = list(ctx.gens())
HV = int(args[args.index('--hval') + 1]) % p if '--hval' in args else 0   # positive control: h = HV != 0
sub[ih] = mk({(0,) * len(names): HV} if HV else {})
h0 = lambda f: f.compose(*sub)
inv = [h0(mk(d)) for d in D['inv']]
inv = [f for f in inv if not f.is_zero()]
FUN = [h0(mk(d)) for d in D['F']] + [h0(mk(D['kappa'])), h0(mk(D['e3']['e3_3']))]
LAB = ['F1', 'F2', 'F3', 'F4', 'kap', 'e33']
FIX = ''
if '--fix' in args:                        # --fix e3_3=1/24: a guard locus of --promote, substituted before the reduction
    FIX = args[args.index('--fix') + 1]
    vname, val = FIX.split('=')
    num_, den_ = (val.split('/') + ['1'])[:2]
    v = int(num_) * pow(int(den_), -1, p) % p
    sub3 = list(ctx.gens()); sub3[names.index(vname)] = mk({(0,) * len(names): v})
    inv = [f.compose(*sub3) for f in inv]
    inv = [f for f in inv if not f.is_zero()]
    FUN = [f.compose(*sub3) for f in FUN]
    print('fixed %s = %s (= %d mod p)' % (vname, val, v), flush=True)
print('h = %d: %d equations (of %d); kappa_6 = %s' % (HV, len(inv), len(D['inv']), FUN[4]), flush=True)
PROM = tuple(args[args.index('--promote') + 1].split(',')) if '--promote' in args else ()
RR = m40_red.reduce_ff(inv, ctx, units=('ss',), params=PROM + (('ss',) if PROM else ()), param_pivots=bool(PROM),
                       verbose=True)
core = list(RR['polys'])
PG = list(RR.get('guards', []))
if PG:
    print('parameter pivots (guards, each zero locus a separate statement): %s' % [str(f) for f in PG], flush=True)
unit_idx = [is_]


def subst(f, i, num, cf):
    """cf^d f(x_i = num / cf), powers of s divided out"""
    d = f.degrees()[i]
    if not d:
        return f
    cs = m40_red._coeffs_in(f, i, ctx)
    acc = mk({})
    for k, ck in cs.items():
        acc = acc + ck * num ** k * cf ** (d - k)
    return m40_red._strip_units(acc, unit_idx, ctx)


for var, num, cf in RR['elim']:
    FUN = [subst(f, names.index(var), num, cf) for f in FUN]
used = lambda fs: sorted({names[j] for f in fs for j, d in enumerate(f.degrees()) if d}, key=names.index)
print('core on h = 0, s kappa_6 != 0: %d equations in %s; terms %s; degrees %s'
      % (len(core), used(core), [len(f) for f in core], [f.total_degree() for f in core]), flush=True)
for lab, f in zip(LAB, FUN):
    print('  %s: %d terms, degree %d, variables %s' % (lab, len(f), f.total_degree(), used([f])), flush=True)
extra = [n for n in used(FUN) if n not in used(core)]
print('variables of F1..F4, kappa_6, e3_3 outside the core: %s (free on h = 0: no core equation has them)'
      % extra, flush=True)
F, kap = FUN[:4], FUN[4]
# F4 = a + b e7_5 on h = 0 (e7_5 free there: it leaves the core with e7_0's unit-pivot elimination)
ie = names.index('e7_5')
b4 = F[3].derivative(ie)
a4 = F[3] - ctx.gens()[ie] * b4
assert F[3].degrees()[ie] <= 1
print('F4 = a + b e7_5: b has %d terms, degree %d, variables %s; a has %d terms' % (len(b4), b4.total_degree(),
      used([b4]), len(a4)), flush=True)
if '--s0' in args:                         # a point (h, s) = (0, s0): the fibre
    s0 = int(args[args.index('--s0') + 1]) % p
    sub2 = list(ctx.gens()); sub2[is_] = mk({(0,) * len(names): s0})
    core = [f.compose(*sub2) for f in core]
    F, kap, a4, b4 = [f.compose(*sub2) for f in F], kap.compose(*sub2), a4.compose(*sub2), b4.compose(*sub2)
    core = [f for f in core if not f.is_zero()]
    print('specialised s = %d: %d equations' % (s0, len(core)), flush=True)
GU = ([ctx.gens()[is_], kap] if '--s0' not in args else [kap]) + PG
GU = [f for f in GU if not f.is_constant()]
if '--noguard' in args:                    # control: without the guards s, kappa_6 (parameter pivots kept)
    GU = PG
assert not any(f.is_zero() for f in [kap] + GU), 'a guard vanishes identically'
T = {'A': core, 'Z0': core + F, 'F1F2': core + F[:2], 'F123': core + F[:3], 'Z0b': core + F[:3] + [a4, b4],
     'Ag': core}
for i in range(4):
    T['F%d' % (i + 1)] = core + [F[i]]
WORK = os.path.join(HERE, 'scratch', 'h0')
os.makedirs(WORK, exist_ok=True)
for name in tests:
    polys = T[name]
    vs = used(polys + GU)
    path = os.path.join(WORK, 'z0h0_%d_%s%s%s.ms' % (p, name, '' if '--s0' not in args else '_s%d' % s0,
                                                    '_prom' if PROM else '') + ('' if not FIX else '_fix' + FIX.replace('/', 'o').replace('=', '')))
    info = msolve.write_input(path, polys, p, variables=vs, guards=GU)
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    if '--write-only' in args:
        print('%-5s written %s: %d equations in %d variables, sha256 %s' % (name, path, len(polys), len(vs), sha))
        continue
    mode, lin = ('solve', None) if name == 'A' else ('g1', 44 if name in ('Z0', 'F1F2', 'F123', 'Z0b') else None)
    t1 = time.time()
    r = msolve.run_msolve(path, path + '.out', timeout=TMO, mode=mode, threads=THR, linalg=lin)
    a = r.answer
    if not a.ok:
        res = 'NO ANSWER (%s)' % a.reason
    elif a.is_unit:
        res = '[1]' if mode != 'solve' else 'no solution ([-1])'
    elif mode == 'solve':
        res = 'dimension %s, %s points (msolve degree)' % (a.dimension, a.degree)
    else:
        vd = a.vdim()
        res = 'not unit; vdim %s' % (vd if vd is not None else 'infinite (positive-dimensional)')
    print('%-5s %d equations in %d variables (%d guards), -l %s, sha256 %s: %s (%.1fs)'
          % (name, len(polys), len(vs), len(GU), lin or 2, sha[:12], res, time.time() - t1), flush=True)
print('done (%.1fs)' % (time.time() - t0), flush=True)
