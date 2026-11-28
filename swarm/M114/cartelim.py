# Last updated 2026-11-28 01:31 by M114 (Claude Opus 5.5)
"""M114: independent Cartesian check of the definitions in ~/Code/astra-AXp/STATEMENT.md against M35's engine.

Written from the statement's text, not from the engine: polynomial fields B (degree <= L-1, B_x odd, B_y, B_z even
under (y, z) -> (-y, -z)), psi (degree <= L-1, even), profiles P(t) = sum p_k t^k / k!, l(t) = sum l_k t^k / k!, and
the residuals
    R1 = F curl B + P(psi) (B + grad psi x B) + l(psi) F B,   R2 = div B,   R3 = B . grad psi,
    R4 = (B + grad psi x B) . grad F,                         F = |B|^2,
whose coefficients of total degree <= L-2 are the conditions of stage <= L.

Parametrisation (the only use of the engine's dictionary): the line coordinates of the Cartesian jet, i.e. B_y, B_z
and psi on the x-axis and (psi_yy + psi_zz)/4 on the x-axis, are written in the engine's adapted unknowns
(a_n, s_n, nr_n, ni_n, p_n, l_n; parameters h0, g0, s0, p0, l0 numbers) by
    psi_0 = -int a,  c_1 := B_y - i B_z = c(psi_0) (1 - i a) / m_v,  q = (s^ - h - a'/2 + K a - (1 - a^2)(P~_0 + l_0)/2)/2
(M35 theorem.md Sec. 0). Every other coefficient is solved degree by degree from the residuals (constant pivots,
asserted); the left-over linear combinations are the conditions, polynomials in the adapted unknowns.
Checks:
  (1) round trip: the statement's definitions applied to the resulting Cartesian jet give back the inputs:
      h0 = -d_x B_z(0), g0 = -2 psi_zz(0), s0 = s(0), d_y^2 psi(0) = 0, d_x^2 psi(0) = -(g0/2 - 2 hh + 2 s0);
      s(x) = S_u(e_x, B x e_x) on the axis equals s^ + l(psi_0) a^2 / 2 (series); m(x) = c(psi) (u_y + i u_z) on the axis
      equals m_v (series);
  (2) the ideal of the left-over conditions equals the ideal of the engine's conditions E_n[X^r], n + r <= L - 1
      (pcross over Q, same parameters): both systems are reduced by pivoting on unknowns that occur affinely with a
      constant coefficient; if both become triangular (p = g(non-pivots)), membership both ways is substitution
      (exact); otherwise, with the same pivots, a Q-span test, or (SING2=1) Groebner bases of the set-aside parts in
      Singular (CHAR=p for a modular run; SING2_PARAMS=v1,.. puts unknowns into the coefficient field: generic point).
  Options (environment): JET=file writes an exact jet of the engine's stage-L variety (random non-pivots; triangular
  case) for statement_check.py; with KILLING=1 and s0 = 0, a Killing jet instead.
Usage: cartelim.py L seed [sym|num] [h0,g0,s0,p0,l0]
"""
import sys, random, time, os
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mat, Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
t00 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mode = sys.argv[3] if len(sys.argv) > 3 else 'sym'
rng = random.Random(seed)


def rq():
    return Fr(rng.choice([-1, 1]) * rng.randint(1, 7), rng.randint(1, 5))


par = dict(h0=rq(), g0=rq(), s0=rq(), p0=rq(), l0=rq())
if len(sys.argv) > 4:                     # explicit parameters h0,g0,s0,p0,l0
    vals_ = [Fr(v) for v in sys.argv[4].split(',')]
    par = dict(zip(('h0', 'g0', 's0', 'p0', 'l0'), vals_))
h0, g0, s0, p0, l0 = [par[k] for k in ('h0', 'g0', 's0', 'p0', 'l0')]
hh = h0 + (p0 + l0) / 2
a1 = g0 / 2 - 2 * hh + 2 * s0
print('stage L = %d, seed %d, mode %s; parameters' % (L, seed, mode), {k: str(v) for k, v in par.items()}, flush=True)

# ---- the coefficient ring: the engine's adapted unknowns (same names as pcross at stage L) -------------------------
T = L
NPR = T // 2 + 5
names = ['a%d' % n for n in range(2, T + 1)] + ['s%d' % n for n in range(1, T)]
names += ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)]
names += ['p%d' % n for n in range(1, NPR + 1)] + ['l%d' % n for n in range(1, NPR + 1)]
U = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
GEN = dict(zip(names, U.gens()))
Z = U.from_dict({})
ONE = U.from_dict({tuple([0] * len(names)): 1})


def num(x):
    x = Fr(x)
    return ONE * fmpq(x.numerator, x.denominator)


numvals = {n: rq() for n in names}


def var(n):
    if n not in GEN:                      # beyond the engine's unknowns at stage L: enters only orders not used here
        return Z
    return GEN[n] if mode == 'sym' else num(numvals[n])


# ---- truncated power series in one variable, coefficients in U ----------------------------------------------------
N = L + 1                                 # series precision (coefficients 0..N-1)


def s_add(f, g):
    return [f[i] + g[i] for i in range(N)]


def s_sub(f, g):
    return [f[i] - g[i] for i in range(N)]


def s_scal(f, c):
    return [x * c for x in f]


def s_mul(f, g):
    out = [Z] * N
    for i in range(N):
        if f[i].is_zero():
            continue
        for j in range(N - i):
            if not g[j].is_zero():
                out[i + j] += f[i] * g[j]
    return out


def s_const(c):
    return [num(c)] + [Z] * (N - 1)


def s_inv(f):
    c0 = f[0]
    assert c0.total_degree() <= 0 and not c0.is_zero()
    c0q = c0.coeffs()[0]
    i0 = ONE * (1 / c0q)
    b = [i0]
    for m in range(1, N):
        s = Z
        for k in range(1, m + 1):
            if not f[k].is_zero():
                s += f[k] * b[m - k]
        b.append(-s * i0)
    return b


def s_der(f):
    return [f[i + 1] * (i + 1) for i in range(N - 1)] + [Z]


def s_int(f):
    return [Z] + [f[i] * fmpq(1, i + 1) for i in range(N - 1)]


def s_exp(f):
    assert f[0].is_zero()
    df = s_der(f)
    e = [ONE]
    for m in range(1, N):
        s = Z
        for k in range(m):
            if not df[k].is_zero():
                s += df[k] * e[m - 1 - k]
        e.append(s * fmpq(1, m))
    return e


def s_compose(coefs, g):
    """sum_k coefs[k] g^k for a series g with g(0) = 0; coefs: list of ring elements"""
    assert g[0].is_zero()
    out = [Z] * N
    pw = s_const(1)
    for k, c in enumerate(coefs):
        if k:
            pw = s_mul(pw, g)
        if all(x.is_zero() for x in pw):
            break
        out = s_add(out, s_scal(pw, c))
    return out


# complex series: pairs (re, im)
def c_mul(f, g):
    return (s_sub(s_mul(f[0], g[0]), s_mul(f[1], g[1])), s_add(s_mul(f[0], g[1]), s_mul(f[1], g[0])))


def c_inv(f):
    n2 = s_add(s_mul(f[0], f[0]), s_mul(f[1], f[1]))
    i2 = s_inv(n2)
    return (s_mul(f[0], i2), s_scal(s_mul(f[1], i2), num(-1)))


# ---- adapted line data (the engine's unknowns) -> line coordinates of the Cartesian jet ---------------------------
fact = [1]
for k in range(1, 4 * N):
    fact.append(fact[-1] * k)
a_s = [Z, num(a1)] + [var('a%d' % n) for n in range(2, N)]
a_s = a_s[:N]
sg_s = ([num(s0)] + [var('s%d' % n) for n in range(1, N)])[:N]
mr_s = ([num(1), num(-1)] + [var('nr%d' % n) for n in range(2, N)])[:N]
mi_s = ([Z, num(-a1 - h0)] + [var('ni%d' % n) for n in range(2, N)])[:N]
pk = [num(p0)] + [var('p%d' % n) for n in range(1, NPR + 1)]
lk = [num(l0)] + [var('l%d' % n) for n in range(1, NPR + 1)]
psi0 = s_scal(s_int(a_s), num(-1))                       # psi on the axis
Pc = [pk[k] * fmpq(1, fact[k]) for k in range(len(pk))]  # Taylor coefficients of P(t), l(t)
lc = [lk[k] * fmpq(1, fact[k]) for k in range(len(lk))]
Lam = [Z] + [lk[k] * fmpq(1, fact[k + 1]) for k in range(len(lk))]   # int_0^t l
c_ax = s_exp(s_compose(Lam, psi0))                      # c(psi_0(x))
one_ia = (s_const(1), s_scal(a_s, num(-1)))
c1 = c_mul(c_mul((c_ax, [Z] * N), one_ia), c_inv((mr_s, mi_s)))   # c_1 = B_y - i B_z on the axis
By_ax, Bz_ax = c1[0], s_scal(c1[1], num(-1))
# q from (E0_p): needs k, h (lambda = c_1'/c_1), b^2 = |c_1|^2, P~_0 = P(psi_0)/b^2, l_0 = l(psi_0), K = k - a P~_0
lam = c_mul((s_der(c1[0]), s_der(c1[1])), c_inv(c1))
k_s, h_s = lam
b2 = s_add(s_mul(c1[0], c1[0]), s_mul(c1[1], c1[1]))
Pt0 = s_mul(s_compose(Pc, psi0), s_inv(b2))
lt0 = s_compose(lc, psi0)
K_s = s_sub(k_s, s_mul(a_s, Pt0))
da = s_der(a_s)
one_m_a2 = s_sub(s_const(1), s_mul(a_s, a_s))
q_s = s_sub(s_sub(sg_s, h_s), s_scal(da, fmpq(1, 2)))
q_s = s_add(q_s, s_mul(K_s, a_s))
q_s = s_sub(q_s, s_scal(s_mul(one_m_a2, s_add(Pt0, lt0)), fmpq(1, 2)))
q_s = s_scal(q_s, fmpq(1, 2))
# usable orders: series are exact to order N-2 at least after one derivative; we need By, Bz to x^(L-1), psi0 to x^(L-1),
# q to x^(L-3)
assert L - 1 <= N - 2

# ---- Cartesian fields: dict (i, j, k) -> ring element (x^i y^j z^k) --------------------------------------------------
def monos(d):
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]


def f_add(*fs):
    out = {}
    for f in fs:
        for m, c in f.items():
            out[m] = out[m] + c if m in out else c
    return {m: c for m, c in out.items() if not c.is_zero()}


def f_scal(f, c):
    return {m: v * c for m, v in f.items() if not (v * c).is_zero()}


def f_mul(f, g, dmax, dmin=0, ring_zero=None):
    out = {}
    for m1, c1_ in f.items():
        d1 = sum(m1)
        if d1 > dmax:
            continue
        for m2, c2_ in g.items():
            d = d1 + sum(m2)
            if d > dmax or d < dmin:
                continue
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            t = c1_ * c2_
            out[m] = out[m] + t if m in out else t
    return {m: c for m, c in out.items() if not c.is_zero()}


def f_der(f, v):
    out = {}
    for m, c in f.items():
        if m[v] > 0:
            mm = list(m); mm[v] -= 1
            out[tuple(mm)] = c * m[v]
    return out


def f_trunc(f, dmax, dmin=0):
    return {m: c for m, c in f.items() if dmin <= sum(m) <= dmax}


def f_deg(f, d):
    return {m: c for m, c in f.items() if sum(m) == d}


def residuals(B, psi, d, prof_P, prof_l, rz):
    """degree-d parts of R1 (3 components), R2, R3, R4 as dicts; prof_*: Taylor coefficient lists of P, l"""
    Bx, By, Bz = B
    gpsi = [f_der(psi, v) for v in range(3)]
    F = f_add(*[f_mul(b, b, d + 1) for b in B])
    curl = [f_add(f_der(Bz, 1), f_scal(f_der(By, 2), -1)), f_add(f_der(Bx, 2), f_scal(f_der(Bz, 0), -1)),
            f_add(f_der(By, 0), f_scal(f_der(Bx, 1), -1))]
    def cross(A, C, dm):
        return [f_add(f_mul(A[1], C[2], dm), f_scal(f_mul(A[2], C[1], dm), -1)),
                f_add(f_mul(A[2], C[0], dm), f_scal(f_mul(A[0], C[2], dm), -1)),
                f_add(f_mul(A[0], C[1], dm), f_scal(f_mul(A[1], C[0], dm), -1))]
    gxB = cross(gpsi, B, d)
    G = [f_add(f_trunc(B[i], d), gxB[i]) for i in range(3)]
    def compose(coefs):
        out = {}
        pw = {(0, 0, 0): rz}
        for kk, c in enumerate(coefs):
            if kk:
                pw = f_mul(pw, psi, d)
                if not pw:
                    break
            out = f_add(out, f_scal(pw, c))
        return out
    Pp, lp = compose(prof_P), compose(prof_l)
    FB = [f_mul(F, b, d) for b in B]
    R1 = [f_add(f_mul(F, curl[i], d, d), f_mul(Pp, G[i], d, d), f_mul(lp, FB[i], d, d)) for i in range(3)]
    R2 = f_deg(f_add(f_der(Bx, 0), f_der(By, 1), f_der(Bz, 2)), d)
    R3 = f_add(*[f_mul(B[i], gpsi[i], d, d) for i in range(3)])
    gF = [f_der(F, v) for v in range(3)]
    R4 = f_add(*[f_mul(G[i], gF[i], d, d) for i in range(3)])
    return R1 + [R2, R3, R4], dict(F=F, G=G)


def parity_ok(m, comp):
    """allowed monomials: B_x, R1_x, R2, R3, R4 odd in (y, z); B_y, B_z, psi, R1_y, R1_z even"""
    odd = (m[1] + m[2]) % 2 == 1
    return odd if comp in ('Bx', 'R1x', 'R2', 'R3', 'R4') else not odd


RCOMP = ['R1x', 'R1y', 'R1z', 'R2', 'R3', 'R4']


def unknowns(d1):
    """non-line Cartesian unknowns of degree d1: (field, monomial) or ('psiq', k) for the traceless pair"""
    out = []
    for fld in ('Bx', 'By', 'Bz', 'psi'):
        for m in monos(d1):
            if not parity_ok(m, fld):
                continue
            if fld in ('By', 'Bz', 'psi') and m == (d1, 0, 0):
                continue                               # line coordinate
            if fld == 'psi' and d1 >= 2 and m in ((d1 - 2, 2, 0), (d1 - 2, 0, 2)):
                continue                               # handled by the pair (trace = line coordinate, difference)
            out.append((fld, m))
    if d1 >= 2:
        out.append(('psiq', d1 - 2))
    return out


def set_unknown(B, psi, uk, val, qline):
    fld, m = uk
    if fld == 'psiq':
        kx = m
        qv = qline[kx]                                 # A + C = 2 q_k; A = q_k + delta, C = q_k - delta
        psi[(kx, 2, 0)] = qv + val
        psi[(kx, 0, 2)] = qv - val
        return
    tgt = {'Bx': B[0], 'By': B[1], 'Bz': B[2], 'psi': psi}[fld]
    tgt[m] = val


def clean(f):
    for m in [m for m, c in f.items() if c.is_zero()]:
        del f[m]


# ---- the constant linear operator Lambda_d (numeric background, symbolic top unknowns) -----------------------------
def lambda_matrix(d):
    uks = unknowns(d + 1)
    V = fmpq_mpoly_ctx.get(['v%d' % i for i in range(len(uks))], Ordering.degrevlex)
    vz = V.from_dict({}); vo = V.from_dict({tuple([0] * len(uks)): 1}) if uks else None
    vg = V.gens()
    def vn(x):
        x = Fr(x); return vo * fmpq(x.numerator, x.denominator)
    # background: only the normal form (B(0) = e_y, d_x B_y(0) = 1, d_x B_z(0) = -h0), P(0) = p0, l(0) = l0
    B = [{}, {(0, 0, 0): vn(1), (1, 0, 0): vn(1)}, {(1, 0, 0): vn(-h0)}]
    psi = {}
    qline = {k: vz for k in range(d + 2)}
    for i, uk in enumerate(uks):
        set_unknown(B, psi, uk, vg[i], qline)
    for f in B + [psi]:
        clean(f)
    R, _ = residuals(B, psi, d, [vn(p0)], [vn(l0)], vo)
    rows = []
    for ci, comp in enumerate(RCOMP):
        for m in monos(d):
            if not parity_ok(m, comp):
                assert m not in R[ci] or R[ci][m].is_zero(), ('parity', comp, m)
                continue
            c = R[ci].get(m, vz)
            row = []
            for i in range(len(uks)):
                dc = c.derivative(i) if not c.is_zero() else vz
                assert dc.total_degree() <= 0, 'non-constant pivot'
                row.append(dc.coeffs()[0] if not dc.is_zero() else fmpq(0))
            rows.append(((comp, m), row))
    return uks, rows


def solve_plan(uks, rows):
    """T with T Lambda = [I; 0] after a column order: returns (pivot combos, condition combos) as lists of
    (unknown index, [coefficients over rows]) and [coefficients over rows]"""
    nr, nc = len(rows), len(uks)
    A = fmpq_mat(nr, nc + nr)
    for i, (_, row) in enumerate(rows):
        for j in range(nc):
            A[i, j] = row[j]
        A[i, nc + i] = 1
    Rr, rank = A.rref()
    piv = []
    conds = []
    for i in range(nr):
        lead = None
        for j in range(nc):
            if Rr[i, j] != 0:
                lead = j
                break
        comb = [Rr[i, nc + k] for k in range(nr)]
        if lead is None:
            if any(c != 0 for c in comb):
                conds.append(comb)
        else:
            for j in range(nc):
                if j != lead:
                    assert Rr[i, j] == 0, 'Lambda_d has a free non-line unknown (column %d)' % j
            piv.append((lead, comb))
    assert len(piv) == nc, 'Lambda_d: %d pivots for %d non-line unknowns' % (len(piv), nc)
    return piv, conds


# ---- the elimination ---------------------------------------------------------------------------------------------
B = [{}, {(0, 0, 0): num(1)}, {}]
psi = {}
qline = {k: q_s[k] for k in range(N)}
conditions = []
count = []
for d in range(0, L - 1):
    d1 = d + 1
    # line coordinates of degree d1
    B[1][(d1, 0, 0)] = By_ax[d1]
    B[2][(d1, 0, 0)] = Bz_ax[d1]
    psi[(d1, 0, 0)] = psi0[d1]
    uks, rows = lambda_matrix(d)
    piv, cmb = solve_plan(uks, rows)
    for uk in uks:
        set_unknown(B, psi, uk, Z, qline)
    for f in B + [psi]:
        clean(f)
    R, _ = residuals(B, psi, d, Pc, lc, ONE)
    rvec = [R[RCOMP.index(comp)].get(m, Z) for (comp, m), _ in rows]
    sol = {}
    for j, comb in piv:
        v = Z
        for k, c in enumerate(comb):
            if c != 0 and not rvec[k].is_zero():
                v += rvec[k] * c
        sol[j] = -v
    for j, uk in enumerate(uks):
        set_unknown(B, psi, uk, sol[j], qline)
    for f in B + [psi]:
        clean(f)
    newc = []
    for comb in cmb:
        v = Z
        for k, c in enumerate(comb):
            if c != 0 and not rvec[k].is_zero():
                v += rvec[k] * c
        newc.append(v)
    # verification: recompute the residual with the solution; pivot combinations vanish, condition combinations agree
    R2_, _ = residuals(B, psi, d, Pc, lc, ONE)
    rv2 = [R2_[RCOMP.index(comp)].get(m, Z) for (comp, m), _ in rows]
    for ci, comp in enumerate(RCOMP):
        for m, c in R2_[ci].items():
            assert parity_ok(m, comp) or c.is_zero(), ('parity of the residual', comp, m)
    for j, comb in piv:
        v = Z
        for k, c in enumerate(comb):
            if c != 0 and not rv2[k].is_zero():
                v += rv2[k] * c
        assert v.is_zero(), ('pivot row not solved', d, j)
    for comb, c0_ in zip(cmb, newc):
        v = Z
        for k, c in enumerate(comb):
            if c != 0 and not rv2[k].is_zero():
                v += rv2[k] * c
        assert (v - c0_).is_zero(), ('condition changed', d)
    nz = [c for c in newc if not c.is_zero()]
    conditions += [(d, c) for c in nz]
    count.append((d, len(rows), len(uks), len(cmb), len(nz)))
    print('  degree %d: %d residual coefficients, %d non-line unknowns of degree %d (all pivots), %d left-over '
          'combinations, %d non-zero  (%.1f s)' % (d, len(rows), len(uks), d1, len(cmb), len(nz), time.time() - t00),
          flush=True)

# ---- (1) round trip: the statement's definitions on the Cartesian jet -----------------------------------------------
ok = True
Bx, By, Bz = B
D = L - 2                                                   # u is determined to degree L-2
F = f_add(*[f_mul(b, b, D) for b in B])
gpsi = [f_der(psi, v) for v in range(3)]
G = [f_add(f_trunc(B[0], D), f_mul(gpsi[1], Bz, D), f_scal(f_mul(gpsi[2], By, D), -1)),
     f_add(f_trunc(B[1], D), f_mul(gpsi[2], Bx, D), f_scal(f_mul(gpsi[0], Bz, D), -1)),
     f_add(f_trunc(B[2], D), f_mul(gpsi[0], By, D), f_scal(f_mul(gpsi[1], Bx, D), -1))]
Fm1 = f_add(F, {(0, 0, 0): num(-1)})
invF = {(0, 0, 0): ONE}
pw = {(0, 0, 0): ONE}
for j in range(1, D + 1):
    pw = f_mul(pw, Fm1, D)
    invF = f_add(invF, f_scal(pw, (-1) ** j))
u = [f_mul(G[i], invF, D) for i in range(3)]


def axis(f, n):
    return [f.get((r, 0, 0), Z) for r in range(n)]


def check(label, got, want):
    global ok
    good = all((x - y).is_zero() for x, y in zip(got, want))
    print('  (1) %-62s %s' % (label, 'OK' if good else 'FAIL'))
    if not good:
        for i, (x, y) in enumerate(zip(got, want)):
            if not (x - y).is_zero():
                print('      first difference at x^%d: %s' % (i, str(x - y)[:200]))
                break
    ok &= good


check('h0 = -d_x B_z(0)', [-Bz.get((1, 0, 0), Z)], [num(h0)])
check('g0 = -2 d_z^2 psi(0)', [-4 * psi.get((0, 0, 2), Z)], [num(g0)])
check('d_y^2 psi(0) = 0', [psi.get((0, 2, 0), Z)], [Z])
check('d_x^2 psi(0) = -(g0/2 - 2 hh + 2 s0)', [2 * psi.get((2, 0, 0), Z)], [num(-a1)])
check('B(0) = e_y, d_x B_y(0) = 1, psi(0) = d_x psi(0) = 0',
      [By.get((0, 0, 0), Z), Bz.get((0, 0, 0), Z), By.get((1, 0, 0), Z), psi.get((0, 0, 0), Z), psi.get((1, 0, 0), Z)],
      [ONE, Z, ONE, Z, Z])
ns = L - 2                                                   # s known to x^(L-3)
Sxy = [(x + y) * fmpq(1, 2) for x, y in zip(axis(f_der(u[0], 1), ns), axis(f_der(u[1], 0), ns))]
Sxz = [(x + y) * fmpq(1, 2) for x, y in zip(axis(f_der(u[0], 2), ns), axis(f_der(u[2], 0), ns))]


def ser(lst):
    return (lst + [Z] * N)[:N]


s_cart = s_sub(s_mul(ser(axis(Bz, ns)), ser(Sxy)), s_mul(ser(axis(By, ns)), ser(Sxz)))
s_want = s_add(sg_s, s_scal(s_mul(lt0, s_mul(a_s, a_s)), fmpq(1, 2)))
check('s(x) = S_u(e_x, B x e_x) on the axis = s^ + l(psi_0) a^2/2, x^0..x^%d' % (ns - 1), s_cart[:ns], s_want[:ns])
check('s(0) = s0', [s_cart[0]], [num(s0)])
nm = L - 1                                                   # m known to x^(L-2)
c_cart = s_exp(s_compose(Lam, ser(axis(psi, N))))
m_re = s_mul(c_cart, ser(axis(u[1], nm)))
m_im = s_mul(c_cart, ser(axis(u[2], nm)))
check('m(x) = c(psi)(u_y + i u_z) on the axis = m_v, real part, x^0..x^%d' % (nm - 1), m_re[:nm], mr_s[:nm])
check('m(x) = c(psi)(u_y + i u_z) on the axis = m_v, imaginary part, x^0..x^%d' % (nm - 1), m_im[:nm], mi_s[:nm])
print('  conditions per degree (degree, residual coefficients, unknowns, left-over, non-zero):', count)

# ---- (2) against the engine ----------------------------------------------------------------------------------------
sys.path.insert(0, os.path.dirname(HERE))
from qslib.engines.pcross import crossing, conditions as pconds
SB, LS, info = crossing(L, dict(par), p=None)
assert info['names'] == names, 'names differ from the engine'
E = [(nn, nm_, r, f) for nn, nm_, r, f in pconds(SB, LS, L)]
print('  engine: %d conditions E_n[X^r], n + r <= %d:' % (len(E), L - 1), [(nm_, r) for _, nm_, r, _ in E])
Eu = [U.from_dict(f.to_dict()) for _, _, _, f in E]
used_c = set(); used_e = set()
for _, c in conditions:
    for i, dg in enumerate(c.degrees()):
        if dg:
            used_c.add(names[i])
for f in Eu:
    for i, dg in enumerate(f.degrees()):
        if dg:
            used_e.add(names[i])
key = lambda n: (n.rstrip('0123456789'), int(n.lstrip('abcdeghijklmnopqrstuvwxyz')))
print('  unknowns in the Cartesian conditions:', sorted(used_c, key=key))
print('  unknowns in the engine conditions:   ', sorted(used_e, key=key))
if mode == 'num':
    # the engine's conditions at the same random values: both systems non-zero (no comparison of zero sets possible)
    ev = {n: numvals[n] for n in names}
    vv = [fmpq(ev[n].numerator, ev[n].denominator) for n in names]
    print('  num mode: %d Cartesian conditions (values), engine values E at X^0:' % len(conditions),
          [str(f(*vv))[:30] for f in Eu[:3]])
    print('M114 CARTELIM L=%d seed=%d num: %s' % (L, seed, 'ROUND TRIP OK' if ok else 'FAILED'))
    sys.exit(0 if ok else 3)

# exact comparison over Q: both systems are triangular by degree (asserted). Degree of an unknown: a_n -> n+1, s_n -> n+2,
# nr_n, ni_n -> n+1, p_k, l_k -> 2k+2. The conditions of degree d are linear, with constant coefficients, in the unknowns
# of degree d, modulo the pivots already found; a fixed pivot preference gives a reduced form p = g(non-pivots), which is
# a reduced Groebner basis for any order with the pivots above the rest, hence determines the ideal: two systems have
# the same ideal iff they give the same pivots and the same g (asserted: no left-over in the non-pivot unknowns).
def udeg(n):
    base = n.rstrip('0123456789'); k = int(n[len(base):])
    return {'a': k + 1, 's': k + 2, 'nr': k + 1, 'ni': k + 1, 'p': 2 * k + 2, 'l': 2 * k + 2}[base]


PREF = {'s': 0, 'nr': 1, 'ni': 2, 'a': 3, 'p': 4, 'l': 5}


def trireduce(polys, label):
    """pivot on one polynomial at a time: the polynomial of lowest level (then fewest terms) that is affine, with a
    non-zero constant coefficient, in one of its unknowns (preference: highest level, then PREF); substitute it
    everywhere. Ideal-preserving. Returns the pivots {index: expression without pivots} and the polynomials left
    without such an unknown ('stuck', reduced)."""
    gens = U.gens()
    sub = {}
    def lev(f):
        ds = [udeg(names[i]) for i, dg in enumerate(f.degrees()) if dg]
        return max(ds) if ds else 0
    def red(f):
        if not sub or f.is_zero():
            return f
        return f.compose(*[sub.get(i, gens[i]) for i in range(len(names))])
    def cand(f):
        out = []
        for i, dg in enumerate(f.degrees()):
            if dg == 1 and f.derivative(i).total_degree() <= 0:
                out.append(i)
        return sorted(out, key=lambda i: (-udeg(names[i]), PREF[names[i].rstrip('0123456789')], names[i]))
    pool = [f for f in polys if not f.is_zero()]
    log = []
    stuck = []
    while True:
        pool = [g for g in (red(f) for f in pool) if not g.is_zero()]
        if not pool:
            break
        assert all(lev(f) > 0 for f in pool), (label, 'a non-zero constant: inconsistent')
        pool.sort(key=lambda f: (lev(f), len(f)))
        pick = None
        for f in pool:
            c = cand(f)
            if c:
                pick = (f, c[0])
                break
        if pick is None:
            stuck = pool
            break
        f, i = pick
        pool.remove(f)
        cv = f.derivative(i).coeffs()[0]
        e = gens[i] - f * (1 / cv)
        assert e.degrees()[i] == 0
        sub = {j: (v.compose(*[e if jj == i else gens[jj] for jj in range(len(names))]) if v.degrees()[i] else v)
               for j, v in sub.items()}
        sub[i] = e
        log.append(names[i])
    print('  %s: pivots in order:' % label, log, '; stuck:', len(stuck), [len(f) for f in stuck])
    return sub, stuck, red


subC, leftC, redC = trireduce([c for _, c in conditions], 'Cartesian')
subE, leftE, redE = trireduce(Eu, 'engine   ')
same = False
if not leftC and not leftE:
    # both ideals are graphs p = g(non-pivots): membership is substitution
    CinE = all(redE(c).is_zero() for _, c in conditions)
    EinC = all(redC(f).is_zero() for f in Eu)
    same = CinE and EinC
    print('  (2) ideal of the Cartesian conditions = ideal of the engine conditions (exact over Q; both triangular, '
          'membership by substitution): C in E %s, E in C %s:' % (CinE, EinC), 'OK' if same else 'FAIL')
else:
    # same pivots: I = <p - g> + <S> with g, S in Q[non-pivots]; equal ideals if the g agree modulo <S> and the <S>
    # agree. Sufficient test by linear algebra over Q: the Q-spans of the S coincide and every g difference lies in it.
    print('  (2) not triangular (stuck: Cartesian %d, engine %d)' % (len(leftC), len(leftE)))
    if set(subC) == set(subE):
        def span_rank(pols):
            mons = sorted(set(m for f in pols for m in f.monoms()))
            idx = {m: k for k, m in enumerate(mons)}
            A = fmpq_mat(len(pols), len(mons))
            for r_, f in enumerate(pols):
                for m, c in zip(f.monoms(), f.coeffs()):
                    A[r_, idx[m]] = c
            return A.rank()
        SC = [redE(f) for f in leftC]                  # the same substitution map if the g agree
        rE, rC, rU = span_rank(leftE), span_rank(SC), span_rank(leftE + SC)
        gdiff = [subC[i] - subE[i] for i in subC if not (subC[i] - subE[i]).is_zero()]
        rG = span_rank(leftE + gdiff) if gdiff else rE
        print('      same pivots; Q-ranks of the set-aside polynomials: engine %d, Cartesian %d, together %d; '
              'pivot expressions differing: %d (rank with them %d)' % (rE, rC, rU, len(gdiff), rG))
        same = rE == rC == rU == rG
        print('  (2) ideal of the Cartesian conditions = ideal of the engine conditions (exact over Q; same pivots, '
              'set-aside parts with the same Q-span, pivot expressions agreeing modulo it):', 'OK' if same else
              'UNDECIDED by this test')
        if not same and os.environ.get('SING2'):
            # Groebner bases of the two set-aside ideals in Q[non-pivots] (Singular): I_C in I_E iff red_E(S_C) and the
            # pivot differences lie in <S_E>; I_E in I_C iff red_C(S_E) and the differences lie in <S_C>
            from qslib import singular
            CH = int(os.environ.get('CHAR', '0'))
            SE, SCC = leftE, leftC
            SC_E, SE_C = [redE(f) for f in leftC], [redC(f) for f in leftE]
            allp = SE + SCC + SC_E + SE_C + gdiff
            vs = sorted(set(names[i] for f in allp for i, dg in enumerate(f.degrees()) if dg),
                        key=lambda n: (-udeg(n), PREF[n.rstrip('0123456789')], n))
            def tos2(f):
                if f.is_zero():
                    return '0'
                idx = [names.index(v) for v in vs]
                return singular.poly({tuple(e[i] for i in idx): Fr(int(c.p), int(c.q)) for e, c in
                                      f.to_dict().items()}, variables=vs, char=CH or None)   # params as variables
            prm = [v for v in os.environ.get('SING2_PARAMS', '').split(',') if v in vs]   # generic: Q(params)
            vs = [v for v in vs if v not in prm] + prm          # parameters last in the exponent tuples
            nv = len(vs) - len(prm)
            sc = singular.ring(CH, vs[:nv], 'dp', params=prm) + '\noption(redSB);\n'
            sc += 'ideal SE = ' + ',\n'.join(tos2(f) for f in SE) + ';\n'
            sc += 'ideal SC = ' + ',\n'.join(tos2(f) for f in SCC) + ';\n'
            sc += 'ideal CE = ' + ',\n'.join(tos2(f) for f in SC_E) + ';\n'
            sc += 'ideal EC = ' + ',\n'.join(tos2(f) for f in SE_C) + ';\n'
            sc += 'ideal GD = ' + (',\n'.join(tos2(f) for f in gdiff) if gdiff else '0') + ';\n'
            sc += 'ideal GE = std(SE); ideal GC = std(SC);\n'
            sc += singular.emit('CinE', 'size(reduce(CE, GE)) + size(reduce(GD, GE))') + '\n'
            sc += singular.emit('EinC', 'size(reduce(EC, GC)) + size(reduce(GD, GC))') + '\n'
            sc += singular.emit('dimE', 'dim(GE)') + '\n' + singular.emit('dimC', 'dim(GC)') + '\n'
            with open(os.path.join(HERE, 'runs', 'stuck_L%d_s%d_c%d%s.sing' % (L, seed, CH, '_gen' if prm else '')),
                      'w') as fh:
                fh.write(sc)
            print('      Singular script:', os.path.join(HERE, 'runs', 'stuck_L%d_s%d_c%d.sing' % (L, seed, CH)),
                  '; parameters of the coefficient field:', prm)
            run = singular.run(sc, timeout=int(os.environ.get('SING_TIMEOUT', '1500')))
            print('      Singular (%s) on the set-aside parts, %d variables: ok %s, %s' % (
                'Q' if not CH else 'mod %d' % CH, len(vs), run.ok, run.values))
            same = run.ok and run.values.get('CinE') == '0' and run.values.get('EinC') == '0'
            print('  (2) ideal of the Cartesian conditions = ideal of the engine conditions (same pivots; set-aside '
                  'parts compared by Groebner bases, %s):' % (('over Q(%s), i.e. at the generic point of these '
                  'unknowns' % ','.join(prm) if prm else 'exact over Q') if not CH else 'mod %d' % CH),
                  'OK' if same else 'FAIL')
tri_same = same
if os.environ.get('KILLING') and s0 == 0 and os.environ.get('JET'):
    # a Killing jet (M35 Fact 1_p: s = 0, m_v affine, a_n, p_n, l_n arbitrary): all conditions of both systems vanish
    import json
    jr = random.Random(2000 + seed)
    point = {i: (Fr(0) if n[0] == 's' or n[:2] in ('nr', 'ni') else Fr(jr.randint(-4, 4), jr.randint(1, 3)))
             for i, n in enumerate(names)}
    vv = [fmpq(point[i].numerator, point[i].denominator) for i in range(len(names))]
    def ev(f):
        r = f(*vv); return Fr(int(r.p), int(r.q))
    kE = all(ev(f) == 0 for f in Eu); kC = all(ev(c) == 0 for _, c in conditions)
    print('  Killing jet: engine conditions vanish %s, Cartesian conditions vanish %s' % (kE, kC))
    assert kE and kC
    def poly_out(f):
        return [[list(m), str(ev(c))] for m, c in sorted(f.items()) if ev(c) != 0]
    jet = dict(L=L, parameters={k: str(v) for k, v in par.items()},
               B=[poly_out(b) for b in B], psi=poly_out(psi),
               P=[str(ev(pk[k]) / fact[k]) for k in range(min(L + 1, len(pk)))],
               l=[str(ev(lk[k]) / fact[k]) for k in range(min(L + 1, len(lk)))],
               engine={n: '0' for n in ('s1', 'nr2', 'ni2', 'nr3', 'ni3')},
               note='a Killing jet (s = 0, m_v affine; a_n, p_n, l_n random); P, l are coefficient lists of t^k')
    with open(os.environ['JET'], 'w') as fh:
        json.dump(jet, fh, indent=0)
    print('  exact Killing stage-%d jet written to' % L, os.environ['JET'])
elif same and not leftE and os.environ.get('JET'):
    import json
    jr = random.Random(1000 + seed)
    point = {}
    for i, n in enumerate(names):
        if i not in subE:
            point[i] = Fr(jr.randint(-4, 4), jr.randint(1, 3))
    vv = [fmpq(point[i].numerator, point[i].denominator) if i in point else fmpq(0) for i in range(len(names))]
    for i, e in subE.items():
        r = e(*vv); point[i] = Fr(int(r.p), int(r.q))
    vv = [fmpq(point[i].numerator, point[i].denominator) for i in range(len(names))]
    def ev(f):
        if not hasattr(f, 'is_zero'):
            return Fr(f)
        r = f(*vv); return Fr(int(r.p), int(r.q))
    def poly_out(f):
        return [[list(m), str(ev(c))] for m, c in sorted(f.items()) if ev(c) != 0]
    assert all(ev(f) == 0 for f in Eu) and all(ev(c) == 0 for _, c in conditions)
    jet = dict(L=L, parameters={k: str(v) for k, v in par.items()},
               B=[poly_out(b) for b in B], psi=poly_out(psi),
               P=[str(ev(pk[k]) / fact[k]) for k in range(min(L + 1, len(pk)))],
               l=[str(ev(lk[k]) / fact[k]) for k in range(min(L + 1, len(lk)))],
               engine={n: str(point[i]) for i, n in enumerate(names) if n in ('s1', 'nr2', 'ni2', 'nr3', 'ni3', 's2')},
               note='a point of the engine stage-L variety (random non-pivot unknowns), its Cartesian jet; P, l are '
                    'coefficient lists of t^k')
    with open(os.environ['JET'], 'w') as fh:
        json.dump(jet, fh, indent=0)
    print('  exact stage-%d jet written to' % L, os.environ['JET'], '; engine line values', jet['engine'])
if os.environ.get('SING'):
    from qslib import singular
    # block order by level, highest level first (the systems are nearly triangular in it)
    vars_ = sorted(used_c | used_e, key=lambda n: (-udeg(n), PREF[n.rstrip('0123456789')], n))
    blocks = []
    for n in vars_:
        if blocks and blocks[-1][0] == udeg(n):
            blocks[-1][1] += 1
        else:
            blocks.append([udeg(n), 1])
    order = '(' + ','.join('dp(%d)' % k for _, k in blocks) + ')'
    def tos(f):
        if f.is_zero():
            return '0'
        idx = [names.index(v) for v in vars_]
        return singular.poly({tuple(e[i] for i in idx): Fr(int(c.p), int(c.q)) for e, c in f.to_dict().items()},
                             variables=vars_, char=CHAR or None)
    Cl = [c for _, c in conditions]
    CHAR = int(os.environ.get('CHAR', '0'))              # 0: over Q (exact); a prime: modular comparison (a CLAIM)
    script = singular.ring(CHAR, vars_, order) + '\noption(redSB);\n'
    script += 'ideal I = ' + ',\n'.join(tos(c) for c in Cl) + ';\n'
    script += 'ideal J = ' + ',\n'.join(tos(f) for f in Eu) + ';\n'
    script += 'ideal SI = std(I); ideal SJ = std(J);\n'
    script += singular.emit('IinJ', 'size(reduce(I, SJ))') + '\n' + singular.emit('JinI', 'size(reduce(J, SI))') + '\n'
    script += singular.emit('dimI', 'dim(SI)') + '\n' + singular.emit('nI', 'size(SI)') + '\n'
    script += singular.emit('one', 'reduce(1, SI)') + '\n'
    with open(os.path.join(HERE, 'runs', 'cartelim_L%d_s%d_c%d.sing' % (L, seed, CHAR)), 'w') as fh:
        fh.write(script)
    run = singular.run(script, timeout=1800, cores=None)
    print('  Singular ok:', run.ok, run.values)
    ssame = run.ok and run.values.get('IinJ') == '0' and run.values.get('JinI') == '0'
    print('  (2s) Singular: ideal of the Cartesian conditions = ideal of the engine conditions (both ways, %s):'
          % ('over Q' if not CHAR else 'mod %d' % CHAR), 'OK' if ssame else 'FAIL')
    same = tri_same or ssame
allok = ok and same
print('M114 CARTELIM L=%d seed=%d: %s  (%.1f s)' % (L, seed, 'ALL OK' if allok else 'FAILED', time.time() - t00))
sys.exit(0 if allok else 3)
