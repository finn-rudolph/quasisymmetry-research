"""M70 item 2 (a route without F4): the branch of E_T through a known F_p-point, by Newton lifting in F_p[[t]],
t = h - h0, and an algebraic relation Q(h, l) = 0 for l = g + c s found by linear algebra (evaluations only).

Square system in X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0, w1, w2, w3, g, s) with h = h0 + t: EC9 (5 equations;
evencore_q.py) and the kernel equations N [w; v] = 0 (6; the composed odd core, v = (-2 e3_3, 2 e3_3 + g s)).
Start: an F_p-rational E_T jet over (h0, g0, s0) (the even core solved at the slice; w from N[:, :4] w = -N v).
If the Jacobian in X is invertible there, the branch is smooth and transversal to the planes h = const, and
Newton's iteration doubles the t-adic precision at each step (exact over F_p).
Relation: the smallest (Dh, Dl) on a list for which the series (h0 + t)^a l(t)^b (a <= Dh, b <= Dl) are linearly
dependent mod t^K (K > (Dh + 1)(Dl + 1) + margin); then Dl is the degree of the branch's curve over the h-line, i.e.
the number of its points on a plane h = c (if l separates them), and Q its equation.
usage: et_newton.py p h0,g0,s0 K [c] [--Dmax D]
"""
import sys, os, time, pickle, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, ROOT)
from flint import nmod_poly, nmod_mat, nmod_mpoly_ctx, Ordering, fmpz_mpoly_ctx
import m40_point as mp

TMP = os.environ.get('M70_TMP', '/tmp')
JET = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
XN = JET + ['w0', 'w1', 'w2', 'w3', 'g', 's']


class Series:
    """polynomial data f(jet, h, g, s) (dict over the exponents in JET + (h, g, s)) evaluated at truncated series"""
    def __init__(self, polys, p):
        self.p = p
        self.polys = []
        for d in polys:
            groups = {}
            for m, c in d.items():
                c = int(c) % p
                if c:
                    groups.setdefault(m[:5], []).append((m[5:], c))
            self.polys.append(groups)

    def evaluate(self, X, K):
        """X: dict name -> nmod_poly (series in t) for JET, 'h', 'g', 's'; returns the list of values mod t^K"""
        p = self.p
        pw = {}

        def power(n, e):
            key = (n, e)
            if key not in pw:
                if e == 0:
                    pw[key] = nmod_poly([1], p)
                elif e == 1:
                    pw[key] = X[n]
                else:
                    pw[key] = power(n, e // 2).mul_low(power(n, e - e // 2), K)
            return pw[key]
        par = {}

        def parmon(a, b, c):
            key = (a, b, c)
            if key not in par:
                par[key] = power('h', a).mul_low(power('g', b), K).mul_low(power('s', c), K)
            return par[key]
        jm = {}

        def jetmon(m):
            if m not in jm:
                acc = nmod_poly([1], p)
                for n, e in zip(JET, m):
                    if e:
                        acc = acc.mul_low(power(n, e), K)
                jm[m] = acc
            return jm[m]
        out = []
        for groups in self.polys:
            tot = nmod_poly([], p)
            for m, lst in groups.items():
                cf = nmod_poly([], p)
                for (a, b, c), co in lst:
                    cf += co * parmon(a, b, c)
                tot += cf.mul_low(jetmon(m), K) if any(m) else cf
            out.append(tot)
        return out


def inv_series(f, k, p):
    """1/f mod t^k for f with a unit constant term (Newton iteration)"""
    g = nmod_poly([pow(int(f[0]), -1, p)], p)
    n = 1
    two = nmod_poly([2], p)
    while n < k:
        n = min(2 * n, k)
        g = g.mul_low(two - f.mul_low(g, n), n)
    return g


def build(p):
    E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
    NC = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
    names = E['names']
    idx = [names.index(n) for n in JET + ['ph', 'pg', 'ps']]
    ctx = fmpz_mpoly_ctx.get(tuple(JET + ['h', 'g', 's']), Ordering.degrevlex)

    def conv(d):
        return ctx.from_dict({tuple(m[i] for i in idx): int(c) for m, c in d.items()})
    ec = [conv(d) for d in E['core']]
    N = [[conv(d) for d in r] for r in NC['N']]
    return ctx, ec, N


def selftest(p, D0, K, seed=1):
    """control for the relation finder: a random curve P(h, l) = 0 of total degree D0 over F_p, a smooth point with
    dP/dl != 0, its branch l(t) by Newton in F_p[[t]]; the finder must return total degree D0."""
    import random
    rng = random.Random(seed)
    while True:
        h0 = rng.randrange(p); l0 = rng.randrange(p)
        coef = {(a, b): rng.randrange(p) for a in range(D0 + 1) for b in range(D0 + 1 - a)}
        # force P(h0, l0) = 0 by adjusting the constant term
        val = sum(c * pow(h0, a, p) * pow(l0, b, p) for (a, b), c in coef.items()) % p
        coef[(0, 0)] = (coef[(0, 0)] - val) % p
        dl = sum(c * b * pow(h0, a, p) * pow(l0, b - 1, p) for (a, b), c in coef.items() if b) % p
        if dl:
            break
    hser = nmod_poly([h0, 1], p)
    l = nmod_poly([l0], p)
    k = 1
    while k < K:
        k = min(2 * k, K)
        hp = [nmod_poly([1], p)]; lp = [nmod_poly([1], p)]
        for _ in range(D0):
            hp.append(hp[-1].mul_low(hser, k)); lp.append(lp[-1].mul_low(l, k))
        F = nmod_poly([], p); Fl = nmod_poly([], p)
        for (a, b), c in coef.items():
            F += c * hp[a].mul_low(lp[b], k)
            if b:
                Fl += (c * b % p) * hp[a].mul_low(lp[b - 1], k)
        l = l - F.mul_low(inv_series(Fl, k, p), k)
        l = nmod_poly(l.coeffs()[:k], p)
    return h0, l


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('P0'); ap.add_argument('K', type=int)
    ap.add_argument('c', type=int, nargs='?', default=7); ap.add_argument('--Dmax', type=int, default=0)
    ap.add_argument('--Dstep', type=int, default=1); ap.add_argument('--Dmin', type=int, default=1)
    ap.add_argument('--total', action='store_true', help='relations of total degree <= D (else bidegree (D, D))')
    ap.add_argument('--selftest', type=int, default=0, help='control: a random curve of this total degree')
    a = ap.parse_args()
    p, K, cl = a.p, a.K, a.c
    if a.selftest:
        t0 = time.time()
        h0, l = selftest(p, a.selftest, K)
        hser = nmod_poly([h0, 1], p)
        hp = [nmod_poly([1], p)]; lp = [nmod_poly([1], p)]
        for _ in range(a.selftest + 2):
            hp.append(hp[-1].mul_low(hser, K)); lp.append(lp[-1].mul_low(l, K))
        for D in (a.selftest - 1, a.selftest):
            cols = []
            for aa in range(D + 1):
                for bb in range(D + 1 - aa):
                    c = hp[aa].mul_low(lp[bb], K).coeffs()
                    cols.append([int(x) for x in c] + [0] * (K - len(c)))
            n = len(cols)
            Mt = nmod_mat([[cols[j][i] for j in range(n)] for i in range(K)], p)
            print('selftest (random curve of total degree %d mod %d): total degree %d -> nullity %d (%.1fs)' % (
                a.selftest, p, D, n - Mt.rank(), time.time() - t0), flush=True)
        return
    h0, g0, s0 = [int(x) % p for x in a.P0.split(',')]
    t0 = time.time()
    ctx, ec, N = build(p)
    V = list(ctx.names())
    # even core at the slice; the F_p-rational E_T jet
    cs = nmod_mpoly_ctx.get(tuple(JET), p, Ordering.degrevlex)

    def at_slice(f):
        d = {}
        for m, c in f.to_dict().items():
            v = int(c) * pow(h0, m[5], p) * pow(g0, m[6], p) * pow(s0, m[7], p) % p
            if v:
                d[m[:5]] = (d.get(m[:5], 0) + v) % p
        return cs.from_dict({k: v for k, v in d.items() if v})
    st, orbits = mp.solve_points([at_slice(f) for f in ec], JET, p, os.path.join(TMP, 'etn_%d.ms' % os.getpid()), threads=1)
    start = None
    for ob in orbits:
        if ob.deg != 1:
            continue
        y = {n: int(str(ob.coords[n])) for n in JET}
        Nv = [[0] * 6 for _ in range(6)]
        for i in range(6):
            for j in range(6):
                f = N[i][j]
                tot = 0
                for m, c in f.to_dict().items():
                    v = int(c)
                    for n, e in zip(JET, m[:5]):
                        v = v * pow(y[n], e, p)
                    v = v * pow(h0, m[5], p) * pow(g0, m[6], p) * pow(s0, m[7], p)
                    tot += v
                Nv[i][j] = tot % p
        vP = (-2 * y['e3_3']) % p; vu = (2 * y['e3_3'] + g0 * s0) % p
        A = nmod_mat([[Nv[i][j] for j in range(4)] for i in range(6)], p)
        rhs = [(-(vP * Nv[i][4] + vu * Nv[i][5])) % p for i in range(6)]
        Ab = nmod_mat([[Nv[i][j] for j in range(4)] + [rhs[i]] for i in range(6)], p)
        if A.rank() == 4 and Ab.rank() == 4:
            # solve A w = rhs (least squares not needed: consistent)
            R, rk = Ab.rref()
            w = [0] * 4
            for r in range(4):
                lead = next(j for j in range(5) if int(R[r, j]))
                w[lead] = int(R[r, 4])
            start = dict(y, w0=w[0], w1=w[1], w2=w[2], w3=w[3], g=g0, s=s0)
            break
    if start is None:
        print('no F_p-rational E_T jet with rank C\' = 4 at this slice'); return
    print('start: E_T jet %s (%.1fs)' % (start, time.time() - t0), flush=True)
    # equations F(X; h): EC9 and the kernel rows; derivative data
    G = dict(zip(V, ctx.gens()))
    vPp = -2 * G['e3_3']; vup = 2 * G['e3_3'] + G['g'] * G['s']
    # kernel rows as polynomials in (jet, h, g, s) times w: keep the structure
    rows_v = [vPp * N[i][4] + vup * N[i][5] for i in range(6)]
    polys = [f.to_dict() for f in ec]
    # all polynomial data needed: ec, its derivatives in JET+g+s; N[i][j] (j<4) and their derivatives; rows_v and derivs
    dv = JET + ['g', 's']
    data = []
    labels = []
    for k, f in enumerate(ec):
        data.append(f); labels.append(('ec', k, None))
        for n in dv:
            data.append(f.derivative(V.index(n))); labels.append(('ec', k, n))
    for i in range(6):
        for j in range(4):
            data.append(N[i][j]); labels.append(('N', i, j, None))
            for n in dv:
                data.append(N[i][j].derivative(V.index(n))); labels.append(('N', i, j, n))
        data.append(rows_v[i]); labels.append(('rv', i, None))
        for n in dv:
            data.append(rows_v[i].derivative(V.index(n))); labels.append(('rv', i, n))
    S = Series([f.to_dict() for f in data], p)
    lab_ix = {l: k for k, l in enumerate(labels)}
    print('series evaluator: %d polynomials (%d terms) (%.1fs)' % (len(data), sum(len(f) for f in data), time.time() - t0), flush=True)

    def FJ(X, k):
        Xs = {n: X[n] for n in JET + ['g', 's']}
        Xs['h'] = nmod_poly([h0, 1], p)
        vals = S.evaluate(Xs, k)
        Fv, J = [], []
        for e in range(5):
            Fv.append(vals[lab_ix[('ec', e, None)]])
            J.append([vals[lab_ix[('ec', e, n)]] if n in dv else nmod_poly([], p) for n in XN])
        for i in range(6):
            f = vals[lab_ix[('rv', i, None)]]
            for j in range(4):
                f = f + vals[lab_ix[('N', i, j, None)]].mul_low(X['w%d' % j], k)
            Fv.append(f)
            row = []
            for n in XN:
                if n.startswith('w'):
                    row.append(vals[lab_ix[('N', i, int(n[1]), None)]])
                else:
                    acc = vals[lab_ix[('rv', i, n)]]
                    for j in range(4):
                        acc = acc + vals[lab_ix[('N', i, j, n)]].mul_low(X['w%d' % j], k)
                    row.append(acc)
            J.append(row)
        return Fv, J
    X = {n: nmod_poly([start[n] % p], p) for n in XN}
    F0, J0 = FJ(X, 1)
    assert all(int(f[0]) % p == 0 if f.degree() >= 0 else True for f in F0), 'start point does not solve the system'
    J0m = nmod_mat([[int(x[0]) if x.degree() >= 0 else 0 for x in r] for r in J0], p)
    print('Jacobian at the start: rank %d of 11' % J0m.rank(), flush=True)
    if J0m.rank() < 11:
        print('singular: the branch is not smooth/transversal to h = const here'); return
    # Newton with series Jacobian inverse (Gaussian elimination over F_p[[t]], pivots with unit constant term)
    k = 1
    while k < K:
        k2 = min(2 * k, K)
        Fv, J = FJ(X, k2)
        # solve J delta = -F mod t^k2
        M = [[J[r][c] for c in range(11)] + [-Fv[r]] for r in range(11)]
        for c in range(11):
            piv = next(r for r in range(c, 11) if M[r][c].degree() >= 0 and int(M[r][c][0]) % p)
            M[c], M[piv] = M[piv], M[c]
            inv = inv_series(M[c][c], k2, p)
            M[c] = [x.mul_low(inv, k2) for x in M[c]]
            for r in range(11):
                if r != c and M[r][c].degree() >= 0:
                    f = M[r][c]
                    M[r] = [x - f.mul_low(y, k2) for x, y in zip(M[r], M[c])]
        for c, n in enumerate(XN):
            X[n] = X[n] + M[c][11]
            X[n] = nmod_poly(X[n].coeffs()[:k2], p)
        k = k2
        print('  precision %d (%.1fs)' % (k, time.time() - t0), flush=True)
    Fv, _ = FJ(X, K)
    print('residual zero mod t^%d: %s' % (K, all(f.degree() < 0 for f in Fv)), flush=True)
    l = X['g'] + cl * X['s']
    pickle.dump(dict(p=p, P0=(h0, g0, s0), K=K, X={n: [int(c) for c in X[n].coeffs()] for n in XN}),
                open(os.path.join(TMP, 'etnewton_%d_%d_%d_%d_K%d.pkl' % (p, h0, g0, s0, K)), 'wb'))
    # relation search
    hser = nmod_poly([h0, 1], p)
    hp = [nmod_poly([1], p)]
    lp = [nmod_poly([1], p)]
    Dmax = a.Dmax or (int((2 * K) ** 0.5) - 3 if a.total else int((K - 20) ** 0.5) - 1)
    for _ in range(Dmax + 1):
        hp.append(hp[-1].mul_low(hser, K)); lp.append(lp[-1].mul_low(l, K))
    found = None
    for D in list(range(a.Dmin, Dmax + 1, a.Dstep)) + ([Dmax] if (Dmax - a.Dmin) % a.Dstep else []):
        cols = []
        for aa in range(D + 1):
            for bb in range(D + 1 - (aa if a.total else 0)):
                c = hp[aa].mul_low(lp[bb], K).coeffs()
                cols.append([int(x) for x in c] + [0] * (K - len(c)))
        n = len(cols)
        if n + 10 > K:
            break
        Mt = nmod_mat([[cols[j][i] for j in range(n)] for i in range(K)], p)
        rk = Mt.rank()
        print('  %s %d: %d unknowns, %d equations, nullity %d (%.1fs)' % ('total degree' if a.total else 'bidegree (D, D), D =', D, n, K, n - rk, time.time() - t0), flush=True)
        if rk < n:
            found = D
            break
    print('relation of total bidegree <= (%s, %s) found: %s' % (found, found, found is not None))


if __name__ == '__main__':
    main()
