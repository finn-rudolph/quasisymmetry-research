"""Referee of M70: independent check of (S1) rank C <= 26 at every jet (not the lane's code).

Part A (on M56's Q-model, $M70_TMP/qmodel.pkl): reads the odd matrix directly and checks, with sympy only,
  (1) the odd columns of levels 7-8 occur only in the rows R7 u R8, level 8 only in R8, o8_0 in no row;
  (2) every 5 x 5 minor of A7 = R7 x (o7_0..o7_4) vanishes identically (all 56, expanded over Q[jet, h, g, s]).
  Then, at EVERY point: any x != 0 in ker A7(pt) (exists by (2)) extends by y with B8 y = -J7 x if rank B8 = 3, so
  dim ker C >= 1 (o8_0) + dim ker B8 + 1 >= 4; if rank B8 < 3 then dim ker C >= 1 + 3. Hence rank C <= 26.
Part B (M40's engine directly, at a prime not used by the Q-model's CRT): with (h, g, s) symbolic mod p, the same
  support structure, and A7, B8 equal to the Q-model's entries reduced mod p (checks the lift for these entries); then
  at random points (jet, h, g, s) mod p: rank C = 26 and the four kernel vectors (e(o8_0), ker B8, x = (2h+s, s, 6s,
  -20s, 6s) extended) are in ker C; and on the special loci h = 0, s = 0, h = s = 0: rank C <= 26.
usage: ref_rankC.py [p]     (default p = 33554393, below the CRT primes)
"""
import sys, os, pickle, itertools, random, time
from fractions import Fraction
import sympy as sp
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, ROOT)

t0 = time.time()
TMP = os.environ['M70_TMP']
Q = pickle.load(open(os.path.join(TMP, 'qmodel.pkl'), 'rb'))
names, cols, labels = Q['names'], Q['onames'], Q['odd_labels']
pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
syms = sp.symbols(' '.join(names))
H, G, S = syms[pidx[0]], syms[pidx[1]], syms[pidx[2]]


def ent(r, c):
    return Q['odd'].get((labels[r][0], labels[r][1], c), {})


def tosym(d):
    return sp.Add(*[sp.Rational(c.numerator, c.denominator) * sp.Mul(*[syms[i] ** e for i, e in enumerate(m) if e])
                    for m, c in d.items()]) if d else sp.Integer(0)


L7 = ['o7_%d' % i for i in range(6)]; L8 = ['o8_%d' % i for i in range(6)]
nrow = len(labels)
R8 = [r for r in range(nrow) if any(ent(r, c) for c in L8)]
R7 = [r for r in range(nrow) if r not in R8 and any(ent(r, c) for c in L7)]
print('A: rows with level-8 entries %s; rows with level-7 but no level-8 entries %s; o8_0 occurs in a row: %s'
      % (R8, R7, any(ent(r, 'o8_0') for r in range(nrow))))
A7 = sp.Matrix([[tosym(ent(r, c)) for c in L7[:5]] for r in R7])
B8 = sp.Matrix([[tosym(ent(r, c)) for c in L8[1:]] for r in R8])
J7 = sp.Matrix([[tosym(ent(r, c)) for c in L7[:5]] for r in R8])
print('A: A7 entries free of jet variables: %s; B8 entries free of jet variables: %s; J7 (rows R8 x o7_0..4) jet-dependent: %s'
      % (A7.free_symbols <= {H, G, S}, B8.free_symbols <= {H, G, S}, not (J7.free_symbols <= {H, G, S})))
nz = 0
for rr in itertools.combinations(range(A7.rows), 5):
    if sp.expand(A7[list(rr), :].det(method='berkowitz')) != 0:
        nz += 1
print('A: 5 x 5 minors of A7 not identically zero: %d of %d' % (nz, len(list(itertools.combinations(range(A7.rows), 5)))))
m3 = [sp.factor(B8[:, list(cc)].det()) for cc in itertools.combinations(range(5), 3)]
print('A: 3 x 3 minors of B8: %s' % m3)
x = sp.Matrix([2 * H + S, S, 6 * S, -20 * S, 6 * S])
print('A: A7 x = 0 for x = (2h+s, s, 6s, -20s, 6s): %s' % ((A7 * x).applyfunc(sp.expand) == sp.zeros(A7.rows, 1)))
print('A: done (%.1fs)' % (time.time() - t0), flush=True)

# ---- Part B: M40's engine at a fresh prime ----
from m40_engine import Model
import m40_point as mp
p = int(sys.argv[1]) if len(sys.argv) > 1 else 33554393
assert p not in Q['primes']
M = Model(p, 9, verbose=False)
B = M.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
bn = B['names']; assert list(bn[:len(names)]) == list(names[:len(bn)]) or True
print('B: engine mod %d built (%.0fs); names equal to the Q-model\'s: %s' % (p, time.time() - t0, list(bn) == list(names)))
from flint import nmod_mat
assert [(st, mon) for (st, mon, d) in B['odd']] == [tuple(l) for l in labels], 'row labels differ'
assert list(M.onames_all) == list(cols)


def qmod(c):
    return c.numerator % p * pow(c.denominator % p, -1, p) % p


mism = 0; nent = 0
for r, (st, mon, d) in enumerate(B['odd']):
    for c in cols:
        fe = d.get(c)
        de = {tuple(int(x) for x in m): int(v) for m, v in fe.to_dict().items()} if fe is not None else {}
        dq = {m: qmod(v) for m, v in ent(r, c).items()}
        dq = {m: v for m, v in dq.items() if v}
        de = {m: v % p for m, v in de.items() if v % p}
        nent += bool(dq) or bool(de)
        mism += (dq != de)
print('B: odd matrix of the engine mod %d (not a CRT prime) against the Q-model reduced mod p: %d of %d non-zero entries differ'
      % (p, mism, nent), flush=True)
mis_e = 0
for (st, mon, f), lab in zip(B['inv'], Q['inv_labels']):
    de = {tuple(int(x) for x in m): int(v) % p for m, v in f.to_dict().items() if int(v) % p}
    dq = {m: qmod(v) for m, v in Q['inv'][lab].items() if qmod(v)}
    mis_e += (de != dq)
mis_x = sum(({tuple(int(x) for x in m): int(v) % p for m, v in B['extras'][k].to_dict().items() if int(v) % p}
             != {m: qmod(v) for m, v in Q['ex'][k].items() if qmod(v)}) for k in Q['ex'])
print('B: the 28 even conditions and the 8 extras (q = 2 u2_200, ...) of the engine mod %d against the Q-model: %d, %d differ'
      % (p, mis_e, mis_x), flush=True)
rng = random.Random(70)
names_l = list(names)


def Cmat(vals):
    """C (28 x 30) and the full M (28 x 32) at a point, from the engine's polynomials (nmod_mpoly evaluation)"""
    rowsM = []
    for (st, mon, d) in B['odd']:
        rowsM.append([int(d[c](*vals)) if c in d else 0 for c in cols])
    return rowsM


def rank(rows):
    return nmod_mat(rows, p).rank() if rows and rows[0] else 0


iC = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
ip = pidx
res = {}
for locus in ('generic', 'h=0', 's=0', 'h=s=0', 'g=0'):
    rk = []
    for trial in range(4):
        vals = [rng.randrange(p) for _ in names_l]
        if locus in ('h=0', 'h=s=0'):
            vals[ip[0]] = 0
        if locus in ('s=0', 'h=s=0'):
            vals[ip[2]] = 0
        if locus == 'g=0':
            vals[ip[1]] = 0
        Mfull = Cmat(vals)
        C = [[r[j] for j in iC] for r in Mfull]
        rC = rank(C)
        h, g, s = vals[ip[0]], vals[ip[1]], vals[ip[2]]
        ok_k = None
        if locus == 'generic':
            ci = {c: j for j, c in enumerate([cols[j] for j in iC])}
            kv = []
            k1 = [0] * 30; k1[ci['o8_0']] = 1; kv.append(k1)
            for v in ([-7, 35, -21, 1, 0], [84 * (h + s), -280 * (h + s), 84 * (h + s), 0, 1]):
                k = [0] * 30
                for t, c in enumerate(L8[1:]):
                    k[ci[c]] = v[t] % p
                kv.append(k)
            xx = [(2 * h + s) % p, s, 6 * s % p, -20 * s % p, 6 * s % p]
            # y: solve B8 y = -J7 x on o8_1..o8_3 (B8's first three columns have the constant minor -5760)
            Bm = [[C[r][ci[c]] for c in L8[1:4]] for r in R8]
            rhs = [(-sum(C[r][ci[c]] * xv for c, xv in zip(L7[:5], xx))) % p for r in R8]
            sol = nmod_mat(Bm, p).solve(nmod_mat([[v] for v in rhs], p))
            k4 = [0] * 30
            for c, xv in zip(L7[:5], xx):
                k4[ci[c]] = xv
            for t, c in enumerate(L8[1:4]):
                k4[ci[c]] = int(sol[t, 0])
            kv.append(k4)
            ok_k = all(all(sum(a * b for a, b in zip(row, k)) % p == 0 for row in C) for k in kv) and rank(kv) == 4
        rk.append((rC, ok_k))
    res[locus] = rk
    print('B: %-7s rank C at 4 random points: %s%s' % (locus, [r for r, _ in rk],
          ('; the four kernel vectors in ker C and independent: %s' % [k for _, k in rk]) if locus == 'generic' else ''), flush=True)
print('B: done (%.0fs)' % (time.time() - t0))
