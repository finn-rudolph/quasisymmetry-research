"""Second, independent route: the full matrix of the truncated system T_d (E1 of degree <= d, E2..E4 of degree <= d-1,
unknowns of degree <= d), integer n, exact linear algebra over a number field K, by blowing K up to Q (flint fmpq_mat
ranks).  dim_K of the admissible (c0, c1) = dim of the projection of ker T_d to (p00, p01)
  = 2 - rank(M) + rank(M without the columns p00, p01).
Generic points: K = Q(i), random rational alpha..delta and higher harmonic coefficients.
Exceptional points: K = Q(i)[beta]/(irreducible factor of n^2 q_n(beta^2)), alpha = gamma = 0, delta = delta(beta)
(covers all conjugate roots at once)."""
import random
import sys
import time
import sympy as sp
from flint import fmpq_mat, fmpq
from fps import x, z, m, al, be, ga, de, harmonic_f, equations, unknowns

I = sp.I


def to_fmpq(r):
    assert isinstance(r, sp.Rational), r
    return fmpq(int(r.p), int(r.q))


def field(minpoly):
    """returns (k, reduce(expr) -> list of k Gaussian rationals, powers of the companion matrix)"""
    if minpoly is None:
        return 1, (lambda e: [sp.expand(e)]), [sp.eye(1)]
    P = sp.Poly(minpoly, be)
    P = P.monic()
    k = P.degree()
    C = sp.zeros(k, k)
    for j in range(k - 1):
        C[j + 1, j] = 1
    cs = P.all_coeffs()[::-1]           # c0 .. ck (ck = 1)
    for j in range(k):
        C[j, k - 1] = -cs[j]
    pw = [sp.eye(k)]
    for _ in range(k - 1):
        pw.append(pw[-1] * C)

    def red(e):
        r = sp.Poly(sp.expand(e), be, domain=sp.QQ_I).rem(sp.Poly(P.as_expr(), be, domain=sp.QQ_I))
        co = [r.coeff_monomial(be**j) for j in range(k)]
        return [sp.expand(c) for c in co]
    return k, red, pw


def blow(entry, k, red, pw):
    """8x8 (2k x 2k) rational matrix of multiplication by entry on (Re x_0..x_{k-1}, Im x_0..x_{k-1})"""
    co = red(entry)
    Re = sp.zeros(k, k)
    Im = sp.zeros(k, k)
    for j, c in enumerate(co):
        cr, ci = sp.re(c), sp.im(c)
        assert isinstance(cr, sp.Rational) and isinstance(ci, sp.Rational), c
        if cr != 0:
            Re += cr * pw[j]
        if ci != 0:
            Im += ci * pw[j]
    return Re, Im


def ranks(d, f, nval, minpoly=None):
    U, E = equations(d, f, d1=d, mval=I * nval)
    ulist = list(U.values())
    idx = {u: j for j, u in enumerate(ulist)}
    S = [idx[U[('p', 0, 0)]], idx[U[('p', 0, 1)]]]
    rows = []
    for eq in ('E1', 'E2', 'E3', 'E4'):
        for mon, e in E[eq].items():
            e = sp.expand(e)
            row = {}
            for u in e.free_symbols & set(ulist):
                row[idx[u]] = e.coeff(u)
            rest = sp.expand(e - sum(c * u for u, c in zip([ulist[j] for j in row], row.values())))
            assert rest == 0, rest
            rows.append(row)
    k, red, pw = field(minpoly)
    N, Ne = len(ulist), len(rows)
    B = 2 * k
    Mfull = fmpq_mat(Ne * B, N * B)
    for i, row in enumerate(rows):
        for j, c in row.items():
            Re, Im = blow(c, k, red, pw)
            for a in range(k):
                for b in range(k):
                    if Re[a, b] != 0:
                        q = to_fmpq(Re[a, b])
                        Mfull[i * B + a, j * B + b] = q
                        Mfull[i * B + k + a, j * B + k + b] = q
                    if Im[a, b] != 0:
                        q = to_fmpq(Im[a, b])
                        Mfull[i * B + a, j * B + k + b] = -q
                        Mfull[i * B + k + a, j * B + b] = q
    keep = [j for j in range(N) if j not in S]
    Mred = fmpq_mat(Ne * B, len(keep) * B)
    for jj, j in enumerate(keep):
        for r in range(Ne * B):
            for b in range(B):
                v = Mfull[r, j * B + b]
                if v != 0:
                    Mred[r, jj * B + b] = v
    rk, rk2 = Mfull.rank(), Mred.rank()
    assert rk % B == 0 and rk2 % B == 0
    rk, rk2 = rk // B, rk2 // B
    return {'N': N, 'Neq': Ne, 'rank': rk, 'ker': N - rk, 'proj_c0c1': 2 - rk + rk2}


def rnd():
    return sp.Rational(random.randint(-9, 9), random.randint(1, 7))


if __name__ == '__main__':
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    mode = sys.argv[1] if len(sys.argv) > 1 else 'generic'
    t0 = time.time()
    if mode == 'generic':
        ns = [1, -1, 2, -2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, -7, 15, 20, 31, 50, 100]
        for trial in range(2):
            pars = {al: rnd(), be: rnd(), ga: rnd(), de: rnd()}
            fsym, free = harmonic_f(7)
            pars.update({s: rnd() for s in free})
            f = sp.expand(fsym.subs(pars))
            print('parameters', {str(k): v for k, v in pars.items()}, flush=True)
            for nv in ns:
                out = []
                for d in (2, 3, 4, 5, 6):
                    if d == 6 and abs(nv) > 12:
                        continue
                    r = ranks(d, f, nv)
                    out.append((d, r['proj_c0c1'], r['ker']))
                print(f'  n={nv:4d}: (d, dim admissible (c0,c1), dim ker T_d) = {out}   [{time.time() - t0:.0f}s]', flush=True)
        # special: alpha = beta = 0 (pure octupole), and gamma = delta = 0
        for pars in ({al: 0, be: 0, ga: rnd(), de: rnd()}, {al: rnd(), be: rnd(), ga: 0, de: 0}, {al: 0, be: rnd(), ga: 0, de: rnd()}):
            fsym, free = harmonic_f(6)
            pars.update({s: rnd() for s in free})
            f = sp.expand(fsym.subs(pars))
            print('parameters', {str(k): v for k, v in pars.items()}, flush=True)
            for nv in (1, 2, 3, 4, 5):
                out = [(d, ranks(d, f, nv)['proj_c0c1']) for d in (3, 4, 5)]
                print(f'  n={nv}: {out}', flush=True)
    elif mode == 'exc':
        ns = [int(a) for a in sys.argv[3].split(',')] if len(sys.argv) > 3 else [4, 5, 6, 7]
        dmax = int(sys.argv[4]) if len(sys.argv) > 4 else 6
        for nv in ns:
            Q = sp.expand(nv**2 * (62208 * be**4 / nv**2 - 288 * (nv**2 - 4) * be**2 + 2 * nv**4))
            facs = sp.factor_list(Q, gaussian=True)[1]
            print(f'n={nv}: n^2 q_n(beta^2) = {Q}; factors over Q(i): {facs}', flush=True)
            dexc = -be * (54 * be**2 / sp.Integer(nv)**2 + (2 * nv**2 + 5) / sp.Integer(4))
            fsym, free = harmonic_f(dmax + 1)
            for trial in range(2):
                pars = {al: 0, ga: 0, de: dexc}
                pars.update({s: rnd() for s in free})
                f = sp.expand(fsym.subs(pars))
                for fac, _ in facs:
                    out = []
                    for d in range(3, dmax + 1):
                        r = ranks(d, f, nv, minpoly=fac)
                        out.append((d, r['proj_c0c1'], r['ker']))
                    print(f'  eps={[pars[s] for s in free]} factor {fac}: (d, dim_K admissible (c0,c1), dim_K ker) = {out}'
                          f'   [{time.time() - t0:.0f}s]', flush=True)
    print(f'time {time.time() - t0:.1f}s')
