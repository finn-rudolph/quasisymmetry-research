"""Filter check (round-10 panel shortlist): do the census triple zeros that sit on rational drop planes mod p stay on
the plane p-adically?

For a census hit pt = (h, g, s) mod p of a triple T (tripA: core[0..4] + core[5, 8, 6]; tripB: core[0..4] +
core[5, 8, 9]), T is a square system of 8 equations in the 8 unknowns (x, h, g, s), x = (s1v, s2v, nr2, nr3, ni2).
1. x mod p: msolve -g 2 on T specialised at pt (vdim 1 in the census) -> the unique zero.
2. The 8 x 8 Jacobian of T in (x, h, g, s) mod p.  If invertible, Hensel (Newton over Z/p^N) gives the unique
   Z_p-point of T over that zero.
3. Report the p-adic valuation of each drop-plane form (h - s, 2h + s, g - 2h, 4h + 5g, 5g - 12h, 5g - 12s) and of
   g - s at the lifted point: valuation >= N means "on the plane to precision N" (a zero of T in characteristic 0 on
   the plane), valuation 1 means the plane membership mod p was accidental.
usage: .venv/bin/python rounds/R10/panel/work_filter/hensel_triple.py p h g s tripA|tripB [N]
Exact mod p^N (CLAIM-level: one prime, one point).  Written 2026-11-22 by the panel filter (Claude Opus 5.5)."""
import os, sys, time, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46'))
import m46lib
from qslib.msolve import write_input, run_msolve, UNIT, parse_polynomial

p = int(sys.argv[1]); pt = tuple(int(a) % p for a in sys.argv[2:5]); which = sys.argv[5]
N = int(sys.argv[6]) if len(sys.argv) > 6 else 24
ROWS = {'tripA': (0, 1, 2, 3, 4, 5, 8, 6), 'tripB': (0, 1, 2, 3, 4, 5, 8, 9)}[which]
X = list(m46lib.X)
t0 = time.time()
core = m46lib.load_core('stage10')
# full 8-variable term lists: (e5 + a3, c)
POL = []
for j in ROWS:
    POL.append([(tuple(e) + tuple(a), c) for e, cp in core[j].items() for a, c in cp.items()])
print('# p = %d, point %s, %s rows %s, terms %s, load %.1f s' % (p, pt, which, ROWS, [len(t) for t in POL],
      time.time() - t0), flush=True)


def spec(j, pt):
    out = {}
    for e, cp in core[j].items():
        v = sum(c * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p) for a, c in cp.items()) % p
        if v:
            out[e] = v
    return out


# 1. the zero x mod p
work = tempfile.mkdtemp(prefix='hens_', dir=os.environ.get('TMPDIR', '/tmp'))
f = os.path.join(work, 't.ms')
hgs = pt[0] * pt[1] * pt[2] % p
write_input(f, [spec(j, pt) for j in ROWS], p, X, guards=[{(0,) * 5: hgs}], keep_unused=True)
r = run_msolve(f, mode='g2', timeout=300, threads=1)
assert r.answer.ok, r.answer.reason
assert r.answer.status != UNIT, 'unit ideal: not a hit'
print('# msolve g2: %d elements, vdim %s' % (len(r.answer.basis), r.answer.vdim()), flush=True)
vars_ = list(r.answer.variables)
x0 = {}
for g in r.answer.basis:
    q = parse_polynomial(g, vars_)
    lin = [e for e in q if sum(e) == 1]
    assert len(lin) == 1 and all(sum(e) <= 1 for e in q), ('basis element not linear in one variable', g)
    i = lin[0].index(1)
    c0 = q.get(tuple([0] * len(vars_)), 0)
    x0[vars_[i]] = (-c0 * pow(q[lin[0]], -1, p)) % p
xp = [x0[v] for v in X]
print('# zero x mod p: %s' % dict(zip(X, xp)), flush=True)
z = xp + list(pt)                       # 8 unknowns


def ev(z, M):
    """F(z) and Jacobian mod M"""
    nv = 8
    maxe = [0] * nv
    for T in POL:
        for e, c in T:
            for i in range(nv):
                if e[i] > maxe[i]:
                    maxe[i] = e[i]
    pw = []
    for i in range(nv):
        row = [1]
        for k in range(maxe[i]):
            row.append(row[-1] * z[i] % M)
        pw.append(row)
    F, J = [], []
    for T in POL:
        fv = 0
        jv = [0] * nv
        for e, c in T:
            m = c
            for i in range(nv):
                if e[i]:
                    m = m * pw[i][e[i]] % M
            fv += m
            for i in range(nv):
                if e[i]:
                    d = c * e[i]
                    for k in range(nv):
                        if e[k]:
                            d = d * pw[k][e[k] - (1 if k == i else 0)] % M
                    jv[i] += d
        F.append(fv % M)
        J.append([v % M for v in jv])
    return F, J


def solve_mod(J, b, M, p):
    """J y = b mod M (M a power of p), J invertible mod p; Gaussian elimination with unit pivots"""
    n = len(J)
    A = [row[:] + [b[i]] for i, row in enumerate(J)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] % p), None)
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], -1, M)
        A[c] = [v * inv % M for v in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                fct = A[r][c]
                A[r] = [(v - fct * w) % M for v, w in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


F, J = ev(z, p)
assert all(v == 0 for v in F), ('not a zero mod p', F)
# rank of J mod p
A = [row[:] for row in J]
rk = 0
for c in range(8):
    piv = next((r for r in range(rk, 8) if A[r][c] % p), None)
    if piv is None:
        continue
    A[rk], A[piv] = A[piv], A[rk]
    inv = pow(A[rk][c], -1, p)
    A[rk] = [v * inv % p for v in A[rk]]
    for r in range(8):
        if r != rk and A[r][c]:
            fct = A[r][c]
            A[r] = [(v - fct * w) % p for v, w in zip(A[r], A[rk])]
    rk += 1
print('# Jacobian rank mod p: %d of 8' % rk, flush=True)
if rk < 8:
    print('RESULT singular Jacobian: no Hensel lift by this test (the zero is not simple in (x, h, g, s))')
    sys.exit(0)
prec = 1
while prec < N:
    prec = min(2 * prec, N)
    M = p ** prec
    F, J = ev(z, M)
    dz = solve_mod(J, F, M, p)
    z = [(a - b) % M for a, b in zip(z, dz)]
M = p ** N
F, _ = ev(z, M)
assert all(v == 0 for v in F), 'Newton failed'
h, g, s = z[5], z[6], z[7]


def val(v):
    v %= M
    if v == 0:
        return '>=%d' % N
    k = 0
    while v % p == 0:
        v //= p; k += 1
    return str(k)


forms = {'h-s': h - s, '2h+s': 2 * h + s, 'g-2h': g - 2 * h, '4h+5g': 4 * h + 5 * g, '5g-12h': 5 * g - 12 * h,
         '5g-12s': 5 * g - 12 * s, 'g-s': g - s, 'h+2s': h + 2 * s, '5h+4s': 5 * h + 4 * s}
print('RESULT lifted to p^%d (F = 0 mod p^%d checked); p-adic valuations of plane forms at the lift: %s' %
      (N, N, ', '.join('%s %s' % (k, val(v)) for k, v in forms.items())))
# stage-9 x-Jacobian (rows core[0..4] = POL[0..4], columns x) at the lift: its determinant's valuation says whether the
# triple jet is a multiple point of the stage-9 fibre in characteristic 0 (valuation >= N) or only mod p (finite)
_, J = ev(z, M)
A = [row[:5] for row in J[:5]]
det = 1
for c in range(5):
    piv = min(range(c, 5), key=lambda r: (int(val(A[r][c]).lstrip('>=')) if A[r][c] % M else 10 ** 9))
    if A[piv][c] % M == 0:
        det = 0
        break
    A[c], A[piv] = A[piv], A[c]
    det = det * A[c][c] % M
    # eliminate below with p-adic division (pivot of minimal valuation)
    k = int(val(A[c][c]))
    u = A[c][c] // p ** k
    uinv = pow(u, -1, M)
    for r in range(c + 1, 5):
        if A[r][c] % M:
            kr = int(val(A[r][c]))
            assert kr >= k
            fct = (A[r][c] // p ** k) * uinv % M
            A[r] = [(a - fct * b) % M for a, b in zip(A[r], A[c])]
print('RESULT stage-9 x-Jacobian det at the lift: valuation %s (>= %d means a multiple stage-9 point in char 0)' %
      (val(det), N))
print('# total %.1f s' % (time.time() - t0))
