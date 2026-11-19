"""[M48 copy of swarm/M34/ax0_adapted.py: only the output directory changed (swarm/M48/runs).]
(AX0) in ADAPTED variables, second independent model: M35's pointwise engine (swarm/M35/pcross.py, vacuum mode;
first-order (B, psi) system on the line, unknowns = Taylor coefficients a_n, s_n, nr_n + i ni_n of a, s, m at the crossing;
no inverse of g anywhere), at g(x0) = 0.  Symmetric jets: s_n = 0, nr_n = ni_n = 0, the a_n free.

g = (-8 k q + 2 a (k' - 2 h^2)) / (1 + a^2)  ((E0) in M35's variable q = (s - h - a'/2 + k a)/2);  g_0 = 0 by g0 = 0,
g_1 .. g_(M-1) = 0 imposed, guard T2 * g_M = 1.
Parameters h0, s0: numbers or 'sym'.  With --elim 1: linear elimination with pivots in the symbolic parameters (parelim.py).
Tests: base, or targets (Rabinowitsch) among nr2, ni2, s1, nr3, ni3, s2, s3, nr4, ...
Usage: swarm/sw run M48 swarm/M48/ax0_adapted48.py --L 9 --h0 sym --s0 0 --tests nr2,ni2,s1,nr3,ni3 --p 65521 --tag ad1
"""
import sys, os, time, argparse, json
from fractions import Fraction
sys.path.insert(0, 'swarm/M35')
from pcross import crossing, conditions, XS       # noqa: E402
from parelim import lin_eliminate, squarefree_guards   # noqa: E402
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='1'); ap.add_argument('--s0', default='0')
ap.add_argument('--M', type=int, default=1)
ap.add_argument('--tests', default='base')
ap.add_argument('--kill', default='')
ap.add_argument('--elim', type=int, default=1)
ap.add_argument('--gguard', type=int, default=1)
ap.add_argument('--sguard', type=int, default=0)
ap.add_argument('--xpar', default='')
ap.add_argument('--maxlevel', type=int, default=99)   # M35's level index: 4 = R1, 6 = level 3 (T11, D11), 8 = level 5
ap.add_argument('--tag', default='ad')
A = ap.parse_args()
p = A.p
t0 = time.time()
par = {'h0': 'sym' if A.h0 == 'sym' else Fraction(A.h0), 'g0': Fraction(0),
       's0': 'sym' if A.s0 == 'sym' else Fraction(A.s0), 'p0': Fraction(0), 'l0': Fraction(0)}
s0zero = (A.s0 != 'sym' and Fraction(A.s0) == 0)
SB, LS, info = crossing(A.L, par, p=p, vac=True, s0zero=s0zero, verbose=False)
C = SB.ctx; names = SB.names
cs = [cnd for cnd in conditions(SB, LS, A.L) if cnd[0] <= A.maxlevel]
k, h, a, Qv, q = SB.k0, SB.h0, SB.a0, SB.Qv, SB._vars['q0']
c = lambda x: XS(SB, [SB.num(x)], 10 ** 6)
gser = (k * q * c(-8) + a * (k.der() - h * h * c(2)) * c(2)) * Qv
assert gser.coef(0).is_zero(), 'g(x0) != 0'
eqs = []
seen = set()
for n, nm, r, f in cs:
    s_ = str(f)
    if s_ not in seen:
        seen.add(s_); eqs.append(f)
for i in range(1, A.M):
    eqs.append(gser.coef(i))
for kname in [x for x in A.kill.split(',') if x]:
    eqs.append(SB.gen[kname])
T = {'gM': gser.coef(A.M)}
tests = [t for t in A.tests.split(',') if t]
for t in tests:
    if t != 'base':
        T[t] = SB.gen[t]
par_idx = [names.index(n) for n in ('h0', 's0') if n in names] + [names.index(n) for n in A.xpar.split(',') if n]
nraw = len(eqs)
GUARDS = []
if A.elim:
    eqs, T, graw = lin_eliminate(eqs, T, C, par_idx, verbose=A.elim > 1)
    GUARDS = squarefree_guards(graw, C)
seen = set(); e2 = []
for f in eqs:
    lc = int(f.leading_coefficient()); f = f * pow(lc, -1, p)
    if str(f) not in seen:
        seen.add(str(f)); e2.append(f)
eqs = e2
used = set()
for f in eqs:
    used |= {j for j, d in enumerate(f.degrees()) if d}
print('BUILT', json.dumps(dict(L=A.L, h0=A.h0, s0=A.s0, M=A.M, p=p, raw=nraw, equations=len(eqs), active=[names[j] for j in sorted(used)],
                               maxdeg=max([int(f.total_degree()) for f in eqs] or [0]), terms=sum(len(f) for f in eqs),
                               seconds=round(time.time() - t0, 1))), flush=True)
for gq in GUARDS:
    print('   GUARD', str(gq)[:300])
print('   g_M =', str(T['gM'])[:300])
def pstr(f, prefix=''):
    terms = []
    for m, co in f.to_dict().items():
        t = [str(int(co))] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1:
                t.append(n)
            elif e > 1:
                t.append('%s^%d' % (n, e))
        terms.append('*'.join(t))
    return '+'.join(terms) if terms else '0'
base = [pstr(f) for f in eqs]
pars = [n for n in A.xpar.split(',') if n] + [n for n in ('h0', 's0') if n in names]
for t in tests:
    es = list(base); u2 = set(used); vs0 = []
    gf = T['gM']
    es.append(pstr(gf, 'T2') + '+' + str(p - 1)); vs0.append('T2'); u2 |= {j for j, d in enumerate(gf.degrees()) if d}
    if A.sguard:
        es.append('1*T3*s0+' + str(p - 1)); vs0.append('T3'); u2.add(names.index('s0'))
    if GUARDS and A.gguard:
        prod = C.from_dict({tuple([0] * len(names)): 1})
        for gq in GUARDS:
            prod = prod * gq
        es.append(pstr(prod, 'T5') + '+' + str(p - 1)); vs0.append('T5'); u2 |= {j for j, d in enumerate(prod.degrees()) if d}
    if t != 'base':
        f = T[t]
        if f.is_zero() or f.total_degree() == 0:
            print('TESTFILE', t, 'target is the constant', f); continue
        es.append(pstr(f, 'T') + '+' + str(p - 1)); vs0.insert(0, 'T'); u2 |= {j for j, d in enumerate(f.degrees()) if d}
    kv = [names[j] for j in sorted(u2) if names[j] not in pars][::-1]
    vs = vs0 + kv + [n for n in pars if names.index(n) in u2]
    src = 'swarm/M48/runs/%s_p%d_L%d_%s.ms' % (A.tag, p, A.L, t)
    with open(src, 'w') as fh:
        fh.write(','.join(vs) + '\n' + str(p) + '\n' + ',\n'.join(es) + '\n')
    print('TESTFILE', t, src, 'vars', len(vs), 'eqs', len(es), flush=True)
