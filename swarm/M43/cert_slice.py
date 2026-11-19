"""M43 step 1: exact Nullstellensatz certificate 1 = sum_i a_i g_i over Q for the stage-<=10 slice system at
p0 = (1, -2, 3/2) (M42 slice core: 5 stage-9 + 13 stage-10 polys g_i in s1v,s2v,nr2,nr3,ni2, each made primitive in Z[x]).
Method (K23 (a) variant): Singular `lift` mod a prime gives the supports S_i of cofactors; the linear system
sum_i a_i g_i = 1 restricted to these supports is solved exactly over Q (flint, Dixon) on a maximal set of independent
equations found mod p, then the identity is verified exactly with flint mpoly.
usage: cert_slice.py [prime=32003] [subset=all]     writes runs/cert_p0.json.gz"""
import sys, os, json, gzip, time, re
from fractions import Fraction
from math import lcm, gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from singrun import run_sing
from subsets import load, X
from flint import fmpz_mat, nmod_mat, fmpq_mpoly_ctx, fmpz_mpoly_ctx, Ordering, fmpq, fmpz

t0 = time.time()
PR = int(sys.argv[1]) if len(sys.argv) > 1 else 32003
SUB = sys.argv[2] if len(sys.argv) > 2 else 'all'


def primint(q):
    den = 1
    for c in q.values():
        den = lcm(den, c.denominator)
    ints = {e: int(c * den) for e, c in q.items()}
    g = 0
    for v in ints.values():
        g = gcd(g, v)
    return {e: v // g for e, v in ints.items()}


P = [primint(q) for q in load()]
idx = list(range(len(P))) if SUB == 'all' else [int(i) for i in SUB.split(',')]
G = [P[i] for i in idx]


def sing_poly(q):
    ts = []
    for e, v in q.items():
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('%d%s' % (v % PR, '*' + mono if mono else ''))
    return '+'.join(ts)


# 1. supports from Singular lift mod PR
scr = 'ring r = %d, (%s), dp;\nideal I = %s;\nmatrix T = lift(I, ideal(1));\nint i; int j;\n' % (PR, ','.join(X), ',\n'.join(sing_poly(q) for q in G))
scr += 'for (i = 1; i <= nrows(T); i++) { poly a = T[i,1]; for (j = 1; j <= size(a); j++) { print("SUPP " + string(i) + " " + string(leadexp(a[j]))); } kill a; }\nquit;\n'
out, why, sec, peak = run_sing(scr, timeout=600)
assert why is None, why
supp = [[] for _ in G]
for l in out.splitlines():
    if l.startswith('SUPP'):
        _, i, e = l.split(None, 2)
        supp[int(i) - 1].append(tuple(int(v) for v in e.split(',')))
print('lift mod %d: %.1fs, cofactor terms %s, total %d' % (PR, sec, [len(s) for s in supp], sum(map(len, supp))), flush=True)

# 2. linear system: unknowns (i, m), equations monomials
cols = [(i, m) for i in range(len(G)) for m in supp[i]]
rowid = {}
entries = []          # (row, col, int)
for c, (i, m) in enumerate(cols):
    for e, v in G[i].items():
        mu = tuple(a + b for a, b in zip(m, e))
        r = rowid.setdefault(mu, len(rowid))
        entries.append((r, c, v))
zero = (0,) * len(X)
r1 = rowid.setdefault(zero, len(rowid))
nr, nc = len(rowid), len(cols)
print('system: %d equations x %d unknowns, %d entries, %.1fs' % (nr, nc, len(entries), time.time() - t0), flush=True)

# 3. mod p: pivot columns, then independent rows (constant row first)
M = nmod_mat(nr, nc, PR)
for r, c, v in entries:
    M[r, c] = (int(M[r, c]) + v) % PR
Aug = nmod_mat(nr, nc + 1, PR)
for r, c, v in entries:
    Aug[r, c] = M[r, c]
Aug[r1, nc] = 1
R, rk = Aug.rref()
piv = []
row = 0
for c in range(nc + 1):
    if row < rk and int(R[row, c]) != 0:
        piv.append(c); row += 1
assert nc not in piv, 'inconsistent mod p'
print('rank mod p %d (unknowns %d), %.1fs' % (rk, nc, time.time() - t0), flush=True)
# independent rows of M[:, piv]: rref of the transpose
order = [r1] + [r for r in range(nr) if r != r1]
Tm = nmod_mat(len(piv), nr, PR)
for j, c in enumerate(piv):
    for k, r in enumerate(order):
        pass
colsel = {c: j for j, c in enumerate(piv)}
for r, c, v in entries:
    if c in colsel:
        k = order.index(r) if False else None
# build transpose with rows reordered
pos = {r: k for k, r in enumerate(order)}
for r, c, v in entries:
    if c in colsel:
        Tm[colsel[c], pos[r]] = (int(Tm[colsel[c], pos[r]]) + v) % PR
R2, rk2 = Tm.rref()
rsel = []
row = 0
for k in range(nr):
    if row < rk2 and int(R2[row, k]) != 0:
        rsel.append(order[k]); row += 1
assert rk2 == len(piv) and rsel[0] == r1, (rk2, len(piv), rsel[:3])
print('square system %d x %d, %.1fs' % (len(piv), len(piv), time.time() - t0), flush=True)

# 4. exact solve over Q
n = len(piv)
rpos = {r: k for k, r in enumerate(rsel)}
A = fmpz_mat(n, n)
for r, c, v in entries:
    if c in colsel and r in rpos:
        A[rpos[r], colsel[c]] += v
bvec = fmpz_mat(n, 1)
bvec[0, 0] = 1
sol = A.solve(bvec)
print('solved over Q, %.1fs' % (time.time() - t0), flush=True)

# 5. exact verification with flint mpoly
ctx = fmpq_mpoly_ctx.get(X, Ordering.degrevlex)
gp = [ctx.from_dict({e: v for e, v in q.items()}) for q in G]
acc = ctx.from_dict({})
cof = [dict() for _ in G]
for j, c in enumerate(piv):
    i, m = cols[c]
    val = sol[j, 0]
    if val != 0:
        cof[i][m] = val
for i in range(len(G)):
    if cof[i]:
        acc += ctx.from_dict(cof[i]) * gp[i]
ok = (acc == ctx.from_dict({zero: 1}))
dig = max((len(str(v.p)) + len(str(v.q)) for c in cof for v in c.values()), default=0)
print('VERIFIED (flint): sum a_i g_i == 1 :', ok, '| max digits num+den %d, terms %d, %.1fs' % (
    dig, sum(len(c) for c in cof), time.time() - t0), flush=True)
if ok:
    data = {'what': 'M43: 1 = sum a_i g_i over Q, stage-<=10 slice system at p0 = (1,-2,3/2)', 'vars': X,
            'indices_in_M42_slice': idx,
            'g': [[[list(e), str(v)] for e, v in q.items()] for q in G],
            'a': [[[list(m), str(v)] for m, v in c.items()] for c in cof]}
    path = os.path.join(HERE, 'runs', 'cert_p0_full.json.gz.out')          # > 2 MB: stays local (regenerate: this script, ~70 s)
    json.dump(data, gzip.open(path, 'wt'))
    import hashlib
    # canonical text of the cofactors (Singular syntax, one line per i): input of check_cert_singular.py
    lines = []
    for i, c in enumerate(cof):
        ts = []
        for m, v in sorted(c.items()):
            mono = '*'.join('%s^%d' % (nm, k) for nm, k in zip(X, m) if k)
            ts.append('(%s)%s' % (str(v), '*' + mono if mono else ''))
        lines.append('+'.join(ts) if ts else '0')
    txt = '\n'.join(lines) + '\n'
    open(os.path.join(HERE, 'runs', 'cert_p0_cof.out'), 'w').write(txt)
    h = hashlib.sha256(txt.encode()).hexdigest()
    rec = {'prime': PR, 'subset': idx, 'unknowns': [[cols[c][0], list(cols[c][1])] for c in piv],
           'equations': [list(next(mu for mu, r in rowid.items() if r == rr)) for rr in rsel] if False else None,
           'sha256_cof_txt': h, 'max_digits': dig, 'terms': sum(len(c) for c in cof)}
    inv = {r: mu for mu, r in rowid.items()}
    rec['equations'] = [list(inv[rr]) for rr in rsel]
    json.dump(rec, open(os.path.join(HERE, 'runs', 'cert_p0_recipe.json'), 'w'))
    print('wrote', path, os.path.getsize(path), 'bytes; cofactor text sha256', h)
