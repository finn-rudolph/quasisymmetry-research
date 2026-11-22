# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Referee's independent re-derivation of X38's residual classification at one prime.

Written without X38's closure.py, residual_analysis.py or independent_fibre.py: it reads only
the copied cluster arrays (D.npz of the three orders, closure.npz with R0, R1) and checks:
  1. hashes against work/cluster_copy/sha256.txt;
  2. exact stripping of s, g, g-6, g+12 from the three raw curves (own code);
  3. 48 g s - (g-24)(g+42) divides A and C (exact substitution g^m X(g, N/g) = 0, and an
     nmod_mpoly remainder test), and not B;
  4. the cluster resultants R0 = Res_s(A, B), R1 = Res_s(A, C + 2B) at random g0 (formal degrees);
  5. G = gcd(R0, R1), its multiplicities at g = 0, 6, -12, the residual Qres (degree 2318),
     Qres = (g + 48) Qoff, Qres squarefree; its factor degrees; Qres = the lane's committed residual;
  6. no s-leading-coefficient drop of A, B (hence of C + 2B) on Qres; deg_s C < deg_s B;
  7. T = g^n B(g, N/g) with its g, g-6, g+12 parts removed equals Qoff up to a scalar;
  8. gcd(Qoff, g N) = 1; A, B, C all vanish at (-48, 0); N(-48) != 0.
Usage (repository root): python swarm/X38/review/ref_residual.py P [--fault]
--fault perturbs one coefficient of B before step 7 (the check must then fail).
"""
import hashlib
import random
import resource
import sys
import time

import numpy as np
from flint import nmod_poly, nmod_mpoly_ctx

P = int(sys.argv[1])
FAULT = '--fault' in sys.argv
assert P in (2147483647, 2147483629)
BASE = 'swarm/X38/work/cluster_copy'
ORD = ['degasc', 'degasc_rev', 'degasc_r7']
T0 = time.time()


def say(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


want = {}
for line in open(BASE + '/sha256.txt'):
    if line.strip():
        h, rel = line.split()
        want[rel] = h
for rel in ['%d/closure.npz' % P] + ['%d/%s/D.npz' % (P, o) for o in ORD]:
    assert sha(BASE + '/' + rel) == want[rel], rel
say('HASHES OK', P)

g = nmod_poly([0, 1], P)
one = nmod_poly([1], P)


def load(order):
    z = np.load('%s/%d/%s/D.npz' % (BASE, P, order))
    assert int(z['P']) == P
    D = z['D'].astype(np.int64)          # D[i, j] = coefficient of g^i s^j (assemble's layout)
    cols = [nmod_poly(D[:, j].tolist(), P) for j in range(D.shape[1])]
    while not cols[-1]:
        cols.pop()
    return cols


def val0(f):
    c = f.coeffs()
    return next(i for i, x in enumerate(c) if int(x))


def strip(cols):
    vs = next(j for j, c in enumerate(cols) if c)
    cols = cols[vs:]
    vg = min(val0(c) for c in cols if c)
    cols = [c.right_shift(vg) if c else c for c in cols]   # nmod_poly shift by vg = divide by g^vg
    out = [('s', vs), ('g', vg)]
    for r in (6, -12):
        lin = nmod_poly([-r % P, 1], P)
        e = 0
        while all((not c) or not int(c(r % P)) for c in cols):
            cols = [c // lin if c else c for c in cols]
            e += 1
        out.append((r, e))
    return cols, out


def total_degree(cols):
    return max(j + c.degree() for j, c in enumerate(cols) if c)


cur = {}
for o in ORD:
    cols, rem = strip(load(o))
    cur[o] = cols
    say('STRIP', o, rem, 's-degree', len(cols) - 1, 'g-degree', max(c.degree() for c in cols),
        'total', total_degree(cols))
A, B, C = (cur[o] for o in ORD)
m, n, k = len(A) - 1, len(B) - 1, len(C) - 1
assert k < n, 'C + 2B must have the formal degree and lead of B'

N48 = nmod_poly([-1008 % P, 18, 1], P)          # 48 N = (g-24)(g+42)
inv48 = pow(48, -1, P)
N = N48 * inv48


def conic_sub(cols):
    d = len(cols) - 1
    R = cols[-1]
    for j in range(d - 1, -1, -1):
        R = R * N + cols[j].left_shift(d - j) if cols[j] else R * N
    return R


TA, TB, TC = conic_sub(A), conic_sub(B), conic_sub(C)
say('CONIC SUBSTITUTION zero(A, B, C) =', not TA, not TB, not TC, 'deg T_B', TB.degree())
assert not TA and not TC and TB

# second, independent divisibility test: remainder modulo F in F_p[g, s]
ctx = nmod_mpoly_ctx.get(('g', 's'), P)


def mp(cols):
    d = {}
    for j, c in enumerate(cols):
        for i, x in enumerate(c.coeffs()):
            if int(x):
                d[(i, j)] = int(x)
    return ctx.from_dict(d)


F = ctx.from_dict({(1, 1): 48, (2, 0): P - 1, (1, 0): P - 18, (0, 0): 1008})
for name, cols in (('A', A), ('C', C), ('B', B)):
    t = time.time()
    r = mp(cols) % F
    say('MPOLY REMAINDER mod 48gs-(g-24)(g+42):', name, 'zero' if r.is_zero() else 'nonzero',
        '%.1fs' % (time.time() - t))
    assert r.is_zero() == (name != 'B')

z = np.load('%s/%d/closure.npz' % (BASE, P))
R0 = nmod_poly(z['R0'].tolist(), P)
R1 = nmod_poly(z['R1'].tolist(), P)
del z
say('RESULTANT DEGREES', R0.degree(), R1.degree())

Mx = [C[j] + 2 * B[j] if j <= k else 2 * B[j] for j in range(n + 1)]
rng = random.Random(20261121 + P)
checked = 0
while checked < 3:
    x = rng.randrange(1, P)
    a = nmod_poly([int(c(x)) for c in A], P)
    b = nmod_poly([int(c(x)) for c in B], P)
    mm = nmod_poly([int(c(x)) for c in Mx], P)
    if a.degree() < m or b.degree() < n or mm.degree() < n:
        continue
    r0, r1 = int(a.resultant(b)), int(a.resultant(mm))
    say('SPOT g0 =', x, 'R0 match', r0 == int(R0(x)), 'R1 match', r1 == int(R1(x)))
    assert r0 == int(R0(x)) and r1 == int(R1(x))
    checked += 1

t = time.time()
G = R0.gcd(R1)
say('GCD degree', G.degree(), '%.1fs' % (time.time() - t))
mult = {}
v = val0(G)
G = G.right_shift(v)
mult[0] = v
for r in (6, -12):
    lin = nmod_poly([-r % P, 1], P)
    e = 0
    while not int(G(r % P)):
        G = G // lin
        e += 1
    mult[r] = e
Qres = G * pow(int(G.coeffs()[-1]), -1, P)
say('MULTIPLICITIES at g = 0, 6, -12:', mult, 'residual degree', Qres.degree())
assert not int(Qres((-48) % P))
Qoff, rr = divmod(Qres, g + 48)
assert not rr
say('Qres = (g+48) Qoff, deg Qoff', Qoff.degree(), 'squarefree', Qres.gcd(Qres.derivative()) == one)
assert Qres.gcd(Qres.derivative()) == one

t = time.time()
_, fs = Qres.factor()
say('FACTOR degrees of Qres (multiplicity):', sorted((f.degree(), e) for f, e in fs), '%.1fs' % (time.time() - t))
import json
lane = json.loads(open('swarm/X38/runs/residual_%d.factors.txt' % P).read().split('\n', 1)[1])
say('Qres equals the lane\'s committed residual (runs/residual_%d.factors.txt):' % P,
    [int(c) for c in Qres.coeffs()] == lane['residual_coefficients'])
for name, cols in (('A', A), ('B', B), ('C', C)):
    say('gcd(lc_s(%s), Qres) degree' % name, cols[-1].gcd(Qres).degree())
assert A[-1].gcd(Qres) == one and B[-1].gcd(Qres) == one

if FAULT:
    B[n // 2] = B[n // 2] + 1
    TB = conic_sub(B)
    say('FAULT INJECTED: +1 on the constant g-coefficient of s^%d in B' % (n // 2))
T = TB
tm = {}
v = val0(T)
T = T.right_shift(v)
tm[0] = v
for r in (6, -12):
    lin = nmod_poly([-r % P, 1], P)
    e = 0
    while not int(T(r % P)):
        T = T // lin
        e += 1
    tm[r] = e
T = T * pow(int(T.coeffs()[-1]), -1, P)
same = (T == Qoff)
say('T_B: removed', tm, 'remaining degree', T.degree(), 'equals Qoff:', same)
assert same, 'third-curve conic intersection differs from Qoff'
assert Qoff.gcd(g * N48) == one
assert all(not int(cols[0]((-48) % P)) for cols in (A, B, C)) and int(N((-48) % P))
say('Qoff coprime to g N; A, B, C vanish at (-48, 0); N(-48) != 0')
say('PASS P', P, 'peak_MiB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
