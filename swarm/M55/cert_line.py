# Last updated 2026-11-19 13:20 by M55 (copy of swarm/M53/cert_line.py; M55 changes marked 'M55': membership form
# D(t) * rhs = sum C_i F_i with a monomial rhs from the system file (key 'rhs'; default 1 = M53's form), verify asserts
# D != 0 and monic (M53 referee), lean struct/series for large links)
"""cert_line.py: exact one-parameter Nullstellensatz certificates over Q(t), with a FIXED support and FIXED pivot
columns (never CRT of raw `lift` outputs: KNOWLEDGE K23, X29).

Statement certified.  F_1..F_m in Q[t][x_1..x_n] (guards enter as Rabinowitsch rows g*tt - 1, targets as f*T - 1).
Output: D(t) in Q[t] (monic) and cofactors C_i in Q[t][x] with
        D(t) = sum_i C_i(t, x) F_i(t, x)        (an identity in Q[t, x], checked exactly by `verify`).
Then for every complex t0 with D(t0) != 0 the system F(t0, x) = 0 has no solution.  Two column orders give D_1, D_2;
if gcd(D_1, D_2) is a product of guard factors, the system has no solution for every t0 off the guard loci.

Method.  Support S_i of C_i: from a Singular lift(I, 1) mod p at a random t0 (union over --npoints points).  Unknowns
u_{i,m} (m in S_i); equations: coefficients of sum C_i F_i - 1 in x.  Pivot columns: RREF at a random t* mod P in the
chosen column order; non-pivot unknowns = 0; square subsystem on pivot rows (RREF of the transpose).  The canonical
solution u(t) = A_s(t)^(-1) e is a vector of rational functions of t; it is evaluated at N random points mod many
31-bit primes, reconstructed per prime (common denominator from a random combination, extended Euclid), then
Chinese-remaindered and rationally reconstructed coefficient by coefficient, and checked against one more prime.

Line-system file (JSON):  {"param": "t", "vars": [x_1..x_n], "polys": [{"label": s, "terms": [[k, [e_1..e_n],
"p/q"], ...]}], "source": {...}}   (F = sum c t^k x^e).

usage (from the repository root, under swarm/sw run):
  cert_line.py support SYS SUPP [--npoints 1] [--seed 1] [--seconds 600]
  cert_line.py struct SYS SUPP STRUCT [--order nat|rev|degasc|degdesc|rand<seed>|degasc_rev|degasc_r<seed>|degasc_lex]
  cert_line.py values SYS STRUCT VALS_PREFIX --primes i0:i1 [--npts N] [--seed 1]  (files VALS_PREFIX_<P>.npz)
  cert_line.py series SYS STRUCT VALS_PREFIX --primes i0:i1 [--N 1000] [--seed 1]   (power series around a random t0:
               one dense inverse per prime, sparse recursion per coefficient; Pade reconstruction in recon)
  cert_line.py recon SYS STRUCT VALS_PREFIX CERT [--margin 12]   (uses every VALS_PREFIX_*.npz; the last one checks)
  cert_line.py verify SYS CERT [--control]
  cert_line.py gcd CERT1 CERT2 [--guards 't,16*t+6']
"""
import sys, os, json, time, random, hashlib, glob, re
from fractions import Fraction
from math import gcd, isqrt
import numpy as np
from flint import nmod_mat, nmod_poly, fmpq, fmpq_poly, fmpq_mpoly_ctx, fmpz, Ordering

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def primes_below(n, count):
    out, q = [], n - 1
    while len(out) < count:
        if fmpz(q).is_prime():
            out.append(q)
        q -= 1
    return out


PRIMES = primes_below(2 ** 31, 600)          # 31-bit primes, largest first (numpy int64 arithmetic is exact below 2^31)


def sha256_file(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def opt(argv, name, default=None, conv=str):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return conv(v)
    return default


# ----------------------------------------------------------------------------------------------- line systems
def load_system(path):
    """-> (json dict, list of dicts (k, e) -> Fraction)"""
    S = json.load(open(path))
    polys = []
    for p in S['polys']:
        d = {}
        for k, e, c in p['terms']:
            key = (int(k), tuple(int(x) for x in e))
            d[key] = d.get(key, 0) + Fraction(c)
        polys.append({key: v for key, v in d.items() if v})
    return S, polys


def load_rhs(S):
    """M55: the right-hand side of the certificate (D(t) * rhs = sum C_i F_i): a polynomial in x WITHOUT t, from the
    system file key 'rhs' ([[k, [e...], "p/q"], ...] with k = 0); default 1 (M53's Rabinowitsch form, rhs = 1)."""
    n = len(S['vars'])
    if 'rhs' not in S:
        return {(0,) * n: Fraction(1)}
    d = {}
    for k, e, c in S['rhs']:
        assert int(k) == 0, 'rhs must not depend on t'
        key = tuple(int(x) for x in e)
        d[key] = d.get(key, 0) + Fraction(c)
    d = {e: c for e, c in d.items() if c}
    assert d, 'rhs is zero'
    return d


def write_system(path, param, names, polys, labels, source, rhs=None):
    out = {'param': param, 'vars': list(names), 'source': source, 'polys': []}
    if rhs is not None:                                     # M55: membership form
        out['rhs'] = [[0, list(e), str(c)] for e, c in sorted(rhs.items()) if c]
    for lab, P in zip(labels, polys):
        terms = [[k, list(e), str(c)] for (k, e), c in sorted(P.items()) if c]
        out['polys'].append({'label': lab, 'terms': terms})
    with open(path, 'w') as f:
        json.dump(out, f, separators=(',', ':'))
    return sha256_file(path)


def _affine_power(c0, c1, a):
    q = {0: Fraction(1)}
    for _ in range(a):
        r = {}
        for k, v in q.items():
            if c0:
                r[k] = r.get(k, 0) + v * c0
            if c1:
                r[k + 1] = r.get(k + 1, 0) + v * c1
        q = r
    return q


def _pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            r[k1 + k2] = r.get(k1 + k2, 0) + v1 * v2
    return r


def poly_to_line(terms, names, line):
    """terms: dict exps (tuple over names) -> Fraction; line: {name: (c0, c1)} meaning name = c0 + c1 t; every other
    name is a jet variable.  Returns (jet names, dict (k, e) -> Fraction)."""
    jet = [n for n in names if n not in line]
    pidx = [(names.index(n), Fraction(line[n][0]), Fraction(line[n][1])) for n in line]
    jidx = [names.index(n) for n in jet]
    cache, out = {}, {}
    for exps, c in terms.items():
        poly = {0: Fraction(1)}
        for i, c0, c1 in pidx:
            a = exps[i]
            if a:
                if (i, a) not in cache:
                    cache[(i, a)] = _affine_power(c0, c1, a)
                poly = _pmul(poly, cache[(i, a)])
        e = tuple(exps[i] for i in jidx)
        for k, v in poly.items():
            if v:
                out[(k, e)] = out.get((k, e), 0) + c * v
    return jet, {k: v for k, v in out.items() if v}


# ----------------------------------------------------------------------------------------------- support (Singular)
def mod_coef(c, P):
    return c.numerator % P * pow(c.denominator, -1, P) % P


def at_point_modp(F, t0, P):
    """dict (k, e) -> Fraction  ->  dict e -> int mod P at t = t0"""
    out = {}
    for (k, e), c in F.items():
        out[e] = (out.get(e, 0) + mod_coef(c, P) * pow(t0, k, P)) % P
    return {e: v for e, v in out.items() if v}


def sing_poly(d, names):
    terms = []
    for e, c in d.items():
        mon = '*'.join('%s^%d' % (n, a) for n, a in zip(names, e) if a)
        terms.append('%d%s' % (c, ('*' + mon) if mon else ''))
    return '+'.join(terms) if terms else '0'


def support(sysfile, suppfile, npoints=1, seed=1, seconds=600):
    from singrun import run
    S, polys = load_system(sysfile)
    names = S['vars']
    P = 2147483629
    rng = random.Random(seed)
    supp = [set() for _ in polys]
    info = []
    for j in range(npoints):
        t0 = rng.randrange(1, P)
        body = ['ring r = %d, (%s), dp;' % (P, ','.join(names)), 'option(redSB);', 'ideal I =']
        body.append(',\n'.join(sing_poly(at_point_modp(F, t0, P), names) for F in polys) + ';')
        body.append('int t0 = timer; system("--ticks-per-sec", 1000); t0 = timer;')
        rp = sing_poly({e: mod_coef(c, P) for e, c in load_rhs(S).items()}, names)          # M55: rhs (default 1)
        body.append('poly RHS = %s;' % rp)
        body.append('matrix T = lift(I, ideal(RHS)); print("LIFT ms " + string(timer - t0));')
        body.append('int i; poly q; poly acc = 0; for (i = 1; i <= nrows(T); i++) { acc = acc + I[i] * T[i, 1]; }')
        body.append('print("CHECK " + string(acc - RHS + 1));')
        body.append('for (i = 1; i <= nrows(T); i++) { q = T[i, 1]; while (q != 0) { print("SUPP " + string(i) + " "'
                    ' + string(leadexp(q))); q = q - lead(q); } }')
        body.append('print("END"); quit;')
        sing = suppfile + '.%d.sing' % j
        out = suppfile + '.%d.out' % j
        open(sing, 'w').write('\n'.join(body) + '\n')
        rc, el, peak, why = run(sing, out, seconds, 2.8)
        txt = open(out).read().split('\n')
        assert 'END' in txt and 'CHECK 1' in txt, 'lift failed at t0 = %d (rc %s, %s): %s' % (t0, rc, why, txt[:5])
        n = 0
        for l in txt:
            if l.startswith('SUPP '):
                _, i, e = l.split(None, 2)
                supp[int(i) - 1].add(tuple(int(x) for x in e.split(',')))
                n += 1
        ms = [l for l in txt if l.startswith('LIFT ms')][0]
        info.append(dict(t0=t0, P=P, terms=n, singular=ms, seconds=round(el, 1), peak_gb=round(peak, 2)))
        log('support point %d: t0 = %d, %d terms, %s, %.1f s, %.2f GB' % (j, t0, n, ms, el, peak))
        os.remove(out) if os.path.getsize(out) > 1500000 else None
    sp = [sorted(s, key=lambda e: (-sum(e), [-x for x in e])) for s in supp]
    json.dump({'system_sha256': sha256_file(sysfile), 'points': info, 'support': [[list(e) for e in s] for s in sp]},
              open(suppfile, 'w'))
    log('support: %d unknowns, per cofactor %s' % (sum(len(s) for s in sp), [len(s) for s in sp]))


# ----------------------------------------------------------------------------------------------- linear structure
class Linear:
    """unknowns (i, m); rows = x-monomials; entry (row, col) = t-polynomial {k: Fraction}"""

    def __init__(self, polys, supp, order='nat', rhs=None):
        cols = [(i, tuple(m)) for i, s in enumerate(supp) for m in s]
        if order == 'rev':
            cols = cols[::-1]
        elif order == 'degasc':
            cols.sort(key=lambda c: sum(c[1]))
        elif order == 'degdesc':
            cols.sort(key=lambda c: -sum(c[1]))
        elif order.startswith('rand'):
            random.Random(int(order[4:])).shuffle(cols)
        elif order == 'degasc_rev':                       # degree ascending, ties in reversed natural order
            cols = sorted(cols[::-1], key=lambda c: sum(c[1]))
        elif order.startswith('degasc_r'):                # degree ascending, ties in a random order (seed)
            random.Random(int(order[8:])).shuffle(cols)
            cols.sort(key=lambda c: sum(c[1]))
        elif order == 'degasc_lex':                       # degree ascending, then reversed exponent vector
            cols.sort(key=lambda c: (sum(c[1]), [-x for x in c[1][::-1]], -c[0]))
        elif order != 'nat':
            raise ValueError(order)
        self.cols = cols
        byx = []
        for F in polys:
            d = {}
            for (k, e), c in F.items():
                d.setdefault(e, {})[k] = c
            byx.append(d)
        rowidx = {}
        entries = []                               # (row, col, {k: c})
        for c, (i, m) in enumerate(cols):
            for e, tp in byx[i].items():
                mu = tuple(a + b for a, b in zip(m, e))
                if mu not in rowidx:
                    rowidx[mu] = len(rowidx)
                entries.append((rowidx[mu], c, tp))
        self.rowidx = rowidx
        self.rows = list(rowidx)
        self.entries = entries
        n = len(cols[0][1]) if cols else 0
        if rhs is None:
            rhs = {(0,) * n: Fraction(1)}
        assert all(e in rowidx for e in rhs), 'a monomial of the rhs is not reachable from the support'
        self.rhs = {rowidx[e]: c for e, c in rhs.items()}           # M55: row -> coefficient
        self.one = rowidx[next(iter(rhs))] if len(rhs) == 1 else None
        self.kmax = max(max(tp) for _, _, tp in entries)

    def dense_modp(self, t, P, rows=None, cols=None):
        """dense matrix mod P at t (Python ints), restricted to rows / cols (lists of indices)"""
        ri = {r: a for a, r in enumerate(rows if rows is not None else range(len(self.rows)))}
        ci = {c: a for a, c in enumerate(cols if cols is not None else range(len(self.cols)))}
        A = [[0] * len(ci) for _ in ri]
        tp_cache = {}
        for r, c, tp in self.entries:
            if r in ri and c in ci:
                v = 0
                for k, q in tp.items():
                    v += mod_coef(q, P) * pow(t, k, P)
                A[ri[r]][ci[c]] = (A[ri[r]][ci[c]] + v) % P
        return A


def struct(sysfile, suppfile, structfile, order='nat', seed=1):
    S, polys = load_system(sysfile)
    sp = json.load(open(suppfile))
    assert sp['system_sha256'] == sha256_file(sysfile), 'support was computed for another system file'
    L = Linear(polys, sp['support'], order, load_rhs(S))
    P = PRIMES[0]
    ts = random.Random(1000 + seed).randrange(1, P)
    A = L.dense_modp(ts, P)
    nr, nc = len(A), len(L.cols)
    M = nmod_mat([row + [mod_coef(L.rhs[k], P) if k in L.rhs else 0] for k, row in enumerate(A)], P)
    R, rk = M.rref()
    piv, r = [], 0
    for c in range(nc + 1):
        if r < rk and int(R[r, c]) != 0:
            piv.append(c)
            r += 1
    assert nc not in piv, 'inconsistent at t* (support too small)'
    At = nmod_mat([[A[k][c] for k in range(nr)] for c in piv], P)
    Rt, rk2 = At.rref()
    prow, r = [], 0
    for k in range(nr):
        if r < rk2 and int(Rt[r, k]) != 0:
            prow.append(k)
            r += 1
    assert rk2 == len(piv) == len(prow)
    out = dict(system_sha256=sha256_file(sysfile), support_sha256=sha256_file(suppfile), order=order, tstar=ts, P=P,
               ncols=nc, nrows=nr, rank=rk, pivots=piv, pivot_rows=prow,
               pivot_unknowns=[[L.cols[c][0], list(L.cols[c][1])] for c in piv],
               pivot_monomials=[list(L.rows[k]) for k in prow])
    json.dump(out, open(structfile, 'w'))
    log('struct: order %s, %d unknowns, %d equations, rank %d, square system %d x %d, t-degree of entries <= %d' % (
        order, nc, nr, rk, len(piv), len(prow), L.kmax))


def load_struct(sysfile, structfile):
    S, polys = load_system(sysfile)
    st = json.load(open(structfile))
    assert st['system_sha256'] == sha256_file(sysfile)
    # rebuild the square system from the recorded unknowns and monomials (independent of the support file)
    supp = [[] for _ in polys]
    for i, m in st['pivot_unknowns']:
        supp[i].append(tuple(m))
    piv_unk = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
    byx = []
    for F in polys:
        d = {}
        for (k, e), c in F.items():
            d.setdefault(e, {})[k] = c
        byx.append(d)
    rowpos = {tuple(m): a for a, m in enumerate(st['pivot_monomials'])}
    n = len(piv_unk)
    rhs = {}
    for e, c in load_rhs(S).items():                           # M55: rhs restricted to the pivot monomials
        if e in rowpos:
            rhs[rowpos[e]] = c
    assert rhs, 'no monomial of the rhs among the pivot monomials'
    one = rhs
    ent = []
    for c, (i, m) in enumerate(piv_unk):
        for e, tp in byx[i].items():
            mu = tuple(a + b for a, b in zip(m, e))
            if mu in rowpos:
                ent.append((rowpos[mu], c, tp))
    return S, polys, st, piv_unk, ent, one, n


# ----------------------------------------------------------------------------------------------- modular values
def eval_entries(ent, P, pts):
    """values of all entries at all points: array (npts, nent), exact int64 arithmetic mod P < 2^31"""
    kmax = max(max(tp) for _, _, tp in ent)
    pts = np.array(pts, dtype=np.int64)
    TP = np.ones((len(pts), kmax + 1), dtype=np.int64)
    for k in range(1, kmax + 1):
        TP[:, k] = TP[:, k - 1] * pts % P
    C = np.zeros((kmax + 1, len(ent)), dtype=np.int64)
    for j, (_, _, tp) in enumerate(ent):
        for k, q in tp.items():
            C[k, j] = mod_coef(q, P)
    lo, hi = C & 0xFFFF, C >> 16                        # < 2^16, < 2^15: products < 2^47, sums of <= 2^15 terms OK
    assert kmax + 1 < 2 ** 15
    V = (TP @ hi) % P
    V = (V * 65536 + (TP @ lo) % P) % P
    return V


def values(sysfile, structfile, prefix, i0, i1, npts=None, seed=1):
    S, polys, st, piv_unk, ent, one, n = load_struct(sysfile, structfile)
    if npts is None:
        npts = 600
    rows = np.array([r for r, _, _ in ent])
    cols = np.array([c for _, c, _ in ent])
    for pi in range(i0, i1):
        P = PRIMES[pi]
        fn = '%s_%d.npz' % (prefix, P)
        if os.path.exists(fn):
            continue
        rng = random.Random(seed * 100003 + pi)
        pts = rng.sample(range(1, P), npts + 20)
        V = eval_entries(ent, P, pts)
        good_t, sols = [], []
        b = nmod_mat([[mod_coef(one[k], P) if k in one else 0] for k in range(n)], P)
        for a, t in enumerate(pts):
            if len(good_t) == npts:
                break
            A = np.zeros((n, n), dtype=np.int64)
            np.add.at(A, (rows, cols), V[a])
            A %= P
            M = nmod_mat(A.tolist(), P)
            try:
                x = M.solve(b)
            except ZeroDivisionError:
                continue
            good_t.append(t)
            sols.append([int(x[j, 0]) for j in range(n)])
        assert len(good_t) == npts, 'too many singular points'
        np.savez_compressed(fn, P=P, pts=np.array(good_t, dtype=np.int64), vals=np.array(sols, dtype=np.int64))
        log('values: prime %d (%d), %d points' % (pi, P, npts))


def _split_dot(Mhi, Mlo, v, P):
    """(M @ v) mod P for M = Mhi * 2^16 + Mlo (dense int64 arrays or scipy sparse), v int64 < P < 2^31"""
    return ((Mhi @ v) % P * 65536 + (Mlo @ v)) % P


def series(sysfile, structfile, prefix, i0, i1, N, seed=1):
    """Power series of the canonical solution around a random t0 mod P: A(t0 + s) x(s) = e, x(s) = sum_j x_j s^j,
    j < N.  One dense inverse of A(t0) per prime, then x_j = A(t0)^-1 (- sum_k B_k x_{j-k}) with the sparse B_k."""
    from math import comb
    import scipy.sparse as sp
    S, polys, st, piv_unk, ent, one, n = load_struct(sysfile, structfile)
    rows = np.array([r for r, _, _ in ent])
    cols = np.array([c for _, c, _ in ent])
    kmax = max(max(tp) for _, _, tp in ent)
    for pi in range(i0, i1):
        P = PRIMES[pi]
        fn = '%s_%d.npz' % (prefix, P)
        if os.path.exists(fn):
            continue
        rng = random.Random(seed * 100003 + pi)
        C = np.zeros((kmax + 1, len(ent)), dtype=np.int64)
        for a, (_, _, tp) in enumerate(ent):
            for k, q in tp.items():
                C[k, a] = mod_coef(q, P)
        while True:
            t0 = rng.randrange(1, P)
            # B_j = sum_{k >= j} binom(k, j) t0^(k - j) C_k   (int64: factors < 2^31, reduced after every product)
            B = []
            for j in range(kmax + 1):
                acc = np.zeros(len(ent), dtype=np.int64)
                for k in range(j, kmax + 1):
                    acc = (acc + C[k] * (comb(k, j) * pow(t0, k - j, P) % P) % P) % P
                B.append(acc)
            A0 = nmod_mat(n, n, P)                         # M55: lean (no dense Python lists): set the non-zeros only
            acc0 = {}
            for r_, c_, v_ in zip(rows.tolist(), cols.tolist(), B[0].tolist()):
                acc0[(r_, c_)] = (acc0.get((r_, c_), 0) + v_) % P
            for (r_, c_), v_ in acc0.items():
                if v_:
                    A0[r_, c_] = v_
            del acc0
            try:
                Ai = A0.inv()
                break
            except ZeroDivisionError:
                log('A(t0) singular mod %d, another t0' % P)
        del A0
        Ahi = np.empty((n, n), dtype=np.int64)            # M55: row-by-row extraction of the dense inverse
        Alo = np.empty((n, n), dtype=np.int64)
        for i_ in range(n):
            row_ = np.array([int(Ai[i_, j_]) for j_ in range(n)], dtype=np.int64)
            Ahi[i_], Alo[i_] = row_ >> 16, row_ & 0xFFFF
        del Ai
        # sparse [B_1 | B_2 | ... | B_kmax]  (n x n*kmax), duplicates summed then reduced
        if kmax == 0:                                  # M55: a point system (no t): the solution is constant
            X = np.zeros((N, n), dtype=np.int64)
            e = np.zeros(n, dtype=np.int64)
            for k, c in one.items():
                e[k] = mod_coef(c, P)
            X[0] = _split_dot(Ahi, Alo, e, P)
            np.savez_compressed(fn, P=P, t0=t0, ser=X)
            log('series: prime %d (%d), point system, n = %d' % (pi, P, n))
            continue
        rr = np.concatenate([rows] * kmax)
        cc = np.concatenate([cols + n * (j - 1) for j in range(1, kmax + 1)])
        vv = np.concatenate(B[1:])
        Bc = sp.coo_matrix((vv, (rr, cc)), shape=(n, n * kmax)).tocsr()
        Bc.sum_duplicates()
        Bc.data %= P
        Bhi, Blo = Bc.copy(), Bc.copy()
        Bhi.data, Blo.data = Bc.data >> 16, Bc.data & 0xFFFF
        X = np.zeros((N + kmax, n), dtype=np.int64)            # X[kmax + j] = x_j; rows 0..kmax-1 are zero padding
        e = np.zeros(n, dtype=np.int64)
        for k, c in one.items():
            e[k] = mod_coef(c, P)
        X[kmax] = _split_dot(Ahi, Alo, e, P)
        for j in range(1, N):
            stack = X[j:j + kmax][::-1].reshape(-1)              # x_{j-1}, x_{j-2}, ..., x_{j-kmax}
            rhs = _split_dot(Bhi, Blo, stack, P)
            X[kmax + j] = _split_dot(Ahi, Alo, (P - rhs) % P, P)
        np.savez_compressed(fn, P=P, t0=t0, ser=X[kmax:])
        log('series: prime %d (%d), t0 = %d, %d coefficients, n = %d, nnz(B) = %d' % (pi, P, t0, N, n, Bc.nnz))


# ----------------------------------------------------------------------------------------------- reconstruction
def vander_inv(pts, P):
    N = len(pts)
    V = np.ones((N, N), dtype=np.int64)
    p = np.array(pts, dtype=np.int64)
    for k in range(1, N):
        V[:, k] = V[:, k - 1] * p % P
    return nmod_mat(V.tolist(), P).inv()


def matmul_modp(Mi, Y, P):
    """nmod_mat (N x N) times int64 array (N x m) -> int64 array (N x m)"""
    R = Mi * nmod_mat(Y.tolist(), P)
    return np.array(R.tolist(), dtype=object).astype(np.int64)


def ratrec_poly(f, m, P, dden):
    """f, m nmod_poly; returns (num, den) with deg den <= dden, num = den * f mod m, by extended Euclid"""
    r0, r1 = m, f
    s0, s1 = nmod_poly([0], P), nmod_poly([1], P)
    while r1.degree() >= m.degree() - dden:
        q, rr = divmod(r0, r1)
        r0, r1 = r1, rr
        s0, s1 = s1, s0 - q * s1
    return r1, s1


def per_prime_series(Z, margin):
    P, t0, X = int(Z['P']), int(Z['t0']), Z['ser'].astype(np.int64)
    N, n = X.shape
    w = np.array([random.Random(5).randrange(1, P) for _ in range(n)], dtype=object)
    y = (X.astype(object) @ w) % P
    f = nmod_poly([int(c) for c in y], P)
    m = nmod_poly([0] * N + [1], P)                                    # s^N
    num, den = ratrec_poly(f, m, P, (N - margin) // 2)
    assert den.degree() >= 0 and num.degree() + den.degree() + margin <= N, \
        'reconstruction not certain: deg num %d, deg den %d, N %d' % (num.degree(), den.degree(), N)
    shift = nmod_poly([(-t0) % P, 1], P)                               # s = t - t0
    Dt = den.compose(shift)
    lc = pow(int(Dt.coeffs()[-1]), -1, P)
    Dt = Dt * lc
    cols, top = [], 0
    for j in range(n):
        xs = nmod_poly([int(c) for c in X[:, j]], P)
        Ns = xs.mul_low(den, N)
        d = Ns.degree()
        assert d + margin <= N, 'numerator %d not of low degree: %d, N %d' % (j, d, N)
        Nt = Ns.compose(shift) * lc
        c = [int(v) for v in Nt.coeffs()]
        top = max(top, len(c) - 1)
        cols.append(c)
    Cm = np.zeros((top + 1, n), dtype=np.int64)
    for j, c in enumerate(cols):
        Cm[:len(c), j] = c
    return P, [int(c) for c in Dt.coeffs()], Cm, (num.degree(), den.degree())


def per_prime(fn, margin):
    Z = np.load(fn)
    if 'ser' in Z:
        return per_prime_series(Z, margin)
    P, pts, vals = int(Z['P']), [int(x) for x in Z['pts']], Z['vals'].astype(np.int64)
    N = len(pts)
    Vi = vander_inv(pts, P)
    w = np.array([random.Random(5).randrange(1, P) for _ in range(vals.shape[1])], dtype=object)
    y = (vals.astype(object) @ w) % P
    fco = matmul_modp(Vi, np.array(y, dtype=np.int64).reshape(-1, 1), P)[:, 0]
    f = nmod_poly([int(c) for c in fco], P)
    X = nmod_poly([0, 1], P)
    m = nmod_poly([1], P)
    for t in pts:
        m = m * (X - t)
    # try den degree up to (N - margin)/2 ... use the balanced bound, then check the numerator degree
    num, den = ratrec_poly(f, m, P, (N - margin) // 2)
    assert den.degree() >= 0 and num.degree() + den.degree() + margin <= N, \
        'reconstruction not certain: deg num %d, deg den %d, N %d' % (num.degree(), den.degree(), N)
    lc = int(den.coeffs()[-1])
    den = den * pow(lc, -1, P)
    dv = np.array([int(den(t)) for t in pts], dtype=object)
    Nv = (vals.astype(object) * dv[:, None]) % P
    C = matmul_modp(Vi, np.array(Nv, dtype=np.int64), P)               # N x n coefficients of the numerators
    top = int(np.nonzero(C.any(axis=1))[0].max()) if C.any() else 0
    assert top + margin <= N, 'numerators not polynomial of low degree: top %d, N %d' % (top, N)
    return P, [int(c) for c in den.coeffs()], C[:top + 1], (num.degree(), den.degree())


def ratrec_int(r, M):
    bound = isqrt(M // 2)
    r0, r1, s0, s1 = M, r % M, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    return (r1, s1) if gcd(r1, s1) == 1 else None


def recon(sysfile, structfile, prefix, certfile, margin=12):
    S, polys, st, piv_unk, ent, one, n = load_struct(sysfile, structfile)
    files = sorted(glob.glob(prefix + '_*.npz'), key=lambda f: PRIMES.index(int(f.rsplit('_', 1)[1][:-4])))
    assert len(files) >= 2
    res = []
    for fn in files:
        res.append(per_prime(fn, margin))
        P, den, C, (dn, dd) = res[-1]
    degs = [len(r[1]) - 1 for r in res]
    dD = max(degs)
    bad = [r[0] for r in res if len(r[1]) - 1 != dD]
    res = [r for r in res if len(r[1]) - 1 == dD]
    log('per prime: deg D = %d (primes with another degree, dropped: %s); numerator degrees <= %d' % (
        dD, bad, max(r[2].shape[0] - 1 for r in res)))
    dN = max(r[2].shape[0] - 1 for r in res)
    nzcol = np.zeros(n, dtype=bool)
    for r in res:
        nzcol[:r[2].shape[1]] |= r[2].any(axis=0)
    cols = np.nonzero(nzcol)[0]
    # coefficient vectors per prime: D (dD + 1 values, monic) then numerators of the non-zero columns
    def vec(r):
        Dc = list(r[1])
        Cm = np.zeros((dN + 1, n), dtype=np.int64)
        Cm[:r[2].shape[0]] = r[2]
        return Dc + [int(x) for x in Cm[:, cols].T.reshape(-1)]
    vecs = [vec(r) for r in res]
    primes = [r[0] for r in res]
    use, chk = primes[:-1], primes[-1]
    M = 1
    xs = [0] * len(vecs[0])
    for P, v in zip(use, vecs[:-1]):
        inv = pow(M, -1, P)
        xs = [x + M * ((vi - x) * inv % P) for x, vi in zip(xs, v)]
        M *= P
    out, fail, hb = [], 0, 0
    for x, vl in zip(xs, vecs[-1]):
        q = ratrec_int(x, M)
        if q is None or q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - vl) % chk != 0:
            fail += 1
            out.append(None)
            continue
        hb = max(hb, abs(q[0]).bit_length() + q[1].bit_length())
        out.append(q)
    log('CRT over %d primes (%d bits), checked at %d: %d coefficients, %d failed, max bits(num)+bits(den) = %d' % (
        len(use), M.bit_length(), chk, len(out), fail, hb))
    if fail:
        print('RESULT: MORE PRIMES NEEDED (%d of %d coefficients not reconstructed)' % (fail, len(out)))
        return False
    Dq = ['%d/%d' % q for q in out[:dD + 1]]
    rest = out[dD + 1:]
    cof = []
    for a, c in enumerate(cols):
        coeffs = rest[a * (dN + 1):(a + 1) * (dN + 1)]
        i, m = piv_unk[c]
        tp = [[k, '%d/%d' % q] for k, q in enumerate(coeffs) if q[0] != 0]
        if tp:
            cof.append([i, list(m), tp])
    cert = dict(system_sha256=st['system_sha256'], struct_order=st['order'], param=S['param'], vars=S['vars'],
                labels=[p['label'] for p in S['polys']], D=Dq, cofactors=cof, primes=primes, stats=dict(deg_D=dD, deg_num_max=dN, nonzero_unknowns=len(cof),
                coefficients=len(out), max_bits=hb, modulus_bits=M.bit_length()))
    cert['content_sha256'] = content_hash(cert)
    with open(certfile, 'w') as f:
        json.dump(cert, f, separators=(',', ':'))
    log('RESULT: certificate written: %s (%d bytes, content sha256 %s)' % (certfile, os.path.getsize(certfile),
                                                                          cert['content_sha256']))
    return True


def content_hash(cert):
    """sha256 of the mathematical content (D and the cofactors), independent of the primes used"""
    return hashlib.sha256(json.dumps([cert['D'], cert['cofactors']], separators=(',', ':')).encode()).hexdigest()


# ----------------------------------------------------------------------------------------------- exact verification
def to_mpoly(ctx, F, nvar):
    return ctx.from_dict({(k,) + tuple(e): fmpq(c.numerator, c.denominator) for (k, e), c in F.items()})


def load_json(path):
    if path.endswith('.xz'):
        import lzma
        return json.loads(lzma.open(path).read())
    return json.load(open(path))


def load_cert(certfile):
    C = load_json(certfile)
    Dq = [Fraction(x) for x in C['D']]
    cof = [(int(i), tuple(m), {int(k): Fraction(c) for k, c in tp}) for i, m, tp in C['cofactors']]
    return C, Dq, cof


def verify(sysfile, certfile, control=False):
    S, polys = load_system(sysfile)
    C, Dq, cof = load_cert(certfile)
    assert C['system_sha256'] == sha256_file(sysfile), 'certificate is for another system file'
    assert any(c != 0 for c in Dq) and Dq[-1] == 1, 'D is zero or not monic'          # M55 (M53 referee, Error 7)
    names = [S['param']] + S['vars']
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    nv = len(S['vars'])

    def check(cof):
        byi = {}
        for i, m, tp in cof:
            d = byi.setdefault(i, {})
            for k, c in tp.items():
                d[(k,) + m] = fmpq(c.numerator, c.denominator)
        tot = ctx.from_dict({})
        for i, d in sorted(byi.items()):
            tot = tot + ctx.from_dict(d) * to_mpoly(ctx, polys[i], nv)
        Dpoly = ctx.from_dict({(k,) + (0,) * nv: fmpq(c.numerator, c.denominator) for k, c in enumerate(Dq) if c})
        R = ctx.from_dict({(0,) + e: fmpq(c.numerator, c.denominator) for e, c in load_rhs(S).items()})   # M55
        return tot - Dpoly * R
    log('verify: %d cofactor entries in %d cofactors, deg D = %d, content sha256 %s' % (
        len(cof), len(set(i for i, _, _ in cof)), len(Dq) - 1, content_hash(C)))
    diff = check(cof)
    ok = diff.is_zero()
    log('RESULT: %s: D(t) * rhs = sum C_i F_i exactly in Q[%s] (rhs %s)%s' % ('IDENTITY VERIFIED' if ok else 'FAILED', ','.join(names), sorted(load_rhs(S).items()),
                                                              '' if ok else ' (%d terms differ)' % len(diff)))
    if control:
        j = max(range(len(cof)), key=lambda a: len(cof[a][2]))
        i, m, tp = cof[j]
        k = max(tp)
        tp2 = dict(tp)
        tp2[k] = tp2[k] + Fraction(1, 7)
        bad = list(cof)
        bad[j] = (i, m, tp2)
        d2 = check(bad)
        log('negative control (cofactor %d, monomial %s, t^%d coefficient + 1/7): %s' % (
            i, m, k, 'detected' if not d2.is_zero() else 'NOT DETECTED'))
    return ok


def gcd_report(certs, guards):
    Ds = []
    for cf in certs:
        C, Dq, _ = load_cert(cf)
        den = 1
        for c in Dq:
            den = den * c.denominator // gcd(den, c.denominator)
        Ds.append(fmpq_poly([int(c * den) for c in Dq]))
    G = Ds[0]
    for D in Ds[1:]:
        G = G.gcd(D)
    log('degrees of D: %s' % [D.degree() for D in Ds])
    c, fac = G.factor()
    log('gcd: degree %d, factors %s' % (G.degree(), [(str(f), e) for f, e in fac]))
    gs = []
    for g in guards:
        gq = fmpq_poly([fmpq(Fraction(x).numerator, Fraction(x).denominator) for x in g]) if isinstance(g, list) else g
        gs.append(gq)
    rest = G
    for g in gs:
        while rest.degree() > 0:
            q, r = divmod(rest, g)
            if not r.is_zero():
                break
            rest = q
    ok = rest.degree() == 0
    log('RESULT: gcd %s a product of the guards %s' % ('IS' if ok else 'is NOT', [str(g) for g in gs]))
    # M55: the factorisations of the D (information only; slow for degree ~1000) after the result line
    for cf, D in zip(certs, Ds):
        c, fac = D.factor()
        log('%s: deg D = %d, factors (degree, multiplicity): %s' % (
            os.path.basename(cf), D.degree(), sorted([(f.degree(), e) for f, e in fac], key=lambda x: -x[0] * x[1])))
        for f, e in fac:
            if f.degree() <= 2:
                log('    low-degree factor %s ^ %d' % (f, e))
    return ok


# ----------------------------------------------------------------------------------------------- CLI
def main():
    argv = sys.argv[1:]
    cmd = argv.pop(0)
    if cmd == 'support':
        npoints = opt(argv, '--npoints', 1, int)
        seed = opt(argv, '--seed', 1, int)
        seconds = opt(argv, '--seconds', 600, float)
        support(argv[0], argv[1], npoints, seed, seconds)
    elif cmd == 'struct':
        order = opt(argv, '--order', 'nat')
        seed = opt(argv, '--seed', 1, int)
        struct(argv[0], argv[1], argv[2], order, seed)
    elif cmd == 'values':
        pr = opt(argv, '--primes', '0:2')
        npts = opt(argv, '--npts', None, int)
        seed = opt(argv, '--seed', 1, int)
        i0, i1 = (int(x) for x in pr.split(':'))
        values(argv[0], argv[1], argv[2], i0, i1, npts, seed)
    elif cmd == 'series':
        pr = opt(argv, '--primes', '0:2')
        N = opt(argv, '--N', 1000, int)
        seed = opt(argv, '--seed', 1, int)
        i0, i1 = (int(x) for x in pr.split(':'))
        series(argv[0], argv[1], argv[2], i0, i1, N, seed)
    elif cmd == 'recon':
        margin = opt(argv, '--margin', 12, int)
        ok = recon(argv[0], argv[1], argv[2], argv[3], margin)
        sys.exit(0 if ok else 3)
    elif cmd == 'verify':
        ok = verify(argv[0], argv[1], '--control' in argv)
        sys.exit(0 if ok else 1)
    elif cmd == 'gcd':
        gs = opt(argv, '--guards', '')
        guards = []
        for g in [x for x in gs.split(';') if x]:
            guards.append([Fraction(c) for c in g.split(',')])          # coefficients from degree 0 up
        ok = gcd_report(argv, guards)
        sys.exit(0 if ok else 1)
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
