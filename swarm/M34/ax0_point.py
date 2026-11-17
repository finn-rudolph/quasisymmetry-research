"""(AX0) in the (chi, u) jet model (X29's exact exporter, formulation J; nothing is divided by W).

Axis-type point with W = 0:  second jet (a, h, k, r, t) = (0, h, 1, h, 2s - h)  (r = h <=> g(x0) = 0).
The Taylor coefficients g_i = [x^i] (d_y G)(x,0,0) (i = 0..M-1) are imposed to vanish (g_0 = 0 is automatic) and
g_M is either fixed (--gM value) or kept free with the guard  T2*g_M - 1.
Writes msolve inputs to swarm/M34/runs/:
   base          the system itself (expected [1] when s != 0: part (i))
   target tests  system + <T*f - 1> for f in: ay, az (alpha_y, alpha_z: u0'' at the point), s1 (x-derivative of the strain
                 on the line), uy3, uz3 (u0''' at the point)
Options: --kill ay,az,s1 adds those targets as equations (for the later parts).
Usage: swarm/sw run M34 swarm/M34/ax0_point.py --stage 10 --h 1 --s 0 --gM 3 --prime 65521 --tests ay,az --tag t1
"""
import argparse, json, sys, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel                    # noqa: E402
from model import constant_eliminate                    # noqa: E402
from line_model import line_condition, u2_coords, poly_str, write_ms, ucol    # noqa: E402
from wline_model import dyG_series                      # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--h', default='1')
ap.add_argument('--s', default='0')
ap.add_argument('--M', type=int, default=1)          # order of the zero of g at the point
ap.add_argument('--gM', default='free')              # value of g_M, or 'free' (guard)
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--tests', default='base')
ap.add_argument('--kill', default='')
ap.add_argument('--tag', default='ax0')
A = ap.parse_args()
L, p = A.stage, A.prime
h = Fraction(A.h); s = Fraction(A.s)
pars = ['0', str(h), '1', str(h), str(2 * s - h)]
ts = time.time()
Mo = InvariantModel(L, pars, prime=p)
for lev in (1, 2):
    assert not any(Mo.residual(lev))
C = Mo.ctx
S = Mo.S
# free slots of X (non-invariant columns of level <= 3, never read by the model) for the targets
slots = [j for j in range(S.nunk) if S.collev[j] <= 3 and not Mo.cm[j]]
stash = {}
def put(name, f):
    j = slots.pop()
    assert not Mo.X[j]
    Mo.X[j] = f; stash[name] = j
guard = None
for lev in range(3, L + 1):
    last = (lev == L and lev >= 4)
    Mo.step(lev, last)
    if last:
        break
    new = []
    if lev == 3:
        g0 = dyG_series(Mo, 0)[0]
        assert not g0, 'g(x0) must vanish: r = h'
        u2 = u2_coords(Mo)
        put('ay', u2['ux_110']); put('az', u2['ux_101'])
        put('s1', line_condition(Mo, 3))
    if lev == 4:
        put('uy3', Mo.X[ucol(Mo, 4, 1, (3, 0, 0))]); put('uz3', Mo.X[ucol(Mo, 4, 2, (3, 0, 0))])
    i = lev - 3                                   # g_i needs chi up to degree i + 3 = lev
    if 1 <= i <= A.M:
        gi = dyG_series(Mo, i)[i]
        if i < A.M:
            new.append(gi)
        elif A.gM != 'free':
            new.append(gi - C.constant(Mo.scalar(Fraction(A.gM))))
        else:
            put('gM', gi)
    if new:
        Mo.eqs.extend(new)
        protected = Mo.invert + [j for ab in Mo.pairs for j in ab]
        Mo.eqs, Mo.X, nsub = constant_eliminate(Mo.eqs, Mo.X, C, protected, Mo.invert, Mo.pairs)
names = list(Mo.names)
T = {k: Mo.X[j] for k, j in stash.items()}
eqs = [e for e in Mo.eqs if e]
for k in [x for x in A.kill.split(',') if x]:
    eqs.append(T[k])
const = [e for e in eqs if e.is_constant()]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
print('BUILT', json.dumps(dict(pars=pars, M=A.M, gM=A.gM, stage=L, prime=p, equations=len(eqs), active=[names[j] for j in active],
                               degrees=sorted(int(e.total_degree()) for e in eqs), terms=sum(len(e) for e in eqs),
                               seconds=round(time.time() - ts, 1), constant_equation=bool(const))), flush=True)
for k, f in T.items():
    print('   target %-4s = %s' % (k, str(f)[:160]))
base = [poly_str(e, names) for e in eqs]
stem = 'swarm/M34/runs/%s_p%d_L%d' % (A.tag, p, L)
for k in [t for t in A.tests.split(',') if t]:
    es = list(base); used = set(active); vs0 = []
    if 'gM' in T:
        gf = T['gM']
        es.append(poly_str(gf, names, prefix='T2') + '+' + str(p - 1)); vs0.append('T2')
        used |= {j for j, d in enumerate(gf.degrees()) if d > 0}
    if k != 'base':
        f = T[k]
        if not f or f.is_constant():
            print('TESTFILE', k, 'target is the constant', f); continue
        es.append(poly_str(f, names, prefix='T') + '+' + str(p - 1)); vs0.insert(0, 'T')
        used |= {j for j, d in enumerate(f.degrees()) if d > 0}
    vs = vs0 + [names[j] for j in sorted(used)][::-1]
    if not vs:
        vs = ['dummy']
    src = '%s_%s.ms' % (stem, k)
    write_ms(src, vs, p, es)
    print('TESTFILE', k, src, 'vars', len(vs), 'eqs', len(es), flush=True)
