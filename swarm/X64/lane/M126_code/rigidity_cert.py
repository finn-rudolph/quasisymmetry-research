"""
Exact certificate for Theorem 5 (local rigidity of helical/Killing solutions), result.md.

All arithmetic is exact over Q(i) (class GQ).  Steps:
 1. the level-3/4 polynomials  C3, w11, e03, e12  from level4.compute (exact);
 2. a rational Killing datum p: K = 1, tau0 = 1, Q0 = (1+2i)/10, g = i tau0 K + 2 Kb Q0, hF = 4|Q0|^2 - tau0^2,
    Q_j = (2 i tau0)^j Q0;  constants omF, omG, lFG chosen, hFF, hFFF, lFF, lGG solved from the equations;
    exact check that all equations vanish at p and that the constants are uniquely fixed by (C0, O0);
 3. weight-homogeneity of the four polynomials under K,g -> e^{it}K, e^{it}g, Q -> e^{2it}Q
    (so they vanish along the whole helical solution and their gradients are phase-covariant);
 4. the Jacobian at p of the prolonged constraints
        D^j C3 (j <= m-2),  D^j w11 (j <= m-3),  D^j e03, D^j e12 and conjugates (j <= m-4)
    on the jet space J_m = {K, g, Q_0..Q_m (and formal conjugates), 8 constants}, computed as Taylor coefficients
    in s of the linearised constraints along the helical solution (see result.md, proof of Theorem 5);
 5. its exact rank.  Claim: rank = dim J_m - 9 for m = 11 (dim J_11 = 36, rank 27).

Run:  python3 code/rigidity_cert.py [m]      (default m = 11; about a minute)
"""
import sys, time
from fractions import Fraction as Fr
import dalg, level4
from level4 import compute, cj, names


class GQ:
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a = Fr(a); self.b = Fr(b)

    def __add__(s, o):
        o = G(o); return GQ(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __sub__(s, o):
        o = G(o); return GQ(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return G(o) - s

    def __neg__(s):
        return GQ(-s.a, -s.b)

    def __mul__(s, o):
        o = G(o); return GQ(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def inv(s):
        d = s.a * s.a + s.b * s.b; return GQ(s.a / d, -s.b / d)

    def __truediv__(s, o):
        return s * G(o).inv()

    def conj(s):
        return GQ(s.a, -s.b)

    def is_zero(s):
        return s.a == 0 and s.b == 0

    def __pow__(s, n):
        r = GQ(1)
        for _ in range(n):
            r = r * s
        return r

    def __repr__(s):
        return f'({s.a}{"+" if s.b >= 0 else "-"}{abs(s.b)}i)'


def G(x):
    return x if isinstance(x, GQ) else GQ(x)


IM = GQ(0, 1)


def ev(p, env):
    tot = GQ(0)
    for mono, c in p.d.items():
        t = GQ(c)
        for v, e in mono:
            t = t * ((IM if v == 'I' else env[v]) ** e)
        tot = tot + t
    return tot


def grad(p, env, gens):
    """exact gradient w.r.t. gens; u0 = 1/K0 and ub0 = 1/Kb0 are dependent variables (chain rule)"""
    idx = {v: k for k, v in enumerate(gens)}
    gr = [GQ(0) for _ in gens]
    for mono, c in p.d.items():
        vals = [(IM if v == 'I' else env[v]) for v, e in mono]
        for k, (v, e) in enumerate(mono):
            if v == 'I':
                continue
            t = GQ(c * e) * (vals[k] ** (e - 1))
            for k2, (v2, e2) in enumerate(mono):
                if k2 != k:
                    t = t * (vals[k2] ** e2)
            if v == 'u0':
                gr[idx['K0']] = gr[idx['K0']] - t * env['u0'] * env['u0']
            elif v == 'ub0':
                gr[idx['Kb0']] = gr[idx['Kb0']] - t * env['ub0'] * env['ub0']
            elif v in idx:
                gr[idx[v]] = gr[idx[v]] + t
    return gr


def rank_exact(rows):
    """rank over Q(i) by fraction Gaussian elimination"""
    M = [list(r) for r in rows]
    nr, nc = len(M), len(M[0])
    rk = 0
    for c in range(nc):
        piv = None
        for r in range(rk, nr):
            if not M[r][c].is_zero():
                piv = r; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pinv = M[rk][c].inv()
        M[rk] = [x * pinv for x in M[rk]]
        for r in range(nr):
            if r != rk and not M[r][c].is_zero():
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def solve_affine_real(polys, env, unknowns, free_values):
    """polys: P affine in the unknown real constants.  Real linear system (Re and Im parts) solved exactly.
    Non-pivot unknowns take the values in free_values (dict).  Returns (solution dict, rank)."""
    rows = []
    for p in polys:
        p0 = p; a = []
        for nm in unknowns:
            assert p.degree_in(nm) <= 1
            a.append(ev(p.coeff(nm, 1), env)); p0 = p0.coeff(nm, 0)
        b0 = -ev(p0, env)
        rows.append([x.a for x in a] + [b0.a]); rows.append([x.b for x in a] + [b0.b])
    n = len(unknowns)
    M = [r[:] for r in rows]; rk = 0; pivcols = []
    for c in range(n):
        piv = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        M[rk] = [x / M[rk][c] for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        pivcols.append(c); rk += 1
    for r in range(rk, len(M)):
        assert M[r][n] == 0, "inconsistent linear system"
    sol = {}
    for c in range(n):
        if c not in pivcols:
            sol[unknowns[c]] = Fr(free_values[unknowns[c]])
    for i, c in enumerate(pivcols):
        sol[unknowns[c]] = M[i][n] - sum(M[i][c2] * sol[unknowns[c2]] for c2 in range(n) if c2 not in pivcols)
    return sol, rk


# ----------------------------------------------------------------------------- series in s over Q(i)
def s_mul(a, b, n):
    out = [GQ(0) for _ in range(n)]
    for i, x in enumerate(a[:n]):
        if x.is_zero():
            continue
        for j, y in enumerate(b[:n - i]):
            if not y.is_zero():
                out[i + j] = out[i + j] + x * y
    return out


def s_exp(k, tau0, n):
    """e^{i k tau0 s} to n terms"""
    out = [GQ(1)]
    for j in range(1, n):
        out.append(out[-1] * GQ(0, k * tau0) / j)
    return out


def s_der(a):
    return [a[j] * j for j in range(1, len(a))]


def main(m, tau0=Fr(1), Q0=None, K=None, cx=None):
    """cx: optional dict(Kb=..., Qb0=..., consts={...}) for a complexified datum whose formal conjugates are not
    the complex conjugates (Theorem 2); then the constants are given and the kernel check is skipped."""
    t0 = time.time()
    d = compute(3, verbose=False)
    C3, w11, e03, e12 = d['C3'], d['w11'], d['e03'], d['e12']
    cpoly, Opoly = d['c'], d['O']
    # ---- 3. weights
    wt = {'K0': 1, 'Kb0': -1, 'g0': 1, 'gb0': -1, 'u0': -1, 'ub0': 1}

    def weight(v):
        if v in wt:
            return wt[v]
        base, j = level4.split(v)
        return {'Q': 2, 'Qb': -2}.get(base, 0)

    def poly_weight(p):
        ws = {sum(weight(v) * e for v, e in mono) for mono in p.d}
        assert len(ws) == 1, ws
        return ws.pop()
    cons = [('C3', C3, 2), ('w11', w11, 3), ('e03', e03, 4), ('e03c', cj(e03), 4), ('e12', e12, 4), ('e12c', cj(e12), 4)]
    W = {nm: poly_weight(p) for nm, p, _ in cons}
    print("weights:", W, " (c:", poly_weight(cpoly), " O:", poly_weight(Opoly), ")")

    # ---- 2. the Killing datum
    tau0 = Fr(tau0)
    Q0 = Q0 if Q0 is not None else GQ(Fr(1, 10), Fr(2, 10))
    K = K if K is not None else GQ(1)
    Kbv = cx['Kb'] if cx else K.conj()
    Qb0v = cx['Qb0'] if cx else Q0.conj()
    g = GQ(0, tau0) * K + 2 * Kbv * Q0
    gbv = GQ(0, -tau0) * Kbv + 2 * K * Qb0v
    hFc = 4 * (Q0 * Qb0v) - tau0 * tau0
    assert hFc.b == 0
    hFv = hFc.a
    assert (GQ(hFv) * K - 2 * gbv * Q0 - GQ(0, tau0) * g).is_zero(), "level 2 (g' = i tau g) fails"
    assert (GQ(hFv) * Kbv - 2 * g * Qb0v + GQ(0, tau0) * gbv).is_zero(), "level 2 (conjugate equation) fails"
    env = {'K0': K, 'Kb0': Kbv, 'g0': g, 'gb0': gbv, 'u0': K.inv(), 'ub0': Kbv.inv(), 'hF': GQ(hFv)}
    for j in range(m + 2):
        env[f'Q{j}'] = (GQ(0, 2 * tau0) ** j) * Q0
        env[f'Qb{j}'] = (GQ(0, -2 * tau0) ** j) * Qb0v
    if cx:
        if cx.get('consts') is not None:
            for nm, v in cx['consts'].items():
                env[nm] = G(v)
        else:
            # generic complexified Killing datum: omF, omG chosen, the other constants solved exactly over Q(i)
            env['omF'], env['omG'] = G(cx.get('omF', Fr(3, 10))), G(cx.get('omG', Fr(-1, 5)))

            def solve_cx(polys, unknowns, free):
                rows = []
                for p_ in polys:
                    p0 = p_; a = []
                    for nm in unknowns:
                        a.append(ev(p_.coeff(nm, 1), env)); p0 = p0.coeff(nm, 0)
                    rows.append(a + [GQ(0) - ev(p0, env)])
                n_ = len(unknowns); Mx = [r[:] for r in rows]; piv = []; r0 = 0
                for c_ in range(n_):
                    pr = next((r for r in range(r0, len(Mx)) if not Mx[r][c_].is_zero()), None)
                    if pr is None:
                        continue
                    Mx[r0], Mx[pr] = Mx[pr], Mx[r0]
                    inv = Mx[r0][c_].inv(); Mx[r0] = [x * inv for x in Mx[r0]]
                    for r in range(len(Mx)):
                        if r != r0 and not Mx[r][c_].is_zero():
                            f_ = Mx[r][c_]; Mx[r] = [x - f_ * y for x, y in zip(Mx[r], Mx[r0])]
                    piv.append(c_); r0 += 1
                for r in range(r0, len(Mx)):
                    assert Mx[r][n_].is_zero(), "inconsistent constants system"
                sol = {unknowns[c_]: G(free[unknowns[c_]]) for c_ in range(n_) if c_ not in piv}
                for i, c_ in enumerate(piv):
                    val = Mx[i][n_]
                    for c2 in range(n_):
                        if c2 not in piv:
                            val = val - Mx[i][c2] * sol[unknowns[c2]]
                    sol[unknowns[c_]] = val
                return sol, len(piv)
            sol, _ = solve_cx([C3], ['hFF'], {})
            env.update(sol)
            sol, rk4 = solve_cx([w11, e03, cj(e03), e12, cj(e12)], ['hFFF', 'lFF', 'lFG', 'lGG'],
                                cx.get('free', {'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(2, 5), 'lGG': Fr(1, 2)}))
            env.update(sol)
            print("level-4 constants: rank %d; constants: %s" % (rk4, {nm: str(env[nm]) for nm in names}))
        print("complexified Killing datum: K=%s Kb=%s Q0=%s Qb0=%s tau0=%s g=%s gb=%s hF=%s" % (K, Kbv, Q0, Qb0v, tau0, g, gbv, hFv))
        for nm, p_, _ in cons:
            assert ev(p_, env).is_zero(), nm
        print("exact check: C3 = w11 = e03 = e12 = 0 (and formal conjugates) at the datum: OK")
    else:
        env['omF'], env['omG'] = GQ(Fr(3, 10)), GQ(Fr(-1, 5))
        sol, rk = solve_affine_real([C3], env, ['hFF'], {})
        env['hFF'] = GQ(sol['hFF'])
        sol, rk4 = solve_affine_real([w11, e03, e12], env, ['hFFF', 'lFF', 'lFG', 'lGG'], {'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(2, 5), 'lGG': Fr(1, 2)})
        for nm, v in sol.items():
            env[nm] = GQ(v)
        print("Killing datum p: K=%s, tau0=%s, Q0=%s, g=%s, hF=%s (%s), W0=4 Im(Kb g)=%s" % (
            K, tau0, Q0, g, hFv, "elliptic" if hFv < 0 else "hyperbolic", 4 * (K.conj() * g).b))
        print("constants:", {nm: str(env[nm].a) for nm in names})
        print("rank of the level-4 constraint system in (hFFF,lFF,lFG,lGG): %d (two free constants)" % rk4)
        for nm, p, _ in cons:
            assert ev(p, env).is_zero(), nm
        print("exact check: C3 = w11 = e03 = e12 = 0 at p: OK")
        # uniqueness of the constants given (C0, O0): ranks of the affine maps
        vC = GQ(0); vO = GQ(0)
        envx = dict(env); envx['cval'] = ev(cpoly, env); envx['oval'] = ev(Opoly, env)
        P = dalg.P
        _, r3 = solve_affine_real([cpoly - P.var('cval'), C3], {k: v for k, v in envx.items() if k not in ('omF', 'omG', 'hFF')},
                                  ['omF', 'omG', 'hFF'], {})
        _, r4 = solve_affine_real([Opoly - P.var('oval'), w11, e03, e12],
                                  {k: v for k, v in envx.items() if k not in ('hFFF', 'lFF', 'lFG', 'lGG')},
                                  ['hFFF', 'lFF', 'lFG', 'lGG'], {})
        print("constants determined by (C0, O0) and the equations: rank level 3 = %d (of 3), level 4 = %d (of 4)" % (r3, r4))
        assert r3 == 3 and r4 == 4

    # ---- 4. Jacobian of the prolonged constraints
    n = m + 1
    gens = ['K0', 'Kb0', 'g0', 'gb0'] + [f'Q{j}' for j in range(5)] + [f'Qb{j}' for j in range(5)] + list(names)
    grads = {nm: grad(p, env, gens) for nm, p, _ in cons}
    gi = {v: k for k, v in enumerate(gens)}
    E = {k: s_exp(k, tau0, n) for k in range(-8, 9)}
    K0s = [K * x for x in E[1]]; Kb0s = [Kbv * x for x in E[-1]]
    g0s = [g * x for x in E[1]]; gb0s = [gbv * x for x in E[-1]]
    Q0s = [Q0 * x for x in E[2]]; Qb0s = [Qb0v * x for x in E[-2]]
    zero = [GQ(0)] * n

    def column(dK, dKb, dg, dgb, dQ, dQb, dc):
        """dQ, dQb: series (lists of length n); dc: dict of constant variations.  Returns the Jacobian column."""
        dhF = dc.get('hF', GQ(0))
        a = [[dK], [dKb], [dg], [dgb]]            # coefficient lists of dK, dKb, dg, dgb
        for k in range(n - 1):
            cur = [x + [GQ(0)] * (n - len(x)) for x in a]
            r1 = cur[2][k] - 2 * s_mul(Kb0s, dQ, k + 1)[k] - 2 * s_mul(Q0s, cur[1], k + 1)[k]
            r2 = cur[3][k] - 2 * s_mul(K0s, dQb, k + 1)[k] - 2 * s_mul(Qb0s, cur[0], k + 1)[k]
            r3 = dhF * K0s[k] + GQ(hFv) * cur[0][k] - 2 * s_mul(gb0s, dQ, k + 1)[k] - 2 * s_mul(Q0s, cur[3], k + 1)[k]
            r4 = dhF * Kb0s[k] + GQ(hFv) * cur[1][k] - 2 * s_mul(g0s, dQb, k + 1)[k] - 2 * s_mul(Qb0s, cur[2], k + 1)[k]
            for lst, r in zip(a, (r1, r2, r3, r4)):
                lst.append(r / (k + 1))
        dKs, dKbs, dgs, dgbs = a
        dQj = [dQ]; dQbj = [dQb]
        for j in range(4):
            dQj.append(s_der(dQj[-1]) + [GQ(0)]); dQbj.append(s_der(dQbj[-1]) + [GQ(0)])
        col = []
        for nm, p, r in cons:
            gr = grads[nm]; w = W[nm]
            tot = [GQ(0)] * n
            def addterm(v, wv, ser):
                cf = gr[gi[v]]
                if cf.is_zero():
                    return
                pr = s_mul(E[w - wv], ser, n)
                for i in range(n):
                    tot[i] = tot[i] + cf * pr[i]
            addterm('K0', 1, dKs); addterm('Kb0', -1, dKbs); addterm('g0', 1, dgs); addterm('gb0', -1, dgbs)
            for j in range(5):
                addterm(f'Q{j}', 2, dQj[j]); addterm(f'Qb{j}', -2, dQbj[j])
            for cn in names:
                if cn in dc:
                    addterm(cn, 0, [dc[cn]] + [GQ(0)] * (n - 1))
            col += tot[:m - r + 1]
        return col

    cols = []
    one = GQ(1)
    cols.append(column(one, GQ(0), GQ(0), GQ(0), zero, zero, {}))
    cols.append(column(GQ(0), one, GQ(0), GQ(0), zero, zero, {}))
    cols.append(column(GQ(0), GQ(0), one, GQ(0), zero, zero, {}))
    cols.append(column(GQ(0), GQ(0), GQ(0), one, zero, zero, {}))
    fact = 1
    for k in range(n):
        if k > 0:
            fact *= k
        mono = [GQ(0)] * n; mono[k] = GQ(Fr(1, fact))
        cols.append(column(GQ(0), GQ(0), GQ(0), GQ(0), mono, zero, {}))
        cols.append(column(GQ(0), GQ(0), GQ(0), GQ(0), zero, mono, {}))
    for cn in names:
        cols.append(column(GQ(0), GQ(0), GQ(0), GQ(0), zero, zero, {cn: one}))
    rows = [list(r) for r in zip(*cols)]
    ncols = len(cols)
    assert ncols == 2 * m + 14
    rk = rank_exact(rows)
    print("jet order m = %d: Jacobian %d x %d, exact rank %d, dim J_m - 9 = %d   [%s]  (%.0fs)" % (
        m, len(rows), ncols, rk, ncols - 9, "EQUAL" if rk == ncols - 9 else "not equal", time.time() - t0))

    main.last = dict(cols=cols, env=env, n=n, tau0=tau0)
    if cx and cx.get('symsplit'):
        # splitting of the kernel under the stellarator-symmetry involution on tangent vectors:
        #   K <-> Kb,  g <-> -gb,  Q_j <-> (-1)^(j+1) Qb_j,  omG -> -omG, lFG -> -lFG   (the datum must be fixed by it)
        def comb(pairs):
            v = [GQ(0)] * len(cols[0])
            for idx_, cf in pairs:
                v = [a + cf * b for a, b in zip(v, cols[idx_])]
            return v
        icn = {cn: 4 + 2 * n + k for k, cn in enumerate(names)}
        plus = [comb([(0, 1), (1, 1)]), comb([(2, 1), (3, -1)])]
        minus = [comb([(0, 1), (1, -1)]), comb([(2, 1), (3, 1)])]
        for j in range(n):
            sgn = 1 if (j + 1) % 2 == 0 else -1
            plus.append(comb([(4 + 2 * j, 1), (5 + 2 * j, sgn)]))
            minus.append(comb([(4 + 2 * j, 1), (5 + 2 * j, -sgn)]))
        for cn in names:
            (minus if cn in ('omG', 'lFG') else plus).append(cols[icn[cn]])
        rp = rank_exact([list(r) for r in zip(*plus)]); rm = rank_exact([list(r) for r in zip(*minus)])
        print("symmetric tangent vectors: %d, rank %d -> kernel %d (symmetric Killing directions: 5)" % (len(plus), rp, len(plus) - rp))
        print("antisymmetric tangent vectors: %d, rank %d -> kernel %d (antisymmetric Killing directions: 4)" % (len(minus), rm, len(minus) - rm))
    if cx:
        return rk, ncols
    # ---- 6. consistency: the nine Killing tangent directions lie in the kernel (exact)
    def apply(vec):
        return [sum((r[c] * vec[c] for c in range(ncols) if not vec[c].is_zero()), GQ(0)) for r in rows]
    iQ = lambda j: 4 + 2 * j
    iQb = lambda j: 5 + 2 * j
    icon = {cn: 4 + 2 * n + k for k, cn in enumerate(names)}
    kap0 = K * K.conj()                       # kappa0^2 (rational); directions below need no square root
    base = {}
    # phase rotation
    v = [GQ(0)] * ncols
    v[0], v[1], v[2], v[3] = IM * K, -IM * K.conj(), IM * g, -IM * g.conj()
    for j in range(n):
        v[iQ(j)] = 2 * IM * env[f'Q{j}']; v[iQb(j)] = -2 * IM * env[f'Qb{j}']
    assert all(x.is_zero() for x in apply(v)), "phase direction not in kernel"
    # d/d(log kappa0)
    v = [GQ(0)] * ncols
    v[0], v[1], v[2], v[3] = K, K.conj(), g, g.conj()
    base['kappa0'] = v
    # d/d tau0  (Q_j = (2 i tau0)^j Q0:  dQ_j = j (2i) (2 i tau0)^(j-1) Q0)
    v = [GQ(0)] * ncols
    v[2], v[3] = IM * K, -IM * K.conj()
    for j in range(1, n):
        v[iQ(j)] = GQ(j) * (2 * IM) * (GQ(0, 2 * tau0) ** (j - 1)) * Q0
        v[iQb(j)] = v[iQ(j)].conj()
    v[icon['hF']] = GQ(-2 * tau0)
    base['tau0'] = v
    # d/d Q0 in the directions eps = 1 and eps = i
    for nm_, eps in (('ReQ0', GQ(1)), ('ImQ0', IM)):
        v = [GQ(0)] * ncols
        v[2], v[3] = 2 * K.conj() * eps, 2 * K * eps.conj()
        for j in range(n):
            v[iQ(j)] = (GQ(0, 2 * tau0) ** j) * eps; v[iQb(j)] = v[iQ(j)].conj()
        v[icon['hF']] = GQ(8 * (Q0.conj() * eps).a)   # hF = 4 Q0 Qb0 - tau0^2
        base[nm_] = v
    other = [cn for cn in names if cn != 'hF']
    Jc = [[r[icon[cn]] for cn in other] for r in rows]
    rkc = rank_exact(Jc)
    assert rkc == 3, rkc                       # 7 remaining constants, 4 free directions
    for nm_, v in base.items():
        rhs = apply(v)
        aug = [jr + [x] for jr, x in zip(Jc, rhs)]
        assert rank_exact(aug) == rkc, "Killing direction %s is not in the kernel" % nm_
    print("kernel check: phase, kappa0, tau0, Re Q0, Im Q0 directions (with adjusted constants) and 4 free "
          "constant directions lie in the kernel: OK (9 = dim of kernel)" if rk == ncols - 9 else "kernel check passed")
    return rk, ncols


if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    which = sys.argv[2] if len(sys.argv) > 2 else 'p0'
    if which == 'p0':            # the datum of Theorem 5 (helical, elliptic)
        main(m)
    elif which == 'p1':          # another helical elliptic datum
        main(m, tau0=Fr(3, 2), Q0=GQ(Fr(-1, 4), Fr(1, 3)), K=GQ(Fr(2, 3), Fr(1, 2)))
    elif which == 'axi':         # axisymmetric (tau0 = 0), hyperbolic axis circle
        main(m, tau0=Fr(0), Q0=GQ(Fr(1, 10), Fr(2, 10)))
    elif which == 'hyp':         # helical with hyperbolic axis (4|Q0|^2 > tau0^2)
        main(m, tau0=Fr(1, 2), Q0=GQ(Fr(1, 2), Fr(1, 3)))
    elif which == 'cx2':         # a generic complexified Killing datum with closed axis (tau0 = 0) and hF < 0
        main(m, tau0=Fr(0), Q0=GQ(Fr(-1, 2), Fr(1, 3)), K=GQ(1), cx=dict(Kb=GQ(1), Qb0=GQ(Fr(1, 2), Fr(1, 3)), consts=None))
    elif which == 'cx3':         # another one, with different free constants and Kb != K
        main(m, tau0=Fr(0), Q0=GQ(Fr(-2, 3), Fr(1, 5)), K=GQ(1), cx=dict(Kb=GQ(Fr(3, 2)), Qb0=GQ(Fr(2, 3), Fr(1, 5)), consts=None,
                                                                    omF=Fr(-2, 7), omG=Fr(5, 9)))
    elif which == 'cx4':         # complexified datum with tau0 != 0 and Qb0 = -conj(Q0)
        main(m, tau0=Fr(1, 3), Q0=GQ(Fr(-1, 2), Fr(1, 3)), K=GQ(1), cx=dict(Kb=GQ(1), Qb0=GQ(Fr(1, 2), Fr(1, 3)), consts=None))
    elif which == 'cx':          # the complexified Killing datum of Theorem 2: closed circular axis, hF = -1 < 0
        main(m, tau0=Fr(0), Q0=GQ(Fr(-1, 2)), K=GQ(1), cx=dict(Kb=GQ(1), Qb0=GQ(Fr(1, 2)), consts=dict(
            hFF=Fr(3, 2), omF=Fr(3, 2), omG=Fr(0), hFFF=Fr(-39, 4), lFF=Fr(9, 2), lFG=Fr(0), lGG=Fr(3, 4))))
