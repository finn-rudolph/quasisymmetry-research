"""Referee's independent check of M36's stage-9 certificate (no import of jetsys / jetlib / cert9 for Parts A, B).
Polynomials: FLINT fmpq_mpoly in (x, y, z), exact rationals.
Part A: the stored jet (decimal strings read as exact rationals): all equations of guide Def. 4.1 at stage 9, the
        coefficients of [Phi]_d (d <= 5), W(0) = det(grad F, grad G, B)(0), S(0), second jet, Hess_perp psi.
Part B: guide Prop. 4.2 at B0 = u0 = e_z, levels n = 3..9, exactly: rank A_n; the explicit functionals
        S' = div b + d_z d - d_z lap, C' = Lap(d_z e + b_z) - 2 d_z^2 lap annihilate A_n and span coker A_n;
        identities u.grad|B|^2 = B.grad(u.B - 1) + B.[u,B] and div[u,B] = u.grad(div B) - B.grad(div u) on random polys.
usage: ind36.py jet.json [jet2.json ...]"""
import sys, json, random
from fractions import Fraction
import mpmath as mp
from flint import fmpq, fmpq_mpoly_ctx, fmpz_mat, fmpq_mat

mp.mp.dps = 80
ctx = fmpq_mpoly_ctx.get(('x', 'y', 'z'), 'deglex')
ZERO = ctx.from_dict({})
ONE = ctx.from_dict({(0, 0, 0): 1})


def poly(d):
    return ctx.from_dict({m: c for m, c in d.items() if c != 0}) if d else ZERO


def trunc(p, dmax):
    return poly({m: c for m, c in p.to_dict().items() if sum(m) <= dmax})


def hom(p, d):
    return {m: c for m, c in p.to_dict().items() if sum(m) == d}


def D(p, i):
    return p.derivative(i)


def lapl(p):
    return D(D(p, 0), 0) + D(D(p, 1), 1) + D(D(p, 2), 2)


def system(chi, u, L):
    """the polynomials of Def. 4.1 (truncated as there): lap, div, br[3], dot"""
    B = [D(chi, i) for i in range(3)]
    lap = lapl(chi)
    div = D(u[0], 0) + D(u[1], 1) + D(u[2], 2)
    br = []
    for i in range(3):
        t = ZERO
        for k in range(3):
            t = t + u[k] * D(B[i], k) - B[k] * D(u[i], k)
        br.append(trunc(t, L - 2))
    dot = trunc(u[0] * B[0] + u[1] * B[1] + u[2] * B[2] - ONE, L - 1)
    return lap, trunc(div, L - 2), br, dot


def phi(chi, u, dmax):
    B = [D(chi, i) for i in range(3)]
    F = B[0] * B[0] + B[1] * B[1] + B[2] * B[2]
    UF = u[0] * D(F, 0) + u[1] * D(F, 1) + u[2] * D(F, 2)
    return trunc(lapl(trunc(UF, dmax + 2)), dmax)


def at0(p):
    return p.to_dict().get((0, 0, 0), fmpq(0))


def mpq(q):
    q = fmpq(q)
    return mp.mpf(int(q.p)) / mp.mpf(int(q.q))


def mx(p):
    vals = [abs(mpq(c)) for c in p.to_dict().values()]
    return max(vals) if vals else mp.mpf(0)


def toq(s):
    f = Fraction(s)
    return fmpq(f.numerator, f.denominator)


def partA(path):
    d = json.load(open(path))
    L = d['L']
    key = lambda s: tuple(int(v) for v in s.split(','))
    chi = poly({key(k): toq(v) for k, v in d['chi'].items()})
    u = [poly({key(k): toq(v) for k, v in c.items()}) for c in d['u']]
    assert chi.total_degree() <= L and max(c.total_degree() for c in u) <= L - 1
    # monomial counts: chi degree 1..L, u degree 0..L-1 (all present in the file)
    assert len(d['chi']) == sum((k + 1) * (k + 2) // 2 for k in range(1, L + 1))
    lap, div, br, dot = system(chi, u, L)
    print('== %s (stage %d, decimal centre read as exact rationals)' % (path, L))
    print('  max |coeff|: Lap chi %s, div u %s, [u,B] %s, u.B-1 %s'
          % tuple(mp.nstr(v, 3) for v in (mx(lap), mx(div), max(mx(b) for b in br), mx(dot))))
    ph = phi(chi, u, 5)
    print('  [Phi]_d, d <= 5: max |coeff| %s' % mp.nstr(mx(ph), 3))
    B = [D(chi, i) for i in range(3)]
    F = B[0] ** 2 + B[1] ** 2 + B[2] ** 2
    G = B[0] * D(F, 0) + B[1] * D(F, 1) + B[2] * D(F, 2)
    gF = [at0(D(F, i)) for i in range(3)]; gG = [at0(D(G, i)) for i in range(3)]; B0 = [at0(b) for b in B]
    M = fmpq_mat(3, 3, gF + gG + B0)
    W0 = M.det()
    H = [[at0(D(B[i], j)) for j in range(3)] for i in range(3)]
    Du = [[at0(D(u[i], j)) for j in range(3)] for i in range(3)]
    print('  1-jet: B(0) = %s, u(0) = %s' % ([str(v) for v in B0], [str(at0(c)) for c in u]))
    print('  Hess chi(0) e_z = %s, grad u(0) e_z = %s, grad u(0)^T e_z = %s'
          % ([mp.nstr(mpq(H[i][2]), 3) for i in range(3)], [mp.nstr(mpq(Du[i][2]), 3) for i in range(3)], [mp.nstr(mpq(Du[2][j]), 3) for j in range(3)]))
    P, T, u11, u12, u21 = H[1][1], -H[0][1], Du[0][0], Du[0][1], Du[1][0]
    c012 = chi.to_dict().get((0, 1, 2), fmpq(0))
    print('  P = %s, T = %s, u11 = %s, u12 = %s, u21 = %s' % tuple(mp.nstr(mpq(v), 20) for v in (P, T, u11, u12, u21)))
    print('  W(0) = det(grad F, grad G, B) = %s;  -8T + 8 chi_012 = %s;  -4(T + u12) = %s'
          % (mp.nstr(mpq(W0), 20), mp.nstr(mpq(-8 * T + 8 * c012), 20), mp.nstr(mpq(-4 * (T + u12)), 20)))
    S = [[(Du[i][j] + Du[j][i]) / 2 for j in range(3)] for i in range(3)]
    print('  S(0) = %s' % [[mp.nstr(mpq(v), 8) for v in r] for r in S])
    cr = [B[1] * u[2] - B[2] * u[1], B[2] * u[0] - B[0] * u[2], B[0] * u[1] - B[1] * u[0]]
    Hp = [[at0(D(cr[i], j)) for j in range(2)] for i in range(2)]
    det = Hp[0][0] * Hp[1][1] - Hp[0][1] * Hp[1][0]
    print('  Hess_perp psi(0) (grad psi = B x u) = %s, det %s, trace %s; formula -(T+u12)(T+u21)-(P+u11)^2 = %s'
          % ([[mp.nstr(mpq(v), 10) for v in r] for r in Hp], mp.nstr(mpq(det), 20), mp.nstr(mpq(Hp[0][0] + Hp[1][1]), 10),
             mp.nstr(mpq(-(T + u12) * (T + u21) - (P + u11) ** 2), 20)))


def level_rows(n):
    """row labels of level n: (type, monomial)"""
    mons = lambda d: [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]
    rows = [('lap', m) for m in mons(n - 2)] + [('div', m) for m in mons(n - 2)]
    rows += [('br%d' % i, m) for i in range(3) for m in mons(n - 2)] + [('dot', m) for m in mons(n - 1)]
    return rows, mons


def partB(nmax=9):
    print('== Prop. 4.2 at B0 = u0 = e_z (exact over Q)')
    # identities on random polynomials
    rnd = lambda deg: poly({(i, j, k): fmpq(random.randint(-9, 9), random.randint(1, 5))
                            for i in range(deg + 1) for j in range(deg + 1 - i) for k in range(deg + 1 - i - j)})
    random.seed(1)
    chi = rnd(4); u = [rnd(3) for _ in range(3)]
    B = [D(chi, i) for i in range(3)]
    F = sum((b * b for b in B), ZERO)
    e = u[0] * B[0] + u[1] * B[1] + u[2] * B[2] - ONE
    br = [sum((u[k] * D(B[i], k) - B[k] * D(u[i], k) for k in range(3)), ZERO) for i in range(3)]
    I1 = sum((u[i] * D(F, i) for i in range(3)), ZERO) - sum((B[i] * D(e, i) for i in range(3)), ZERO) - sum((B[i] * br[i] for i in range(3)), ZERO)
    divu = sum((D(u[i], i) for i in range(3)), ZERO); divB = lapl(chi)
    I2 = sum((D(br[i], i) for i in range(3)), ZERO) - sum((u[i] * D(divB, i) for i in range(3)), ZERO) + sum((B[i] * D(divu, i) for i in range(3)), ZERO)
    print('  identity u.grad F = B.grad(u.B-1) + B.[u,B] on random polys: %s;  div[u,B] = u.grad div B - B.grad div u: %s'
          % (I1.is_zero(), I2.is_zero()))
    X1chi = poly({(0, 0, 1): 1}); X1u = [ZERO, ZERO, ONE]
    for n in range(3, nmax + 1):
        rows, mons = level_rows(n)
        rpos = {r: j for j, r in enumerate(rows)}
        unk = [('chi', m) for m in mons(n)] + [('u', c, m) for c in range(3) for m in mons(n - 1)]
        A = []
        base = system(X1chi, X1u, n)
        for un in unk:
            if un[0] == 'chi':
                chi_ = X1chi + poly({un[1]: 1}); u_ = X1u
            else:
                chi_ = X1chi; u_ = list(X1u); u_[un[1]] = u_[un[1]] + poly({un[2]: 1})
            res = system(chi_, u_, n)
            col = [0] * len(rows)
            for name, p0, p1 in [('lap', base[0], res[0]), ('div', base[1], res[1]), ('br0', base[2][0], res[2][0]),
                                 ('br1', base[2][1], res[2][1]), ('br2', base[2][2], res[2][2]), ('dot', base[3], res[3])]:
                dq = (p1 - p0).to_dict()
                for m, c in dq.items():
                    if (name, m) in rpos:
                        col[rpos[(name, m)]] = c
                    else:   # must be of another level: check it is not of level n
                        lvl = sum(m) + (1 if name == 'dot' else 2)
                        assert lvl != n, (name, m)
            A.append(col)
        An = fmpz_mat([[int(A[j][i]) for j in range(len(unk))] for i in range(len(rows))])
        rk = An.rank()
        # functionals S', C' on the level-n row space
        Srows, Crows = [], []
        for r in rows:
            parts = {nm: ZERO for nm in ('lap', 'div', 'br0', 'br1', 'br2', 'dot')}
            parts[r[0]] = poly({r[1]: 1})
            Sp = D(parts['br0'], 0) + D(parts['br1'], 1) + D(parts['br2'], 2) + D(parts['div'], 2) - D(parts['lap'], 2)
            Cp = lapl(D(parts['dot'], 2) + parts['br2']) - 2 * D(D(parts['lap'], 2), 2)
            Srows.append(Sp.to_dict()); Crows.append(Cp.to_dict())
        Sm = mons(n - 3); Cm = mons(n - 4) if n >= 4 else []
        Fn = fmpz_mat([[int(Srows[j].get(m, 0)) for j in range(len(rows))] for m in Sm]
                      + [[int(Crows[j].get(m, 0)) for j in range(len(rows))] for m in Cm])
        prod = Fn * An
        zero = all(prod[i, j] == 0 for i in range(prod.nrows()) for j in range(prod.ncols()))
        print('  level %d: %d unknowns, %d rows, rank %d (kernel %d = n+5: %s; coker %d = (n-2)^2: %s); [S\';C\'] A_n = 0: %s; rank [S\';C\'] = %d (= coker: %s)'
              % (n, len(unk), len(rows), rk, len(unk) - rk, len(unk) - rk == n + 5, len(rows) - rk, len(rows) - rk == (n - 2) ** 2,
                 zero, Fn.rank(), Fn.rank() == len(rows) - rk))


if __name__ == '__main__':
    for pth in sys.argv[1:]:
        partA(pth)
    partB(9)
