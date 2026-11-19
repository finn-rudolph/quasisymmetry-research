# Last updated 2026-11-19 10:32 by M55 (copy of swarm/M53/ax0/ax0_q.py; output path -> swarm/M55/runs, raw guard list recorded)
# M53 header:
# Derived from swarm/M34/ax0_par.py (M34, 17 Nov): exact over Q (--prime 0), Q-version of the h-pivot elimination,
# output = one JSON export (equations, g_M, targets, guards) for cert_line.py line systems (mkline_ax0.py).
"""(AX0) with SYMBOLIC parameters in the (chi, u) jet model (X29's exporter): axis-type point with g(x0) = 0,
second jet (a, h, k, r, t) = (0, h, 1, h, 2s - h), h and s polynomial variables (or fixed), g_1 = [x](d_y G)(x,0,0)
kept free with the guard T2*g_1 - 1 = 0 (M = 1) -- or g_1 = ... = g_{M-1} = 0 imposed and g_M guarded.

Writes msolve inputs (variables: T [target], T2 [g_M guard], T3 [s guard], kernel coordinates, then the parameters LAST):
   base:  system + guards                      (part (i) with --sguard 1: expected [1], or an elimination ideal in (h, s))
   f:     system + guards + <T*f - 1>          (f in ay, az, s1, uy3, uz3)
Usage: swarm/sw run M34 swarm/M34/ax0_par.py --stage 9 --h sym --s 0 --tests ay,az,s1,uy3,uz3 --prime 65521 --tag p2
"""
import argparse, json, sys, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22'); sys.path.insert(0, 'swarm/M34')
from inv_model import InvariantModel                    # noqa: E402
from model import constant_eliminate                    # noqa: E402
from line_model import line_condition, u2_coords, poly_str, write_ms, ucol    # noqa: E402
from wline_model import dyG_series                      # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--h', default='sym')
ap.add_argument('--s', default='sym')
ap.add_argument('--M', type=int, default=1)
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--tests', default='base')
ap.add_argument('--kill', default='')
ap.add_argument('--sguard', type=int, default=0)     # 1: add T3*s - 1 (s != 0)
ap.add_argument('--hguard', type=int, default=0)     # 1: add T4*h - 1 (h != 0)
ap.add_argument('--elim', type=int, default=0)       # 1: linear elimination with parameter pivots (guards)
ap.add_argument('--gguard', type=int, default=1)     # 1: Rabinowitsch for the product of the pivot guards
ap.add_argument('--loc', type=int, default=0)        # 1: localise the symbolic parameters h (and s): units with inverses iv_h, iv_s
ap.add_argument('--xpar', default='')             # kernel coordinates treated as parameters (protected; pivots may contain them)
ap.add_argument('--tag', default='ax0p')
A = ap.parse_args()
L, p = A.stage, A.prime


class ParModel(InvariantModel):
    par_idx = []
    keep = set()

    def step(self, lev, compatibility_only=False):
        ts = time.time(); b = self.residual(lev); M, piv, ci = self.symbol(lev)
        rank = len(piv); nc = len(ci); nr = len(b); C = self.ctx
        free = [j for j in range(nc) if j not in piv]
        if not compatibility_only:
            for j, k in zip(free, self.kvars[lev]):
                self.X[ci[j]] = C.gen(k)
            for i, pv in enumerate(piv):
                value = -sum((self.scalar(M[i, nc + j]) * b[j] for j in range(nr) if M[i, nc + j]), C.constant(0))
                value -= sum((self.scalar(M[i, j]) * self.X[ci[j]] for j in free if M[i, j]), C.constant(0))
                self.X[ci[pv]] = value
        self.eqs.extend(sum((self.scalar(M[i, nc + j]) * b[j] for j in range(nr) if M[i, nc + j]), C.constant(0))
                        for i in range(rank, nr))
        if compatibility_only:
            self.X = [f if (self.S.collev[j] <= 3 or j in self.keep) else C.constant(0) for j, f in enumerate(self.X)]
        self.eqs, self.X, nsub = constant_eliminate(self.eqs, self.X, C, list(self.par_idx), (), self.pairs)
        info = dict(level=lev, last=compatibility_only, equations=len(self.eqs), substitutions=nsub,
                    terms=sum(len(e) for e in self.eqs), seconds=round(time.time() - ts, 1))
        print(json.dumps(info), flush=True)
        return info


ts = time.time()
Mo = ParModel(L, ['0', '0', '1', '0', '0'], free2=True, prime=p, unit_k=True, strain_coords=True,
              localize_generic=bool(A.loc))
C = Mo.ctx; S = Mo.S
names = list(Mo.names)
ih, is_, io = names.index('h'), names.index('s'), names.index('omega')
gens = list(C.gens())
hval = gens[ih] if A.h == 'sym' else C.constant(Mo.scalar(Fraction(A.h)))
sval = gens[is_] if A.s == 'sym' else C.constant(Mo.scalar(Fraction(A.s)))
sub = list(gens); sub[ih] = hval; sub[is_] = sval; sub[io] = hval - sval          # r = s + omega = h
Mo.X = [f.compose(*sub) if f else f for f in Mo.X]
Mo.par_idx = [ih, is_, io] + [j for ab in Mo.pairs for j in ab] + [names.index(n) for n in A.xpar.split(',') if n]
if A.loc:
    from model import laurent_reduce
    if A.s != 'sym':        # s is fixed: only h is a unit
        Mo.pairs = [ab for ab in Mo.pairs if names[ab[0]] == 'h']
    if A.h != 'sym':
        Mo.pairs = [ab for ab in Mo.pairs if names[ab[0]] != 'h']
for lev in (1, 2):
    assert not any(Mo.residual(lev))
slots = [j for j in range(S.nunk) if not Mo.cm[j]][::-1]      # unused (non-invariant) columns: never read by the model
Mo.keep = set()
stash = {}
def put(name, f):
    j = slots.pop()
    assert not Mo.X[j]
    Mo.X[j] = f; stash[name] = j; Mo.keep.add(j)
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
    if lev >= 4:                                  # higher Taylor coefficients of the strain and of u_0 on the line
        put('s%d' % (lev - 2), line_condition(Mo, lev))
    if lev >= 5:
        put('uy%d' % (lev - 1), Mo.X[ucol(Mo, lev, 1, (lev - 1, 0, 0))]); put('uz%d' % (lev - 1), Mo.X[ucol(Mo, lev, 2, (lev - 1, 0, 0))])
    i = lev - 3
    if 1 <= i <= A.M:
        gi = dyG_series(Mo, i)[i]
        if i < A.M:
            new.append(gi)
        else:
            put('gM', gi)
    if new:
        Mo.eqs.extend(new)
        Mo.eqs, Mo.X, nsub = constant_eliminate(Mo.eqs, Mo.X, C, list(Mo.par_idx), (), Mo.pairs)
T = {k: Mo.X[j] for k, j in stash.items()}
eqs = [e for e in Mo.eqs if e]
for k in [x for x in A.kill.split(',') if x]:
    eqs.append(T[k])
GUARDS = []
if A.elim:
    from parelim import lin_eliminate, squarefree_guards
    n0 = len(eqs)
    eqs, T, graw = lin_eliminate(eqs, T, C, Mo.par_idx, verbose=A.elim > 1)
    if p:
        GUARDS = squarefree_guards(graw, C)
    else:                                   # over Q: irreducible factors, normalised by the leading coefficient
        seen = {}
        for gq in graw:
            if gq.is_constant():
                continue
            for q, _e in gq.factor()[1]:
                qn = q / q.leading_coefficient()
                seen[str(qn)] = qn
        GUARDS = list(seen.values())
    print('ELIM: %d -> %d equations; guards (irreducible factors of the pivots and contents):' % (n0, len(eqs)))
    for gq in GUARDS:
        print('   GUARD', str(gq)[:300])
const = [e for e in eqs if e.is_constant()]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
print('BUILT', json.dumps(dict(h=A.h, s=A.s, M=A.M, stage=L, prime=p, equations=len(eqs), active=[names[j] for j in active],
                               maxdeg=max(int(e.total_degree()) for e in eqs), terms=sum(len(e) for e in eqs),
                               seconds=round(time.time() - ts, 1), constant_equation=bool(const))), flush=True)
for k, f in T.items():
    print('   target %-4s = %s' % (k, str(f)[:200]))
import json as _json
def _d(f):
    return {",".join(str(int(x)) for x in m): str(c) for m, c in f.to_dict().items()}
out = dict(source="M53 ax0_q.py (derived from M34 ax0_par.py)", stage=L, M=A.M, h=A.h, s=A.s, prime=p, names=names,
           active=[names[j] for j in active], equations=[_d(e) for e in eqs], gM=_d(T['gM']),
           targets={k: _d(f) for k, f in T.items() if k != 'gM' and f}, guards=[str(g) for g in GUARDS],
           raw_guards=[_d(g) for g in (graw if A.elim else [])])
fn = 'swarm/M55/runs/%s_L%d.json' % (A.tag, L)
_json.dump(out, open(fn, 'w'))
print('EXPORTED', fn, 'equations', len(eqs), 'targets', sorted(out['targets']))
