# Last updated 2026-11-21 15:40 by the referee of X39 (Claude Opus 5.5)
"""X39 referee: independent checks of the frozen canonical model (CF) of X39 `structure.md` Sec. 2-4b,
`finite_presentation.md` and the last section of `allstage_work.md`.

Written from scratch by the X39 referee (Claude Opus 5.5), 2026-11-21; no X39 code is used. Two parts.

Part 1 (symbolic, sympy; h, g, s, alpha symbols): for m = 2..MMAX, reduce pi(op D_m), pi(op C_m), pi(op B_m),
  pi(op A_m) modulo span(A, B, C, D, p) of the target degree (p_j = z (x^2+y^2) Re(x+iy)^j) and read the coefficient
  of p. X39's (D): x -> beta, xx -> 2 m beta, yy -> -6 m g P; yz, zz, Q = g d_xx + v d_yy, R = (d_xx+d_yy)^2 -> 0;
  A, B, C -> 0 always. Also p_m not in I_m.  (pi deletes z-free terms.)

Part 2 (exact rational, python-flint; DUAL-POLYNOMIAL formulation: a functional is a polynomial in (xi, eta, zeta)
  with coefficients lambda_abc / (a! b! c!), so lifting by a constant-coefficient operator is polynomial
  multiplication): minimal graded generator counts of the annihilator tower K (stages >= 9) over
  k[q, r, w] (q = g xi^2 + v eta^2, r = (xi^2+eta^2)^2, w = zeta^2) and over k[q, r, w, eta zeta], at several
  parameter points, and on h = s (X39: not finitely generated there; new generators should appear forever).

usage: python swarm/X39/review/ref_frozen.py [MMAX [LMAX]]     (defaults 12, 30)
"""
import sys
import time
import random
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp
from flint import fmpq_mat, fmpq

T0 = time.time()
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 30

# ------------------------------------------------------------------ Part 1
x, y, z, h, g, s, al = sp.symbols('x y z h g s alpha')
H, P, v = h + 2 * s, 5 * h + 4 * s, g - 4 * h + 4 * s
E, beta, t = (s - h) * P, 3 * P * v, 36 * h * (2 * h + s)
r2 = x ** 2 + y ** 2


def Re(j):
    return sp.expand(sp.re(sp.expand((x + sp.I * y) ** j))) if j >= 0 else 0


def Im(j):
    return sp.expand(sp.im(sp.expand((x + sp.I * y) ** j))) if j >= 0 else 0


# sympy's re/im need real symbols
x, y = sp.symbols('x y', real=True)
r2 = x ** 2 + y ** 2


def cf(m):
    c = (4 * al + 30 * E + (m - 3) * beta) / (m + 1)
    A = z * Re(m + 2)
    B = z * x ** (m + 2)
    C = -2 * H * z * r2 * Re(m) + z ** 2 * Im(m + 1)
    D = z * (t * y ** 2 * Re(m) + c * r2 * Re(m)) - 6 * H * z ** 2 * y * Re(m) + z ** 3 * Re(m)
    p = z * r2 * Re(m)
    return [sp.expand(e) for e in (A, B, C, D)], sp.expand(p)


def pi(e):
    e = sp.Poly(sp.expand(e), x, y, z)
    return sum((c * x ** a * y ** b * z ** cc for (a, b, cc), c in e.terms() if cc > 0), sp.Integer(0))


OPS = {'x': (1, lambda e: sp.diff(e, x)), 'xx': (2, lambda e: sp.diff(e, x, 2)), 'yy': (2, lambda e: sp.diff(e, y, 2)),
       'yz': (2, lambda e: sp.diff(e, y, z)), 'zz': (2, lambda e: sp.diff(e, z, 2)),
       'Q': (2, lambda e: g * sp.diff(e, x, 2) + v * sp.diff(e, y, 2)),
       'R': (4, lambda e: sp.diff(e, x, 4) + 2 * sp.diff(e, x, 2, y, 2) + sp.diff(e, y, 4))}


def reduce_p(target, m_lo):
    """coefficients (a, b, c, d, e) with target = a A + b B + c C + d D + e p at m_lo; None if impossible"""
    (A, B, C, D), p = cf(m_lo)
    cs = sp.symbols('k0:5')
    expr = sp.expand(target - sum(k * col for k, col in zip(cs, (A, B, C, D, p))))
    eqs = sp.Poly(expr, x, y, z).coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    if not sol:
        return None
    return [sp.factor(sol[0].get(k, k)) for k in cs]


def part1():
    want = {'x': lambda m: beta, 'xx': lambda m: 2 * m * beta, 'yy': lambda m: -6 * m * g * P,
            'yz': lambda m: 0, 'zz': lambda m: 0, 'Q': lambda m: 0, 'R': lambda m: 0}
    ok = True
    for m in range(2, MMAX + 1):
        (A, B, C, D), p = cf(m)
        # p_m not in I_m
        assert reduce_p(p, m) is not None
        cs = sp.symbols('k0:4')
        expr = sp.expand(p - sum(k * col for k, col in zip(cs, (A, B, C, D))))
        assert not sp.solve(sp.Poly(expr, x, y, z).coeffs(), cs, dict=True), 'p_m in I_m'
        line = []
        for name, (deg, op) in OPS.items():
            lo = m - deg
            if lo < 2:
                continue
            for lab, col in zip('ABCD', (A, B, C, D)):
                co = reduce_p(pi(op(col)), lo)
                assert co is not None, ('not in I + p', name, lab, m)
                pc = sp.simplify(co[4] - (want[name](m) if lab == 'D' else 0))
                if pc != 0:
                    ok = False
                    print('MISMATCH m=%d op=%s col=%s p-coefficient %s' % (m, name, lab, sp.factor(co[4])), flush=True)
            line.append(name)
        print('part 1: m=%d checked ops %s (%.1fs)' % (m, ','.join(line), time.time() - T0), flush=True)
    print('PART 1', 'PASS' if ok else 'FAIL', flush=True)
    return ok


# ------------------------------------------------------------------ Part 2 (dual polynomials)
def cf_rat(m, hh, gg, ss, alpha):
    """CF columns at a rational point as dicts {(a,b,c): Fraction}; s = 0 not used here"""
    HH, PP, vv = hh + 2 * ss, 5 * hh + 4 * ss, gg - 4 * hh + 4 * ss
    EE, bb, tt = (ss - hh) * PP, 3 * PP * vv, 36 * hh * (2 * hh + ss)
    c = (4 * alpha + 30 * EE + (m - 3) * bb) / (m + 1)

    def reim(n, imag):
        return {(n - j, j): Fr(comb(n, j) * (-1) ** (j // 2)) for j in range(n + 1) if j % 2 == int(imag)}

    def mul2(p, q):
        r = {}
        for (a, b), u in p.items():
            for (cc, d), w in q.items():
                r[(a + cc, b + d)] = r.get((a + cc, b + d), 0) + u * w
        return r

    rr2 = {(2, 0): Fr(1), (0, 2): Fr(1)}
    Rm = reim(m, False)
    cols = [{}, {}, {}, {}]
    for (a, b), u in reim(m + 2, False).items():
        cols[0][(a, b, 1)] = u
    cols[1][(m + 2, 0, 1)] = Fr(1)
    for (a, b), u in mul2(rr2, Rm).items():
        cols[2][(a, b, 1)] = cols[2].get((a, b, 1), 0) - 2 * HH * u
        cols[3][(a, b, 1)] = cols[3].get((a, b, 1), 0) + c * u
    for (a, b), u in reim(m + 1, True).items():
        cols[2][(a, b, 2)] = cols[2].get((a, b, 2), 0) + u
    for (a, b), u in mul2({(0, 2): Fr(1)}, Rm).items():
        cols[3][(a, b, 1)] = cols[3].get((a, b, 1), 0) + tt * u
    for (a, b), u in mul2({(0, 1): Fr(1)}, Rm).items():
        cols[3][(a, b, 2)] = cols[3].get((a, b, 2), 0) - 6 * HH * u
    for (a, b), u in Rm.items():
        cols[3][(a, b, 3)] = cols[3].get((a, b, 3), 0) + u
    return cols


def vmons(d):
    """dual monomials xi^a eta^b zeta^c of degree d with c >= 1 and b + c odd"""
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)
            if d - a - b >= 1 and (b + d - a - b) % 2 == 1]


def kernel_dual(d, cols):
    """annihilator K_d as a list of dual polynomials {(a,b,c): Fraction}; pairing <p, col> = sum a!b!c! p_abc col_abc"""
    ms = vmons(d)
    M = fmpq_mat(4, len(ms))
    for i, col in enumerate(cols):
        for j, mm in enumerate(ms):
            cval = col.get(mm, 0)
            if cval:
                w = factorial(mm[0]) * factorial(mm[1]) * factorial(mm[2]) * Fr(cval)
                M[i, j] = fmpq(w.numerator, w.denominator)
    assert M.rank() == 4
    R, rk = M.rref()
    piv = [next(j for j in range(len(ms)) if R[i, j] != 0) for i in range(rk)]
    out = []
    for f in range(len(ms)):
        if f in piv:
            continue
        vec = {ms[f]: Fr(1)}
        for i, p in enumerate(piv):
            if R[i, f] != 0:
                vec[ms[p]] = -Fr(str(R[i, f]))
        out.append(vec)
    return out, ms


def pmul(p, q):
    r = {}
    for m1, a in p.items():
        for m2, b in q.items():
            k = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            r[k] = r.get(k, 0) + a * b
    return {k: c for k, c in r.items() if c}


def rank_of(vecs, ms):
    if not vecs:
        return 0
    idx = {mm: j for j, mm in enumerate(ms)}
    M = fmpq_mat(len(vecs), len(ms))
    for i, vv in enumerate(vecs):
        for mm, c in vv.items():
            M[i, idx[mm]] = fmpq(c.numerator, c.denominator)
    return M.rank()


def gens(hh, gg, ss, alpha, with_yz, Lmax):
    vv = gg - 4 * hh + 4 * ss
    q = {(2, 0, 0): Fr(gg), (0, 2, 0): Fr(vv)}
    rring = {(4, 0, 0): Fr(1), (2, 2, 0): Fr(2), (0, 4, 0): Fr(1)}
    w = {(0, 0, 2): Fr(1)}
    yz = {(0, 1, 1): Fr(1)}
    ring = [(q, 2), (rring, 4), (w, 2)] + ([(yz, 2)] if with_yz else [])
    K, MS, new = {}, {}, {}
    for L in range(9, Lmax + 1):
        d = L - 4
        K[d], MS[d] = kernel_dual(d, cf_rat(L - 7, hh, gg, ss, alpha))
        prods = []
        for el, dg in ring:
            if d - dg in K:
                for kk in K[d - dg]:
                    prods.append(pmul(el, kk))
        # every product must lie in K_d (the ring preserves the annihilator)
        assert rank_of(K[d] + prods, MS[d]) == len(K[d]), ('ring does not preserve K', L)
        new[L] = len(K[d]) - rank_of(prods, MS[d])
    return new


def part2():
    pts = [((2, 3, 5), 7), ((3, -7, 2), Fr(-5, 3)), ((-1, 6, 4), 11), ((5, 2, -3), Fr(1, 2)), ((4, 3, -5), 1),
           ((2, 4, 1), 3)]
    ok = True
    for (hh, gg, ss), alpha in pts:
        hh, gg, ss, alpha = Fr(hh), Fr(gg), Fr(ss), Fr(alpha)
        for yzflag in (False, True):
            new = gens(hh, gg, ss, alpha, yzflag, LMAX)
            tot = sum(new.values())
            late = {L: n for L, n in new.items() if L > 14 and n}
            print('part 2: (h,g,s,alpha)=(%s,%s,%s,%s) ring %s: new generators by stage %s; total %d; after stage 14: %s'
                  ' (%.1fs)' % (hh, gg, ss, alpha, 'Q,R,zz,yz' if yzflag else 'Q,R,zz',
                                {L: n for L, n in new.items() if n}, tot, late or 'none', time.time() - T0), flush=True)
            ok &= not late
    # h = s: X39 proves non-finite generation (allstage_work.md, last section); new generators must keep appearing
    for (hh, gg), alpha in (((2, 3), 7), ((-3, 5), Fr(2, 7))):
        hh, gg, alpha = Fr(hh), Fr(gg), Fr(alpha)
        for yzflag in (False, True):
            new = gens(hh, gg, hh, alpha, yzflag, LMAX)
            print('part 2, h = s: (h,g)=(%s,%s) ring %s: new generators by stage %s' %
                  (hh, gg, 'Q,R,zz,yz' if yzflag else 'Q,R,zz', {L: n for L, n in new.items() if n}), flush=True)
            ok &= sum(n for L, n in new.items() if L > 20) > 0      # new generators keep appearing
    print('PART 2', 'PASS' if ok else 'FAIL (see lines)', flush=True)
    return ok


if __name__ == '__main__':
    a = part1()
    b = part2()
    print('ALL', 'PASS' if a and b else 'FAIL', '(%.1fs)' % (time.time() - T0), flush=True)
