"""Independent re-derivation of the Taylor identities of point-fold.md (Lemma 2 and its §4 extension), fast version.

Referee sub-check A for X314. Independent of fold_check.py (which uses meridional coordinates, assumes evenness
in z, and a reduced variable z = w Z):
  * Cartesian Newton equation X'' = grad Q for a rotational Q(x)=Qt(rho-1, x3), rho = sqrt(x1^2+x2^2);
  * launch from the collapsed point X(0)=(1,0,0) with velocity (v, b, w), v=cos(theta), w=sin(theta);
  * the Taylor jet of Qt is determined order by order from "F(t) = |X'|^2 is the same for all theta",
    with no parity assumption on Qt or on F (odd f_j are solved for and printed);
  * W = d X/d theta, R = (-x2, x1, 0), C = R.W, G = W.W, U = -det(B,W,R), T = U' - (F r^2 - b^2).
Exact arithmetic over Q with python-flint; v^2+w^2=1 imposed by reduction.
Prints: L_j, H_j of table (3) with P = a + d (F - f); identity (4); the 4x4 determinant of §4
(columns T,FC,FG,G; rows 2,4,5,6) at b^2 = 3/4; and the same with the column C that is present when p' != 0.
"""
import sys
import flint

NQ = 7            # degree of the Taylor polynomial of Q that is determined
NT = NQ + 1       # X exact through t^NT at the end
names = ('b', 'v', 'w', 'a', 'd', 'al') + tuple('f%d' % j for j in range(1, NQ + 1))
ctx = flint.fmpq_mpoly_ctx.get(names, 'lex')
G_ = ctx.gens()
b, v, w, a, d, al = G_[:6]
fsym = {j: G_[5 + j] for j in range(1, NQ + 1)}
IV, IW, IB = 1, 2, 0
ONE = ctx.constant(1)
ZERO = ctx.constant(0)


def red(p):
    """w^2 -> 1 - v^2."""
    out = ZERO
    dd = p.to_dict()
    groups = {}
    for mon, c in dd.items():
        e = mon[IW]
        key = list(mon)
        key[IW] = 0
        groups.setdefault(e, {})[tuple(key)] = c
    for e, dct in groups.items():
        q = ctx.from_dict(dct)
        out += q * w**(e % 2) * (1 - v**2)**(e // 2)
    return out


def red_v(p):
    """v^2 -> 1 - w^2."""
    out = ZERO
    groups = {}
    for mon, c in p.to_dict().items():
        e = mon[IV]
        key = list(mon)
        key[IV] = 0
        groups.setdefault(e, {})[tuple(key)] = c
    for e, dct in groups.items():
        out += ctx.from_dict(dct) * v**(e % 2) * (1 - w**2)**(e // 2)
    return out


def red_b(p, val):
    """b^2 -> val."""
    out = ZERO
    groups = {}
    for mon, c in p.to_dict().items():
        e = mon[IB]
        key = list(mon)
        key[IB] = 0
        groups.setdefault(e, {})[tuple(key)] = c
    for e, dct in groups.items():
        out += ctx.from_dict(dct) * b**(e % 2) * val**(e // 2)
    return out


def smul(x, y, n):
    out = [ZERO] * (n + 1)
    for i, xi in enumerate(x[:n + 1]):
        if xi.is_zero():
            continue
        for j in range(0, n + 1 - i):
            if j < len(y) and not y[j].is_zero():
                out[i + j] += xi * y[j]
    return [red(c) for c in out]


def sadd(*xs):
    n = max(len(x) for x in xs)
    out = [ZERO] * n
    for x in xs:
        for i, c in enumerate(x):
            out[i] += c
    return out


def sscale(x, c):
    return [red(c * e) for e in x]


def sdiff_t(x):
    return [x[i + 1] * (i + 1) for i in range(len(x) - 1)] + [ZERO]


def dtheta(p):
    return red(-w * p.derivative('v') + v * p.derivative('w'))


def ssqrt_inv(x, n):
    """x = 1 + O(t): return sqrt(x), 1/sqrt(x) through t^n."""
    u = [ZERO] + list(x[1:n + 1])
    s = [ONE] + [ZERO] * n
    si = [ONE] + [ZERO] * n
    pw = [ONE] + [ZERO] * n
    for k in range(1, n + 1):
        pw = smul(pw, u, n)
        cs = flint.fmpq(1)
        ci = flint.fmpq(1)
        for i in range(k):
            cs *= (flint.fmpq(1, 2) - i)
            ci *= (flint.fmpq(-1, 2) - i)
        fk = flint.fmpq(1)
        for i in range(1, k + 1):
            fk *= i
        s = sadd(s, [c * (cs / fk) for c in pw])
        si = sadd(si, [c * (ci / fk) for c in pw])
    return s, si


def eval_Q(Qd, xi_s, z_s, n, dxi=0, dz=0):
    """Evaluate d^dxi_xi d^dz_z Qt at series (xi_s, z_s) through t^n."""
    pxi = [[ONE] + [ZERO] * n]
    pz = [[ONE] + [ZERO] * n]
    for k in range(1, NQ + 1):
        pxi.append(smul(pxi[-1], xi_s, n))
        pz.append(smul(pz[-1], z_s, n))
    out = [ZERO] * (n + 1)
    for (i, k), c in Qd.items():
        if i < dxi or k < dz:
            continue
        coef = c
        for m in range(dxi):
            coef = coef * (i - m)
        for m in range(dz):
            coef = coef * (k - m)
        term = smul(pxi[i - dxi], pz[k - dz], n)
        out = sadd(out, [coef * e for e in term])
    return [red(e) for e in out]


Qd = {}                 # (i,k) -> coefficient (polynomial in parameters only)
fval = {}
X = [[ONE, v, ZERO], [ZERO, b, ZERO], [ZERO, w, ZERO]]   # exact through t^1
for j in range(1, NQ + 1):
    n = j
    Xn = [x + [ZERO] * (n + 1 - len(x)) for x in X]
    rho, rinv = ssqrt_inv(sadd(smul(Xn[0], Xn[0], n), smul(Xn[1], Xn[1], n)), n)
    xi_s = sadd(rho, [ctx.constant(-1)])
    Qv = eval_Q(Qd, xi_s, Xn[2], n)
    g = red(Qv[j])
    # Q_j(v,w) + g = f_j/2 on the circle
    rhs = fsym[j] * flint.fmpq(1, 2) - g
    good, bad = ZERO, ZERO
    for mon, c in rhs.to_dict().items():
        deg = mon[IV] + mon[IW]
        term = ctx.from_dict({mon: c})
        if (deg - j) % 2 == 0:
            good += term
        else:
            bad += term
    if j % 2 == 1:
        # bad part must be a constant in v,w: it fixes f_j
        if any(m[IV] + m[IW] > 0 for m in bad.to_dict()):
            print('order', j, ': inconsistent, nonconstant wrong-parity part'); print('stopped with no answer'); sys.exit(3)
        # solve bad = 0 for f_j: bad = f_j/2 - const
        cst = (bad - fsym[j] * flint.fmpq(1, 2)) * (-1)
        fval[j] = cst * 2
        good = good   # does not contain f_j
    else:
        if not bad.is_zero():
            print('order', j, ': inconsistent parity part', bad); print('stopped with no answer'); sys.exit(3)
        fval[j] = fsym[j]
    # homogenize good -> Q_j(xi,z)
    for mon, c in good.to_dict().items():
        al_, be_ = mon[IV], mon[IW]
        if al_ + be_ > j:
            print('order', j, ': degree too high'); print('stopped with no answer'); sys.exit(3)
        k = (j - al_ - be_) // 2
        par = list(mon)
        par[IV] = 0
        par[IW] = 0
        cpar = ctx.from_dict({tuple(par): c})
        for i2 in range(k + 1):
            bc = 1
            for m in range(i2):
                bc = bc * (k - m) // (m + 1)
            key = (al_ + 2 * i2, be_ + 2 * (k - i2))
            Qd[key] = Qd.get(key, ZERO) + cpar * bc
    # substitute odd f values found so far everywhere
    print('order', j, ': f_%d =' % j, fval[j], '; number of Q_j coefficients', sum(1 for kk in Qd if sum(kk) == j))
    sys.stdout.flush()
    # update X through t^(j+1)
    rho, rinv = ssqrt_inv(sadd(smul(Xn[0], Xn[0], n), smul(Xn[1], Xn[1], n)), n)
    xi_s = sadd(rho, [ctx.constant(-1)])
    Qx = eval_Q(Qd, xi_s, Xn[2], n, dxi=1)
    Qz = eval_Q(Qd, xi_s, Xn[2], n, dz=1)
    acc = [smul(smul(Qx, Xn[0], n), rinv, n), smul(smul(Qx, Xn[1], n), rinv, n), Qz]
    newX = []
    for comp, init in zip(acc, ([ONE, v], [ZERO, b], [ZERO, w])):
        s = list(init) + [ZERO] * (j)
        for k in range(j):         # acceleration through t^(j-1)
            s[k + 2] += comp[k] * flint.fmpq(1, (k + 1) * (k + 2))
        newX.append([red(c) for c in s])
    X = newX

# check odd f vanish
print('odd f_j:', {jj: str(fval[jj]) for jj in fval if jj % 2})
N = NT
Xs = [x + [ZERO] * (N + 2 - len(x)) for x in X]
Bs = [sdiff_t(x) for x in Xs]                 # exact through t^(N-1)
Ws = [[dtheta(c) for c in x] for x in Xs]     # exact through t^N
Rs = [[-c for c in Xs[1]], Xs[0], [ZERO] * len(Xs[0])]
M = N - 1


def sdot(A, B, n):
    return sadd(*[smul(x, y, n) for x, y in zip(A, B)])


F = sdot(Bs, Bs, M)
fz = 1 + b**2
for k in range(1, M + 1):
    exp_k = fval.get(k, ZERO)
    if not red(F[k] - exp_k).is_zero():
        print('energy relation fails at order', k); print('stopped with no answer'); sys.exit(3)
assert red(F[0] - fz).is_zero()
C = sdot(Rs, Ws, M)
Gm = sdot(Ws, Ws, M)
r2 = sadd(smul(Xs[0], Xs[0], M), smul(Xs[1], Xs[1], M))
# det(B,W,R) = B . (W x R)
cr = [sadd(smul(Ws[1], Rs[2], M + 1), sscale(smul(Ws[2], Rs[1], M + 1), -1)),
      sadd(smul(Ws[2], Rs[0], M + 1), sscale(smul(Ws[0], Rs[2], M + 1), -1)),
      sadd(smul(Ws[0], Rs[1], M + 1), sscale(smul(Ws[1], Rs[0], M + 1), -1))]
U = sscale(sdot(Bs, cr, M + 1), -1)           # exact through t^(M+1) since W = O(t)
Ud = sdiff_t(U)[:M + 1]
Fr2 = smul(F, r2, M)
T = sadd(Ud, sscale(Fr2, -1), [b**2])
FC = smul(F, C, M)
FG = smul(F, Gm, M)
K = M
print('series exact through t^%d' % K)
f0 = 1 + b**2
P = sadd([a], sscale(sadd(F, [-f0]), d))
Ls = sadd(T, sscale(smul(P, C, K), -1))
Hs = sadd(smul(P, Gm, K), FC)
f2, f4 = fval[2], fval[4]
expect = {
    'L2': (Ls[2], f2 - f0 * (v**2 + b**2) - b * a * w),
    'H2': (Hs[2], a + b * f0 * w),
    'L3': (Ls[3], -v * f2 * (4 * b**2 - 3) * flint.fmpq(1, 3)),
    'H3': (Hs[3], ZERO),
    '12L4': (Ls[4] * 12, f2 * ((10 * b**4 + 6 * b**2 - 16) * v**2 + 5 * b**4 - 7 * b**2 - b * (12 * d + a) * w)
             - 4 * f2**2 + 24 * f4),
    '12H4': (Hs[4] * 12, f2 * ((b**3 + 13 * b) * w + 12 * d + 4 * a)),
}
ok = True
for k in (0, 1):
    ok &= red(Ls[k]).is_zero() and red(Hs[k]).is_zero()
print('L0=L1=H0=H1=0:', ok)
for name, (got, exp_) in expect.items():
    same = red(got - exp_).is_zero()
    ok &= same
    print(name, 'matches lane:', same, '|', red(got))
cross = red_v(red(Ls[4] * Hs[2] - Hs[4] * Ls[2]))
odd = [m for m in cross.to_dict() if m[IV] % 2]
c3 = ZERO
for mon, c in cross.to_dict().items():
    if mon[IW] == 3 and mon[IV] == 0:
        key = list(mon); key[IW] = 0
        c3 += ctx.from_dict({tuple(key): c})
exp3 = -b * f2 * (1 + b**2)**2 * (10 * b**2 - 3) * flint.fmpq(1, 12)
print('(4): [w^3](L4H2-H4L2) =', c3, '| odd v terms:', len(odd), '| matches lane:', (c3 - exp3).is_zero())
ok &= (c3 - exp3).is_zero()
print('ROWS 3 (T,C,FC,FG,G):', [str(red_b(red(x[3]), flint.fmpq(3, 4))) for x in (T, C, FC, FG, Gm)])


def det(Mx):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    s = ZERO
    for jj in range(n):
        if Mx[0][jj].is_zero():
            continue
        minor = [row[:jj] + row[jj + 1:] for row in Mx[1:]]
        term = Mx[0][jj] * det(minor)
        s = s + term if jj % 2 == 0 else s - term
    return s


q34 = flint.fmpq(3, 4)


def entries(cols, rows):
    return [[red_b(red(col[i]), q34) for col in cols] for i in rows]


def show_poly(name, p):
    p = red_v(red_b(red(p), q34))
    dct = p.to_dict()
    print(name, ': number of terms', len(dct))
    # group by (b,v,w) exponents
    grp = {}
    for mon, c in dct.items():
        key = (mon[IB], mon[IV], mon[IW])
        rest = list(mon); rest[IB] = rest[IV] = rest[IW] = 0
        grp.setdefault(key, {})[tuple(rest)] = c
    for key in sorted(grp):
        print('   b^%d v^%d w^%d :' % key, ctx.from_dict(grp[key]))
    return p


rows = [2, 4, 5, 6]
D1 = det(entries([T, FC, FG, Gm], rows))
D1 = show_poly('det[T,FC,FG,G] rows 2,4,5,6 (b^2=3/4, v^2=1-w^2)', D1)
D2 = det(entries([C, FC, FG, Gm], rows))
D2 = show_poly('det[C,FC,FG,G] rows 2,4,5,6 (b^2=3/4, v^2=1-w^2)', D2)
if K >= 7:
    D5 = det(entries([T, C, FC, FG, Gm], [2, 4, 5, 6, 7]))
    show_poly('det[T,C,FC,FG,G] rows 2,4,5,6,7', D5)
    D5b = det(entries([T, C, FC, FG, Gm], [2, 3, 4, 5, 6]))
    show_poly('det[T,C,FC,FG,G] rows 2,3,4,5,6', D5b)
print('ALL LANE FORMULAS (3),(4) REPRODUCED:', bool(ok))
