"""M166: the Lyapunov-Schmidt test (m166lib.ls_test) at a point whose coordinates lie in an extension field
F = F_p[theta]/phi (one point of each Galois orbit of a planting system), so that ALL points of a zero-dimensional
fibre are tested, not only the F_p-rational ones.  Field elements are nmod_poly reduced mod phi.

ls_ext(R, names, num, orbit_vals, P_vals, phi, p, kmax, seed):
  num        : numeric constants (F_p);  orbit_vals: {constant name: nmod_poly mod phi} for the unknown constants;
  P_vals     : {chart name: nmod_poly mod phi};
returns (rank, order of the first nonzero Taylor coefficient of g along a random kernel direction or None, list)."""
import random
import time

import flint

import m166lib as L


class Fld:
    def __init__(self, phi, p):
        self.phi, self.p = phi, p
        self.zero = flint.nmod_poly([0], p)
        self.one = flint.nmod_poly([1], p)

    def c(self, x):
        return flint.nmod_poly([int(x) % self.p], self.p)

    def mul(self, a, b):
        return (a * b) % self.phi

    def inv(self, a):
        g, s, _ = a.xgcd(self.phi)
        assert g.degree() == 0, "not invertible"
        return (s * pow(int(g.coeffs()[0]), -1, self.p)) % self.phi


def _smul(F, A, B, L_):
    out = [F.zero] * (L_ + 1)
    for i, a in enumerate(A):
        if a.is_zero():
            continue
        for j in range(0, L_ + 1 - i):
            if j < len(B) and not B[j].is_zero():
                out[i + j] = out[i + j] + F.mul(a, B[j])
    return out


def prepare(R, names, num, unk_consts, p):
    """generators with the numeric constants substituted: list (per generator) of (chart exponent tuple,
    [(const exponent tuple, coeff)])."""
    keep = L.CHART + tuple(unk_consts)
    ctx = flint.nmod_mpoly_ctx.get(keep, ordering=flint.Ordering.degrevlex, modulus=p)
    out = []
    for k in L.NAMES:
        h = L.specialize(R[k][0], names, {c: v for c, v in num.items() if c in L.CONST}, keep, p, ctx)
        d = {}
        for ex, co in zip(h.monoms(), h.coeffs()):
            d.setdefault(tuple(ex[:7]), []).append((tuple(ex[7:]), int(co)))
        out.append(d)
    return out


def coeffs_at(F, prep, cvals):
    """chart-monomial coefficients evaluated at the constants' values (field elements)."""
    pw = [{0: F.one} for _ in cvals]
    def cp(i, e):
        if e not in pw[i]:
            pw[i][e] = F.mul(cp(i, e - 1), cvals[i])
        return pw[i][e]
    res = []
    for d in prep:
        dd = {}
        for cm, lst in d.items():
            tot = F.zero
            for ce, co in lst:
                term = F.c(co)
                for i, e in enumerate(ce):
                    if e:
                        term = F.mul(term, cp(i, e))
                tot = tot + term
            tot = tot % F.phi
            if not tot.is_zero():
                dd[cm] = tot
        res.append(dd)
    return res


def eval_series(F, gens, ser, L_):
    """the six generators along the arc (ser[i] = series of chart variable i, length L_+1); returns 6 series."""
    pw = [{0: [F.one] + [F.zero] * L_, 1: ser[i]} for i in range(7)]
    def sp(i, e):
        if e not in pw[i]:
            pw[i][e] = _smul(F, sp(i, e - 1), ser[i], L_)
        return pw[i][e]
    out = []
    for d in gens:
        tot = [F.zero] * (L_ + 1)
        for cm, co in d.items():
            s = None
            for i, e in enumerate(cm):
                if e:
                    s = sp(i, e) if s is None else _smul(F, s, sp(i, e), L_)
            if s is None:
                tot[0] = tot[0] + co
            else:
                for j in range(L_ + 1):
                    if not s[j].is_zero():
                        tot[j] = tot[j] + F.mul(co, s[j])
        out.append([x % F.phi for x in tot])
    return out


def rref(F, M):
    M = [list(r) for r in M]
    nr, nc = len(M), len(M[0])
    piv = []
    r = 0
    for c in range(nc):
        pr = next((i for i in range(r, nr) if not M[i][c].is_zero()), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(x, iv) for x in M[r]]
        for i in range(nr):
            if i != r and not M[i][c].is_zero():
                f = M[i][c]
                M[i] = [(M[i][k] - F.mul(f, M[r][k])) % F.phi for k in range(nc)]
        piv.append(c)
        r += 1
        if r == nr:
            break
    return M, piv


def kernel(F, M):
    Rm, piv = rref(F, M)
    nc = len(M[0])
    free = [c for c in range(nc) if c not in piv]
    basis = []
    for fc in free:
        v = [F.zero] * nc
        v[fc] = F.one
        for i, pc in enumerate(piv):
            v[pc] = (-Rm[i][fc]) % F.phi
        basis.append(v)
    return basis, piv


def ls_ext(F, gens, P, kmax=4, seed=1):
    """P: list of 7 field elements (chart order).  Returns (rank J, first nonzero order or None, [l.e_j])."""
    t0 = time.time()
    J = [[None] * 7 for _ in range(6)]
    for i in range(7):
        ser = [[P[k], F.one if k == i else F.zero] for k in range(7)]
        val = eval_series(F, gens, ser, 1)
        assert all(v[0].is_zero() for v in val), "P is not on Z"
        for n in range(6):
            J[n][i] = val[n][1]
    K, piv = kernel(F, J)
    rank = 7 - len(K)
    if rank != 5:
        return rank, None, []
    Lk, _ = kernel(F, [[J[n][i] for n in range(6)] for i in range(7)])
    l = Lk[0]
    rnd = random.Random(seed)
    a, b = rnd.randrange(1, F.p), rnd.randrange(1, F.p)
    v = [(F.mul(F.c(a), K[0][i]) + F.mul(F.c(b), K[1][i])) % F.phi for i in range(7)]
    X = [v]
    seq = []
    for j in range(2, kmax + 1):
        ser = [[P[k]] + [X[m][k] for m in range(len(X))] for k in range(7)]
        ser = [s + [F.zero] * (j + 1 - len(s)) for s in ser]
        val = eval_series(F, gens, ser, j)
        for n in range(6):
            for jj in range(j):
                assert val[n][jj].is_zero(), ("lower coefficient nonzero", j, jj)
        e = [val[n][j] for n in range(6)]
        le = sum((F.mul(l[n], e[n]) for n in range(6)), F.zero) % F.phi
        seq.append(0 if le.is_zero() else 1)
        if not le.is_zero():
            return rank, j, seq
        # solve J X_j = -e in the pivot coordinates
        aug = [J[n] + [(-e[n]) % F.phi] for n in range(6)]
        Rm, pv = rref(F, aug)
        assert 7 not in pv, "inconsistent"
        w = [F.zero] * 7
        for i, pc in enumerate(pv):
            w[pc] = Rm[i][7]
        X.append(w)
    return rank, None, seq


def det(F, M):
    M = [list(r) for r in M]
    n = len(M)
    d = F.one
    for c in range(n):
        pr = next((i for i in range(c, n) if not M[i][c].is_zero()), None)
        if pr is None:
            return F.zero
        if pr != c:
            M[c], M[pr] = M[pr], M[c]
            d = (-d) % F.phi
        d = F.mul(d, M[c][c])
        iv = F.inv(M[c][c])
        for i in range(c + 1, n):
            if not M[i][c].is_zero():
                f = F.mul(M[i][c], iv)
                M[i] = [(M[i][k] - F.mul(f, M[c][k])) % F.phi for k in range(n)]
    return d


def sylvester_res(F, a, b):
    """resultant of univariate polys a, b (coefficient lists, low degree first, over F)."""
    while len(a) > 1 and a[-1].is_zero():
        a = a[:-1]
    while len(b) > 1 and b[-1].is_zero():
        b = b[:-1]
    m, n = len(a) - 1, len(b) - 1
    N = m + n
    if N == 0:
        return F.one
    M = []
    for i in range(n):
        M.append([F.zero] * i + list(reversed(a)) + [F.zero] * (N - m - 1 - i))
    for i in range(m):
        M.append([F.zero] * i + list(reversed(b)) + [F.zero] * (N - n - 1 - i))
    return det(F, M)


def _interp(F, xs, ys):
    """coefficients (low first) of the polynomial of degree < len(xs) through (xs, ys), xs in F_p."""
    p = F.p
    n = len(xs)
    coef = [F.zero] * n
    for i in range(n):
        # Lagrange basis l_i(Y) = prod_{j != i} (Y - x_j) / (x_i - x_j)
        num = [1]
        den = 1
        for j in range(n):
            if j == i:
                continue
            num = [((num[k - 1] if k > 0 else 0) - xs[j] * (num[k] if k < len(num) else 0)) % p for k in range(len(num) + 1)]
            den = den * (xs[i] - xs[j]) % p
        sc = pow(den, -1, p)
        for k in range(n):
            if num[k]:
                coef[k] = (coef[k] + F.mul(ys[i], F.c(num[k] * sc))) % F.phi
    return coef


def c2_ext(F, gens, P, seed=1):
    """rank-4 test at P over F: the two Lyapunov-Schmidt functions' lowest forms (quadrics; after recombination of
    proportional quadrics, the cubic of the combination whose quadric vanishes) restricted to a random affine line of
    the kernel; their resultant != 0 proves the lowest forms coprime, hence dim_P Z = 1.  Returns a dict."""
    J = [[None] * 7 for _ in range(6)]
    for i in range(7):
        ser = [[P[k], F.one if k == i else F.zero] for k in range(7)]
        val = eval_series(F, gens, ser, 1)
        assert all(v[0].is_zero() for v in val), "P is not on Z"
        for n in range(6):
            J[n][i] = val[n][1]
    K, piv = kernel(F, J)
    if len(K) != 3:
        return {"rank": 7 - len(K)}
    Ls, _ = kernel(F, [[J[n][i] for n in range(6)] for i in range(7)])
    rnd = random.Random(seed)
    def comb(c):
        return [sum((F.mul(F.c(c[a]), K[a][i]) for a in range(3)), F.zero) % F.phi for i in range(7)]
    def e2(v):
        val = eval_series(F, gens, [[P[k], v[k], F.zero] for k in range(7)], 2)
        return [val[n][2] for n in range(6)]
    def dot(l, x):
        return sum((F.mul(l[n], x[n]) for n in range(6)), F.zero) % F.phi
    # quadric coefficient vectors (6 monomials) for both left-kernel vectors
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    E = {}
    for a in range(3):
        E[(a, a)] = e2(comb(basis[a]))
    for a in range(3):
        for b in range(a + 1, 3):
            c = [x + y for x, y in zip(basis[a], basis[b])]
            E[(a, b)] = [(x - y - z) % F.phi for x, y, z in zip(e2(comb(c)), E[(a, a)], E[(b, b)])]
    keys = sorted(E)
    Q = [[dot(l, E[k]) for k in keys] for l in Ls]
    _, pv = rref(F, Q)
    out = {"rank": 4, "quadric rank": len(pv)}
    # random affine line D + Y B in the kernel
    A = comb([rnd.randrange(1, F.p) for _ in range(3)])
    B = comb([rnd.randrange(1, F.p) for _ in range(3)])
    nodes = [0, 1, 2, 3]
    pts = [[(A[i] + F.mul(F.c(y), B[i])) % F.phi for i in range(7)] for y in nodes]
    if len(pv) == 2:
        vals = [[dot(l, e2(v)) for v in pts[:3]] for l in Ls]
        polys = [_interp(F, nodes[:3], vs) for vs in vals]
        r = sylvester_res(F, polys[0], polys[1])
        out["resultant nonzero"] = not r.is_zero()
        out["dim1"] = not r.is_zero()
        return out
    # proportional quadrics: l1 with a nonzero quadric, l2' = combination with zero quadric
    i0 = 0 if any(not x.is_zero() for x in Q[0]) else 1
    i1 = 1 - i0
    k0 = next(k for k in range(6) if not Q[i0][k].is_zero())
    lam = F.mul(Q[i1][k0], F.inv(Q[i0][k0]))
    l1 = Ls[i0]
    l2 = [(Ls[i1][n] - F.mul(lam, Ls[i0][n])) % F.phi for n in range(6)]
    assert all((Q[i1][k] - F.mul(lam, Q[i0][k])) % F.phi == F.zero for k in range(6))
    # n vectors with l_i . n_j = delta_ij
    import itertools
    for a0, a1 in itertools.combinations(range(6), 2):
        m = [[l1[a0], l1[a1]], [l2[a0], l2[a1]]]
        dm = (F.mul(m[0][0], m[1][1]) - F.mul(m[0][1], m[1][0])) % F.phi
        if not dm.is_zero():
            break
    idm = F.inv(dm)
    mi = [[F.mul(m[1][1], idm), F.mul((-m[0][1]) % F.phi, idm)], [F.mul((-m[1][0]) % F.phi, idm), F.mul(m[0][0], idm)]]
    nv = []
    for j in range(2):
        v = [F.zero] * 6
        v[a0], v[a1] = mi[0][j], mi[1][j]
        nv.append(v)
    def cubic_at(v):
        x2 = e2(v)
        qx = list(x2)
        for li, ni in ((l1, nv[0]), (l2, nv[1])):
            c = dot(li, x2)
            qx = [(qx[n] - F.mul(c, ni[n])) % F.phi for n in range(6)]
        aug = [J[n] + [(-qx[n]) % F.phi] for n in range(6)]
        Rm, pc = rref(F, aug)
        assert 7 not in pc
        w2 = [F.zero] * 7
        for i, c in enumerate(pc):
            w2[c] = Rm[i][7]
        val = eval_series(F, gens, [[P[k], v[k], w2[k], F.zero] for k in range(7)], 3)
        return dot(l2, [val[n][3] for n in range(6)])
    qv = [dot(l1, e2(v)) for v in pts[:3]]
    cv = [cubic_at(v) for v in pts]
    qp = _interp(F, nodes[:3], qv)
    cp = _interp(F, nodes, cv)
    out["recombined"] = True
    out["cubic nonzero on line"] = any(not x.is_zero() for x in cp)
    r = sylvester_res(F, qp, cp)
    out["resultant nonzero"] = not r.is_zero()
    out["dim1"] = not r.is_zero()
    return out


def orbit_tests(orbs, R, names, num, unk_consts, pfun, p, seed=1, kind="c2", log=print):
    """run c2_ext (kind 'c2') or ls_ext (kind 'ls') at one point of every Galois orbit; pfun(val, F) -> 7 chart
    values (field elements); val: {unknown: field element}.  Returns the list of results."""
    prep = prepare(R, names, num, unk_consts, p)
    res = []
    for o in sorted(orbs, key=lambda o: o.degree):
        if o.coordinates is None:
            log("ORBIT degree %d: denominator vanishes, skipped" % o.degree)
            continue
        phi = flint.nmod_poly(list(o.factor), p)
        F = Fld(phi, p)
        val = {x: flint.nmod_poly(cf, p) % phi for x, cf in o.coordinates.items()}
        t1 = time.time()
        gens = coeffs_at(F, prep, [val[k] for k in unk_consts])
        Pv = pfun(val, F)
        if kind == "c2":
            out = c2_ext(F, gens, Pv, seed=seed)
            log("ORBIT degree %d: %s -> %s  [%.1f s]" % (o.degree, out, "dim_P Z = 1" if out.get("dim1") else
                                                          "NOT SHOWN", time.time() - t1))
        else:
            rk, order, seq = ls_ext(F, gens, Pv, kmax=4, seed=seed)
            out = {"rank": rk, "order": order}
            log("ORBIT degree %d: rank J = %d; LS first nonzero order %s -> %s  [%.1f s]" % (
                o.degree, rk, order, "dim_P Z = 1" if order else "NOT SHOWN", time.time() - t1))
        res.append((o.degree, out))
    log("ALLORBITS done: %d orbits" % len(res))
    return res
