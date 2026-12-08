"""M166 library: the six generators N = (R0, R1, R2, R3, DR1, DR2) (numerators) with all 14 constants symbolic, their
specialization modulo p, the affine structure in the six high constants, and the 15 coordinate-pair cuts (msolve).

Built on M163's exact toolkit (swarm/M166/brief/fl.py, rows from swarm/M146/attach/rows/).
"""
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "brief"))
import fl  # noqa: E402
import flint  # noqa: E402

NAMES = ("R0", "R1", "R2", "R3", "DR1", "DR2")
CHART = tuple(fl.CHART)                         # t c d a u v e
CONST = tuple(fl.CONST)
HI = ("hFFF", "mFFF", "mFFG", "mFGG", "mGGG", "hFFFF")
LOW = tuple(k for k in CONST if k not in HI)
PAIRS = [("t", "c"), ("t", "d"), ("t", "a"), ("t", "u"), ("t", "v"), ("c", "d"), ("c", "a"), ("c", "u"), ("c", "v"),
         ("d", "a"), ("d", "u"), ("d", "v"), ("a", "u"), ("a", "v"), ("u", "v")]

_SYM = None


def sym():
    """(Sys, {name: (num fmpq_mpoly over chart+consts, shift)}) with all constants symbolic (cached)."""
    global _SYM
    if _SYM is None:
        S = fl.Sys(consts=None, free=CONST)
        R = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
        R["DR1"] = S.D(R["R1"])
        R["DR2"] = S.D(R["R2"])
        _SYM = (S, R)
    return _SYM


def inv(x, p):
    return pow(x % p, p - 2, p)


def res(q, p):
    """residue of a rational (Fraction, int or fmpq) mod p"""
    if isinstance(q, int):
        return q % p
    if hasattr(q, "numerator") and not hasattr(q, "p"):
        return q.numerator % p * inv(q.denominator, p) % p
    return int(q.p) % p * inv(int(q.q), p) % p


def specialize(f, names, assign, keep, p, ctx):
    """f: fmpq_mpoly over `names`; assign: {name: residue}; keep: tuple of variable names left free (ctx's names)."""
    idx_keep = [names.index(n) for n in keep]
    fixed = [(i, assign[n]) for i, n in enumerate(names) if n in assign]
    d = {}
    for ex, co in zip(f.monoms(), f.coeffs()):
        val = res(co, p)
        for i, v in fixed:
            if ex[i]:
                val = val * pow(v, ex[i], p) % p
        if not val:
            continue
        key = tuple(ex[i] for i in idx_keep)
        for i, n in enumerate(names):
            if n not in assign and n not in keep and ex[i]:
                raise ValueError("variable %s neither assigned nor kept" % n)
        d[key] = (d.get(key, 0) + val) % p
    return ctx.from_dict({k: v for k, v in d.items() if v})


def gens_modp(kappa, p, keep=CHART):
    """the six numerators mod p at constants kappa ({name: residue}), as nmod_mpolys in `keep` (chart variables;
    chart variables not kept must be in kappa as well, e.g. a planted coordinate)."""
    S, R = sym()
    ctx = flint.nmod_mpoly_ctx.get(keep, ordering=flint.Ordering.degrevlex, modulus=p)
    return ctx, [specialize(R[k][0], S.names, kappa, keep, p, ctx) for k in NAMES]


def eval_modp(f, names, assign, p):
    tot = 0
    for ex, co in zip(f.monoms(), f.coeffs()):
        val = res(co, p)
        for i, n in enumerate(names):
            if ex[i]:
                val = val * pow(assign[n], ex[i], p) % p
        tot += val
    return tot % p


def affine_system(P, low, p):
    """At the chart point P ({chart: residue}) and low constants `low`: N(P, hi) = B hi + n (mod p).
    Returns (B as 6x6 list, n as list) with hi ordered as HI."""
    S, R = sym()
    ctx = flint.nmod_mpoly_ctx.get(HI, ordering=flint.Ordering.degrevlex, modulus=p)
    assign = dict(P); assign.update(low)
    B, n = [], []
    for k in NAMES:
        f = specialize(R[k][0], S.names, assign, HI, p, ctx)
        row = [0] * 6
        c0 = 0
        for ex, co in zip(f.monoms(), f.coeffs()):
            if sum(ex) == 0:
                c0 = int(co)
            else:
                assert sum(ex) == 1, "not affine in the high constants"
                row[list(ex).index(1)] = int(co)
        B.append(row); n.append(c0)
    return B, n


def check_point(kappa, P, p):
    S, R = sym()
    assign = dict(P); assign.update(kappa)
    return [eval_modp(R[k][0], S.names, assign, p) for k in NAMES]


def pair_cut(polys, ctx, x, y, vals, p, timeout=600, threads=4, tag="", maxgb=2.8):
    """msolve on polys with x = vals[0], y = vals[1] substituted and one guard row z*t*c*d - 1 (on the kept
    coordinates among t,c,d).  Returns (status, info) with status 'UNIT', 'NOTUNIT', 'UNFINISHED'."""
    from qslib import msolve
    names = ctx.names()
    keep = tuple(n for n in names if n not in (x, y))
    ctx2 = flint.nmod_mpoly_ctx.get(keep, ordering=flint.Ordering.degrevlex, modulus=p)
    sub = {x: vals[0], y: vals[1]}
    out = []
    for f in polys:
        d = {}
        for ex, co in zip(f.monoms(), f.coeffs()):
            val = int(co)
            key = []
            for n, e in zip(names, ex):
                if n in sub:
                    val = val * pow(sub[n], e, p) % p
                else:
                    key.append(e)
            key = tuple(key)
            d[key] = (d.get(key, 0) + val) % p
        out.append(ctx2.from_dict({k: v for k, v in d.items() if v}))
    g = None
    for n in ("t", "c", "d"):
        if n in keep:
            h = ctx2.gens()[keep.index(n)]
            g = h if g is None else g * h
    tmp = os.environ.get("TMPDIR", "/tmp")
    path = os.path.join(tmp, "m166_%s_%s%s_%d.ms" % (tag, x, y, os.getpid()))
    msolve.write_input(path, out, p, keep, guards=[g] if g is not None else [])
    run = msolve.run_msolve(path, timeout=timeout, mode="g2", threads=threads, linalg=44, max_rss_gb=float(os.environ.get("M166_MAXGB", maxgb)),
                            max_pairs=1000)
    for f in (path, path + ".out"):
        if os.path.exists(f) and not os.environ.get("KEEP"):
            os.remove(f)
    ans = run.answer
    info = "%.1f s; peak %.2f GB" % (run.seconds, (run.max_rss_kb or 0) / 1048576)
    if not ans.ok:
        return "UNFINISHED", info + "; " + str(ans.reason)
    if ans.is_unit:
        return "UNIT", info
    return "NOTUNIT", info + "; basis %d, vdim %s, lm %s" % (len(ans.basis), ans.vdim(), ans.leading_monomials()[:12])


def all_pairs(kappa, p, seed=1, pairs=PAIRS, timeout=600, threads=None, tag="k", log=print, fix=None):
    """15 coordinate-pair cuts of Z(kappa) mod p.  fix: {name: residue} cut values instead of random ones."""
    if threads is None:
        threads = int(os.environ.get("M166_THREADS", "4"))
    timeout = int(os.environ.get("M166_PAIR_TIMEOUT", timeout))
    if os.environ.get("M166_PAIRS"):          # e.g. "tc,ad": a subset of the 15 pairs (tests of the drivers)
        pairs = [tuple(w) for w in os.environ["M166_PAIRS"].split(",")]
    t0 = time.time()
    ctx, polys = gens_modp(kappa, p)
    log("generators mod %d built in %.1f s; terms %s" % (p, time.time() - t0, [len(f) for f in polys]))
    rnd = random.Random(10007 * seed + 4242)      # cut values independent of the planting's random stream
    results = {}
    for x, y in pairs:
        vals = (rnd.randrange(2, p - 1), rnd.randrange(2, p - 1))
        if fix:
            vals = (fix[x], fix[y])
        st, info = pair_cut(polys, ctx, x, y, vals, p, timeout=timeout, threads=threads, tag=tag)
        results[(x, y)] = st
        log("RESULT pair (%s,%s) = %s: %s  [%s]" % (x, y, vals, st, info))
    return results


def local_test(kappa, P, p):
    """Local dimension test of Z(kappa) at the point P (mod p), at orders 2 and 3.
    rank J; if rank 5: ker J = span(k1, k2), left kernel l, q(v) = l.N''(v,v) on ker J (3 coefficients); if q == 0:
    the cubic c(v) = l.N''(v, phi2(v)) + 1/6 l.N'''(v,v,v), phi2(v) any solution of J w = -1/2 N''(v,v)
    (4 coefficients).  Along any arc P + s^k v + ... in Z: q(v) = 0, and when q == 0 also c(v) = 0; so q != 0 or
    c != 0 gives dim_P Z(kappa) = 1 (tangent cone in at most 2 resp. 3 lines).  Returns a dict."""
    ctx, polys = gens_modp(kappa, p)
    names = ctx.names()
    pt = [P[n] for n in names]
    def ev(f):
        return int(f(*[ctx.gens()[0].__class__ is None or x for x in pt])) if False else _ev(f, pt, p)
    J = [[_ev(f.derivative(i), pt, p) for i in range(7)] for f in polys]
    M = flint.nmod_mat(J, p)
    rk = M.rank()
    out = {"rank": rk}
    if rk != 5:
        return out
    K = _kernel(M, p)
    Lft = _kernel(M.transpose(), p)
    assert len(K) == 2 and len(Lft) == 1
    l = Lft[0]
    out["ker"] = K; out["l"] = l
    # second derivatives N''(ki, kj): vectors
    def dir_der(f, v):
        tot = None
        for i in range(7):
            if v[i] % p:
                term = f.derivative(i) * v[i]
                tot = term if tot is None else tot + term
        return tot if tot is not None else f * 0
    D1 = [[dir_der(f, k) for k in K] for f in polys]                    # D_k N
    D2 = [[[dir_der(D1[n][a], K[b]) for b in range(2)] for a in range(2)] for n in range(6)]
    N2 = {(a, b): [_ev(D2[n][a][b], pt, p) for n in range(6)] for a in range(2) for b in range(2)}
    lq = lambda vec: sum(l[n] * vec[n] for n in range(6)) % p
    q = (lq(N2[(0, 0)]), lq(N2[(0, 1)]), lq(N2[(1, 1)]))
    out["q"] = q
    if any(q):
        out["qdet"] = (q[0] * q[2] - q[1] * q[1]) % p
        return out
    # phi2 on the basis of quadratics: w_ab solves J w = -1/2 N''(ka, kb)
    half = inv(2, p)
    def solve(rhs):
        aug = flint.nmod_mat([J[i] + [rhs[i] % p] for i in range(6)], p)
        R, r = aug.rref()
        sol = [0] * 7
        row = 0
        piv = []
        for j in range(8):
            if row < r and int(R[row, j]) != 0:
                piv.append(j); row += 1
        assert 7 not in piv
        for i, pj in enumerate(piv):
            sol[pj] = int(R[i, 7])
        return sol
    W = {ab: solve([(-half * x) % p for x in N2[ab]]) for ab in N2}
    # cubic: c(x k1 + y k2) = sum over monomials; l.N''(v, phi2(v)) with phi2(v) = x^2 W00 + 2xy W01 + y^2 W11
    def l_N2(vec_a, vec_b):
        # l . N''(vec_a, vec_b), vec_a in ker basis index, vec_b a chart vector
        tot = 0
        for n in range(6):
            fb = dir_der(D1[n][vec_a], vec_b)
            tot += l[n] * _ev(fb, pt, p)
        return tot % p
    # third derivatives along k's
    D3 = {}
    for a in range(2):
        for b in range(a, 2):
            for c in range(b, 2):
                D3[(a, b, c)] = sum(l[n] * _ev(dir_der(D2[n][a][b], K[c]), pt, p) for n in range(6)) % p
    sixth = inv(6, p)
    # coefficients of x^3, x^2 y, x y^2, y^3
    A = lambda a, ab: l_N2(a, W[ab])
    c30 = (A(0, (0, 0)) + sixth * D3[(0, 0, 0)]) % p
    c21 = (2 * A(0, (0, 1)) + A(1, (0, 0)) + sixth * 3 * D3[(0, 0, 1)]) % p
    c12 = (A(0, (1, 1)) + 2 * A(1, (0, 1)) + sixth * 3 * D3[(0, 1, 1)]) % p
    c03 = (A(1, (1, 1)) + sixth * D3[(1, 1, 1)]) % p
    out["cubic"] = (c30, c21, c12, c03)
    return out


def _ev(f, pt, p):
    tot = 0
    for ex, co in zip(f.monoms(), f.coeffs()):
        v = int(co)
        for x, e in zip(pt, ex):
            if e:
                v = v * pow(x, e, p) % p
        tot += v
    return tot % p


def _kernel(M, p):
    R, rk = M.rref()
    n = M.ncols()
    piv = []
    r = 0
    for j in range(n):
        if r < rk and int(R[r, j]) != 0:
            piv.append(j); r += 1
    basis = []
    for f in [j for j in range(n) if j not in piv]:
        vec = [0] * n; vec[f] = 1
        for i, pj in enumerate(piv):
            vec[pj] = (-int(R[i, f])) % p
        basis.append(vec)
    return basis


def ls_test(kappa, P, p, kmax=8, seed=1):
    """Lyapunov-Schmidt test at a point P of Z(kappa) with rank J = 5 (mod p).  C^7 = K + W, K = ker J (dim 2),
    W = span of the pivot coordinates (a complement); near P, Z(kappa) = {v in K: g(v) = 0} with
    g(v) = l.N(P + v + w(v)), w(v) in W solving the Im J part.  Along the arc P + s v + s^2 w2 + ... (v a random vector
    of K) the s^j coefficient of l.N is the degree-j part of g at v, once the lower ones vanish.  A nonzero one gives
    g != 0, hence dim_P Z(kappa) = 1.  Returns (order of the first nonzero coefficient or None, list of l.e_j)."""
    ctx, polys = gens_modp(kappa, p)
    if os.environ.get("M166_LS_CONTROL"):       # negative control: replace DR2 by DR1 (Z then contains the surface
        polys = polys[:5] + [polys[4]]          # V(R0..R3, DR1), 2-dim at a generic point): g must vanish identically
    names = ctx.names()
    pt = [P[n] for n in names]
    J = [[_ev(f.derivative(i), pt, p) for i in range(7)] for f in polys]
    M = flint.nmod_mat(J, p)
    if M.rank() != 5:
        return ("rank %d" % M.rank(), [])
    K = _kernel(M, p)
    l = _kernel(M.transpose(), p)[0]
    rnd = random.Random(seed)
    xv, yv = rnd.randrange(1, p), rnd.randrange(1, p)
    v = [(xv * K[0][i] + yv * K[1][i]) % p for i in range(7)]
    R, rk = M.rref()
    piv = []; r = 0
    for j in range(7):
        if r < rk and int(R[r, j]) != 0:
            piv.append(j); r += 1
    def solve(rhs):
        aug = flint.nmod_mat([J[i] + [rhs[i] % p] for i in range(6)], p)
        Ra, ra = aug.rref()
        pv = []; row = 0
        for j in range(8):
            if row < ra and int(Ra[row, j]) != 0:
                pv.append(j); row += 1
        assert 7 not in pv, "rhs not in Im J"
        sol = [0] * 7
        for i, pj in enumerate(pv):
            sol[pj] = int(Ra[i, 7])
        return sol
    n = kmax + 1
    coeffs = [[pt[i], v[i]] for i in range(7)]          # series of each coordinate, ascending powers of s
    seq = []
    for j in range(2, kmax + 1):
        ser = [flint.nmod_poly(c, p) for c in coeffs]
        # powers
        pw = []
        for i in range(7):
            lst = [flint.nmod_poly([1], p)]
            for e in range(1, 20):
                lst.append(_trunc(lst[-1] * ser[i], j + 1, p))
            pw.append(lst)
        e_j = []
        for f in polys:
            tot = flint.nmod_poly([0], p)
            for ex, co in zip(f.monoms(), f.coeffs()):
                term = flint.nmod_poly([int(co)], p)
                for i, e in enumerate(ex):
                    if e:
                        term = _trunc(term * pw[i][e], j + 1, p)
                tot += term
            cs = tot.coeffs()
            e_j.append(int(cs[j]) if len(cs) > j else 0)
            # lower coefficients must vanish (consistency)
            for jj in range(min(j, len(cs))):
                assert int(cs[jj]) == 0, ("lower coefficient nonzero", jj)
        le = sum(l[i] * e_j[i] for i in range(6)) % p
        seq.append(le)
        if le:
            return (j, seq)
        w = solve([(-x) % p for x in e_j])
        for i in range(7):
            coeffs[i] = coeffs[i] + [0] * (j + 1 - len(coeffs[i]))
            coeffs[i][j] = (coeffs[i][j] + w[i]) % p
    return (None, seq)


def _trunc(f, n, p):
    cs = f.coeffs()[:n]
    return flint.nmod_poly([int(c) for c in cs], p) if cs else flint.nmod_poly([0], p)


def corank2_test(kappa, P, p):
    """At a point of Z(kappa) with rank J = 4 (ker J of dim 3, left kernel of dim 2): the two quadratic forms
    q_i(v) = l_i.N''(v,v) on ker J.  Along any arc P + s^k v + ... in Z, q_1(v) = q_2(v) = 0; if q_1, q_2 have no
    common factor, V(q_1, q_2) in C^3 is a cone of dimension 1, so dim_P Z(kappa) = 1."""
    ctx, polys = gens_modp(kappa, p)
    names = ctx.names()
    pt = [P[n] for n in names]
    J = [[_ev(f.derivative(i), pt, p) for i in range(7)] for f in polys]
    M = flint.nmod_mat(J, p)
    if M.rank() != 4:
        return {"rank": M.rank()}
    K = _kernel(M, p)
    Ls = _kernel(M.transpose(), p)
    def dir_der(f, v):
        tot = f * 0
        for i in range(7):
            if v[i] % p:
                tot += f.derivative(i) * v[i]
        return tot
    D1 = [[dir_der(f, k) for k in K] for f in polys]
    H = [[[_ev(dir_der(D1[n][a], K[b]), pt, p) for b in range(3)] for a in range(3)] for n in range(6)]
    c3 = flint.nmod_mpoly_ctx.get(("X", "Y", "W"), ordering=flint.Ordering.degrevlex, modulus=p)
    X = c3.gens()
    forms = []
    for l in Ls:
        f = c3.from_dict({})
        for a in range(3):
            for b in range(3):
                co = sum(l[n] * H[n][a][b] for n in range(6)) % p
                if co:
                    f += X[a] * X[b] * co
        forms.append(f)
    g = forms[0].gcd(forms[1]) if forms[0] != 0 and forms[1] != 0 else None
    return {"rank": 4, "forms": [str(f) for f in forms],
            "common_factor": None if g is None else str(g),
            "dim1": g is not None and g.total_degree() == 0}


def corank2_higher(kappa, P, p):
    """Rank J = 4 at P: Lyapunov-Schmidt with two equations g_1, g_2 on K = ker J (dim 3).  Returns the lowest
    homogeneous parts: order 2 (l_i.N''(v,v)/2) and, for an l_i whose quadric vanishes, order 3
    (l_i.[N''(v, w2(v)) + N'''(v,v,v)/6], w2 = -J_W^{-1} Q N''(v,v)/2, Q the projection onto Im J along n_1, n_2 with
    l_i.n_j = delta_ij).  If the two lowest parts f_1, f_2 have no common factor, V(f_1, f_2) in C^3 is a cone of
    dimension 1 and dim_P Z(kappa) = 1 (every arc P + s^k v + ... in Z has f_1(v) = f_2(v) = 0)."""
    ctx, polys = gens_modp(kappa, p)
    names = ctx.names()
    pt = [P[n] for n in names]
    J = [[_ev(f.derivative(i), pt, p) for i in range(7)] for f in polys]
    M = flint.nmod_mat(J, p)
    if M.rank() != 4:
        return {"rank": M.rank()}
    K = _kernel(M, p)
    Ls = [list(l) for l in _kernel(M.transpose(), p)]
    def dd(f, v):
        tot = f * 0
        for i in range(7):
            if v[i] % p:
                tot += f.derivative(i) * v[i]
        return tot
    D1 = [[dd(f, k) for k in K] for f in polys]
    D2 = [[[dd(D1[n][a], K[b]) for b in range(3)] for a in range(3)] for n in range(6)]
    N2 = {(a, b): [_ev(D2[n][a][b], pt, p) for n in range(6)] for a in range(3) for b in range(3)}
    # n_1, n_2 in the generator space with l_i . n_j = delta_ij
    Lm = flint.nmod_mat(Ls, p)                                    # 2 x 6
    # pick two coordinates where the 2x2 minor of Ls is invertible
    import itertools
    for i0, i1 in itertools.combinations(range(6), 2):
        m2 = flint.nmod_mat([[Ls[0][i0], Ls[0][i1]], [Ls[1][i0], Ls[1][i1]]], p)
        if m2.det() != 0:
            break
    m2i = m2.inv()
    nvec = []
    for j in range(2):
        v = [0] * 6
        v[i0] = int(m2i[0, j]); v[i1] = int(m2i[1, j])
        nvec.append(v)
    def Q(x):
        out = list(x)
        for i in range(2):
            li = sum(Ls[i][n] * x[n] for n in range(6)) % p
            for n in range(6):
                out[n] = (out[n] - li * nvec[i][n]) % p
        return out
    def solve(rhs):
        aug = flint.nmod_mat([J[i] + [rhs[i] % p] for i in range(6)], p)
        Ra, ra = aug.rref()
        pv = []; row = 0
        for j in range(8):
            if row < ra and int(Ra[row, j]) != 0:
                pv.append(j); row += 1
        assert 7 not in pv
        sol = [0] * 7
        for i, pj in enumerate(pv):
            sol[pj] = int(Ra[i, 7])
        return sol
    half = inv(2, p)
    c3 = flint.nmod_mpoly_ctx.get(("X", "Y", "W"), ordering=flint.Ordering.degrevlex, modulus=p)
    X = c3.gens()
    quads = []
    for l in Ls:
        f = c3.from_dict({})
        for a in range(3):
            for b in range(3):
                co = sum(l[n] * N2[(a, b)][n] for n in range(6)) % p * half % p
                if co:
                    f += X[a] * X[b] * co
        quads.append(f)
    out = {"rank": 4, "quadrics": [str(f) for f in quads]}
    # proportional quadrics (e.g. theta-fixed points with rank J_- = 1: the odd left-kernel vector has no quadric by
    # parity): recombine the left kernel so that one quadric is identically 0, then that one needs its cubic
    if quads[0] != 0 and quads[1] != 0 and quads[0].gcd(quads[1]).total_degree() == 2:
        m0 = quads[0].monoms()[0]
        c0 = int(quads[0].coeffs()[0]); c1 = int(dict(zip(quads[1].monoms(), quads[1].coeffs())).get(m0, 0))
        lam = c1 * inv(c0, p) % p
        Ls[1] = [(Ls[1][n] - lam * Ls[0][n]) % p for n in range(6)]
        quads[1] = quads[1] - quads[0] * lam
        assert quads[1] == 0
        out["recombined"] = "l2 -> l2 - %d l1 (proportional quadrics)" % lam
    lowest = list(quads)
    if any(f == 0 for f in quads):
        for i0, i1 in itertools.combinations(range(6), 2):
            m2 = flint.nmod_mat([[Ls[0][i0], Ls[0][i1]], [Ls[1][i0], Ls[1][i1]]], p)
            if m2.det() != 0:
                break
        m2i = m2.inv()
        nvec[:] = []
        for j in range(2):
            v = [0] * 6
            v[i0] = int(m2i[0, j]); v[i1] = int(m2i[1, j])
            nvec.append(v)
        W2 = {}
        for a in range(3):
            for b in range(a, 3):
                W2[(a, b)] = solve([(-half * x) % p for x in Q(N2[(a, b)])])
        for i, l in enumerate(Ls):
            if quads[i] != 0:
                continue
            f = c3.from_dict({})
            for a in range(3):
                for b in range(3):
                    for c in range(3):
                        # coefficient of X_a X_b X_c: l.N''(k_a, w2_bc) + l.N'''(k_a,k_b,k_c)/6
                        bc = (min(b, c), max(b, c))
                        w = W2[bc]
                        t1 = sum(l[n] * _ev(dd(D1[n][a], w), pt, p) for n in range(6))
                        t2 = sum(l[n] * _ev(dd(D2[n][a][b], K[c]), pt, p) for n in range(6)) * inv(6, p)
                        co = (t1 + t2) % p
                        if co:
                            f += X[a] * X[b] * X[c] * co
            lowest[i] = f
            out["cubic_%d" % i] = str(f)
    if any(f == 0 for f in lowest):
        out["dim1"] = None
        return out
    gcd = lowest[0].gcd(lowest[1])
    out["common_factor"] = str(gcd)
    out["dim1"] = gcd.total_degree() == 0
    return out
