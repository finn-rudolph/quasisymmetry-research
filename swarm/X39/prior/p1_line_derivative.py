"""X39 prior-art check, first test: is the invariant stage-L obstruction at the crossing the derivative ALONG THE
SYMMETRY LINE (d_x) of the stage-(L-1) obstruction?

Setting: M63 (`swarm/M63/result.md`, facts f306189d, 584ee5f0). At an invariant stage-(L-1) jet y at the crossing,
the stage-L obstruction space is the left kernel K^(L) of the five fibre-direction columns on the z-type invariant
rows of Phi_(L-4) (the z-free rows are met by the level-(L-1) kernel, M63 verdict 1). A functional lam on the
stage-(L-1) rows (degree L-5) gives the functional lam o d_x on the stage-L rows (degree L-4):
(lam o d_x)[x^a y^b z^c] = a lam[x^(a-1) y^b z^c]. d_x commutes with the half-turn about e_x, so it preserves the
invariant sector, and lam o d_x vanishes on z-free rows when lam does.

Tests (all exact over Q):
  T1  at random rational points of (h, g, s, 3-jet, 4-jet), L = 10..Lmax: dim of (K^(L-1) o d_x) inside K^(L)
      (d_x: along the symmetry line).
  T2  the same for the sector-preserving second-order lifts of K^(L-2) (d_xx: line twice; d_zz: axis twice; d_yz;
      d_yy), and the dimension of K^(L) inside the span of all lifts ("new" functionals = the rest).
  T3  symbolic identity (h, g, s, 3-jet, 4-jet indeterminates): M63's explicit stage-9 functionals l1..l4 (NOTES
      item 12) composed with d_x annihilate the five stage-10 columns; whether the pull-back of M63's stage-10 l5
      (result.md Sec. 5, with Omega in intrinsic form) by d_x, times 2240 h s, annihilates the five stage-9 columns.
  T4  the same as T1 at s = 0 (h, g, jet random).

Engine: the M63 referee's independent engine `swarm/M63/review/ref_stages.py` (python-flint over Q; no code of
M16/M21/M40/M63), whose head (definitions, background through level 4, `respond`) is executed verbatim here.
usage (repository root): swarm/sw run X39 swarm/X39/prior/p1_line_derivative.py [Lmax [Lmin]]   (default 12, 9;
  `15` takes 7 s; `9 6` gives the stages 6-9 dimensions)
Written 2026-11-21 by the brief writer of X39 (Claude Opus 5.5).
"""
import sys
import time
import random
from fractions import Fraction

T0 = time.time()
SRC = 'swarm/M63/review/ref_stages.py'
MARK = '# ---------------------------------------------------------------- stages L = 9, 10, 11'
src = open(SRC).read()
assert MARK in src
ns = {'__name__': 'ref_stages_head'}
exec(compile(src.split(MARK)[0], SRC + ' (head)', 'exec'), ns)
E = type('E', (), ns)            # attribute access to the engine's names
fmpq, fmpq_mat, ctx = E.fmpq, E.fmpq_mat, E.ctx
ZERO, ONE, cst, NV = E.ZERO, E.ONE, E.cst, E.NV
h, g, s = E.h, E.g, E.s
x, y, z = E.x, E.y, E.z

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
LMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 9


def columns(L):
    """the five fibre-direction columns of stage L on the invariant rows of Phi_(L-4) (as in ref_stages.py)"""
    n = L - 2
    for m_ in (n, n + 1):
        if m_ not in E.LV:
            E.LV[m_] = E.Level(m_)
    ren, imn = E.ReIm(n)
    rem, imm = E.ReIm(n - 1)
    rem2, _ = E.ReIm(n - 2)
    dirs = {'G': E.respond(E.gel(imn), n, False), 'SH': E.respond(E.stream(ren), n, False),
            'SB': E.respond(E.stream(x ** n), n, False),
            'K': E.respond(E.add((ONE, E.kkel(rem)), (-(h + s), E.stream((x * x + y * y) * rem2))), n, False),
            'X0': E.respond(E.add((cst(2) * h + s, E.gel(imm)), (-s, E.stream(rem))), n - 1, True)}
    cols = {k: {m: c for m, c in E.dPsi_part(v[0], v[1], L - 4).items() if not c.is_zero()} for k, v in dirs.items()}
    inv = [m for m in E.mons(L - 4) if (m[1] + m[2]) % 2 == 1]
    zt = [m for m in inv if m[2] >= 1]
    assert all(m in inv for cc in cols.values() for m in cc)
    return cols, zt


DIRS = ['G', 'SH', 'SB', 'K', 'X0']


def evaluator(vals):
    sub = [ctx.from_dict({(0,) * NV: v}) for v in vals]

    def ev(p):
        return p.compose(x, y, z, *sub).to_dict().get((0,) * NV, fmpq(0))
    return ev


def colmat(cols, zt, ev):
    M = fmpq_mat(len(zt), 5)
    for j, k in enumerate(DIRS):
        for i, m in enumerate(zt):
            M[i, j] = ev(cols[k].get(m, ZERO))
    return M


def nullspace_rows(A):
    """basis of {v : A v = 0} for an fmpq_mat A (r x c), as lists of fmpq"""
    R, rk = A.rref()
    r, c = A.nrows(), A.ncols()
    piv = []
    for i in range(r):
        j = next((j for j in range(c) if R[i, j] != 0), None)
        if j is not None:
            piv.append((i, j))
    pc = {j for _, j in piv}
    basis = []
    for f in range(c):
        if f in pc:
            continue
        v = [fmpq(0)] * c
        v[f] = fmpq(1)
        for i, j in piv:
            v[j] = -R[i, f]
        basis.append(v)
    return basis


def left_kernel(M):
    """basis of {lam : lam^T M = 0}"""
    return nullspace_rows(M.transpose())


def rank_of(vecs, ncols):
    if not vecs:
        return 0
    A = fmpq_mat(len(vecs), ncols)
    for i, v in enumerate(vecs):
        for j, e in enumerate(v):
            A[i, j] = e
    return A.rank()


def lift(lam, zt_lo, zt_hi, op):
    """(lam o op) on the rows zt_hi; op in 'x', 'xx', 'yy', 'zz', 'yz'"""
    idx = {m: i for i, m in enumerate(zt_lo)}
    out = []
    for (a, b, c) in zt_hi:
        if op == 'x':
            src_, w = (a - 1, b, c), a
        elif op == 'xx':
            src_, w = (a - 2, b, c), a * (a - 1)
        elif op == 'yy':
            src_, w = (a, b - 2, c), b * (b - 1)
        elif op == 'zz':
            src_, w = (a, b, c - 2), c * (c - 1)
        elif op == 'yz':
            src_, w = (a, b - 1, c - 1), b * c
        else:
            raise ValueError(op)
        out.append(lam[idx[src_]] * w if (w and src_ in idx) else fmpq(0))
    return out


def annihilates(vec, M):
    return all(sum((vec[i] * M[i, j] for i in range(M.nrows())), fmpq(0)) == 0 for j in range(M.ncols()))


def intersection_dim(vecs, M):
    """dim of span(vecs) intersected with the left kernel of M (vecs assumed independent)"""
    if not vecs:
        return 0
    A = fmpq_mat(M.ncols(), len(vecs))        # column i = vecs[i]^T M
    for i, v in enumerate(vecs):
        for j in range(M.ncols()):
            A[j, i] = sum((v[r] * M[r, j] for r in range(M.nrows())), fmpq(0))
    return len(vecs) - A.rank()


print('engine head executed (%.1fs)' % (time.time() - T0), flush=True)
COLS = {}
for L in range(LMIN, LMAX + 1):
    COLS[L] = columns(L)
    print('stage %2d: columns built, %d z-type invariant rows (%.1fs)' % (L, len(COLS[L][1]), time.time() - T0), flush=True)

allok = True


def report(label, ok):
    global allok
    allok &= bool(ok)
    print('   %-96s %s' % (label, ok), flush=True)


# ------------------------------------------------------------------ T1 / T2 / T4: lifts of lower kernels
# For each stage L: lifts of K^(L-1) by d_x (along the symmetry line) and of K^(L-2) by the sector-preserving
# second-order operators d_xx (line twice), d_zz (axis twice), d_yz, d_yy; for each family the dimension of its span
# inside K^(L); then the dimension of K^(L) inside the span of all lifts ("new" = dim K^(L) minus that).
OPS1 = ['x']
OPS2 = ['xx', 'zz', 'yz', 'yy']


def indep(vecs, ncols):
    basis = []
    for v in vecs:
        if any(e != 0 for e in v) and rank_of(basis + [v], ncols) > len(basis):
            basis.append(v)
    return basis


for tag, seeds, szero in (('T1/T2 (h g s != 0)', (1, 2, 3), False), ('T4 (s = 0)', (4, 5), True)):
    print('%s: random rational points of (h, g, s, 3-jet, 4-jet)' % tag, flush=True)
    for seed in seeds:
        rnd = random.Random(seed)
        vals = [fmpq(rnd.randint(-9, 9) or 1, rnd.randint(1, 7)) for _ in range(NV - 3)]
        if szero:
            vals[2] = fmpq(0)
        ev = evaluator(vals)
        Ms = {L: colmat(COLS[L][0], COLS[L][1], ev) for L in COLS}
        Ks = {L: left_kernel(Ms[L]) for L in COLS}
        dims = ' '.join('K%d=%d' % (L, len(Ks[L])) for L in sorted(Ks))
        print('  seed %d: (h,g,s) = (%s, %s, %s); rank of the columns %s; %s' % (
            seed, vals[0], vals[1], vals[2], [Ms[L].rank() for L in sorted(Ms)], dims), flush=True)
        for L in range(max(10, LMIN + 1), LMAX + 1):
            nz = len(COLS[L][1])
            fam = {}
            fam['K%d o d_x' % (L - 1)] = [lift(lam, COLS[L - 1][1], COLS[L][1], 'x') for lam in Ks[L - 1]]
            if L - 2 in Ks:
                for op in OPS2:
                    fam['K%d o d_%s' % (L - 2, op)] = [lift(lam, COLS[L - 2][1], COLS[L][1], op) for lam in Ks[L - 2]]
            parts = []
            allv = []
            for nm, vs in fam.items():
                b = indep(vs, nz)
                allv += b
                parts.append('%s %d/%d' % (nm, intersection_dim(b, Ms[L]), len(b)))
            B = indep(allv, nz)
            inter = intersection_dim(B, Ms[L])
            print('   stage %d (dim K = %d): [in K / dim of family]  %s;  all lifts: span %d, in K %d, new %d' % (
                L, len(Ks[L]), ', '.join(parts), len(B), inter, len(Ks[L]) - inter), flush=True)
            dxin = intersection_dim(indep(fam['K%d o d_x' % (L - 1)], nz), Ms[L])
            # regression check: the expected values are the pattern observed in the first run (all transfer at
            # s = 0, all but one at s != 0), not a prediction
            want = len(Ks[L - 1]) if szero else len(Ks[L - 1]) - 1
            report('seed %d, stage %d: dim (K^(%d) o d_x  in  K^(%d)) = %d (expected %d)' % (seed, L, L - 1, L, dxin, want),
                   dxin == want)

# ------------------------------------------------------------------ T3: symbolic identities
if 9 in COLS and 10 in COLS:
    print('T3: symbolic identities in (h, g, s, 3-jet, 4-jet)', flush=True)
    hs2 = h + cst(2) * s
    l9 = {'l1 = [z^5]': {(0, 0, 5): ONE}, 'l2 = [yz^4]': {(0, 1, 4): ONE},
          'l3 = [x^2z^3]+[y^2z^3]': {(2, 0, 3): ONE, (0, 2, 3): ONE},
          'l4 = [x^2yz^2]+3[y^3z^2]-12(h+2s)[x^2z^3]': {(2, 1, 2): ONE, (0, 3, 2): cst(3), (2, 0, 3): cst(-12) * hs2}}
    cols10, zt10 = COLS[10]
    for name, lam in l9.items():
        lam_dx = {}
        for (a, b, c), w in lam.items():          # (lam o d_x)[x^(a+1) y^b z^c] = (a+1) lam[x^a y^b z^c]
            lam_dx[(a + 1, b, c)] = cst(a + 1) * w
        ok = all(sum((w * cols10[k].get(m, ZERO) for m, w in lam_dx.items()), ZERO).is_zero() for k in DIRS)
        report('stage-9 %s composed with d_x annihilates the five stage-10 columns identically' % name, ok)
    # M63's stage-10 l5 (result.md Sec. 5, intrinsic Omega), pulled back by d_x to stage 9, times 2240 h s
    q_, uy_x2, ux_xy, chi_x2y = E.q_, E.uy_x2, E.ux_xy, E.chi_x2y
    Om = (cst(-13440) * h * uy_x2 - cst(20160) * h * ux_xy + cst(53760) * s * chi_x2y
          + q_ * (cst(134400) * h * h + cst(134400) * h * s - cst(107520) * s * s)
          + cst(967680) * h ** 3 * s - cst(436800) * h * h * g * s + cst(322560) * h * h * s * s
          - cst(430080) * h * g * s * s - cst(967680) * h * s ** 3 - cst(40320) * h * s + cst(3360) * g * s)
    P = cst(2240) * h * s
    l5_10 = {(3, 2, 1): P, (1, 4, 1): cst(2) * P, (3, 1, 2): cst(-2) * hs2 * P, (1, 3, 2): cst(2) * hs2 * P, (3, 0, 3): -Om}
    ok10 = all(sum((w * cols10[k].get(m, ZERO) for m, w in l5_10.items()), ZERO).is_zero() for k in DIRS)
    report('control: 2240 h s l5^(10) (M63) annihilates the five stage-10 columns identically', ok10)
    pull = {}
    for (a, b, c), w in l5_10.items():
        assert a >= 1
        pull[(a - 1, b, c)] = w * cst(Fraction(1, a))     # lam[x^(a-1)..] = l5[x^a..] / a
    cols9, zt9 = COLS[9]
    ok9 = all(sum((w * cols9[k].get(m, ZERO) for m, w in pull.items()), ZERO).is_zero() for k in DIRS)
    report('finding: the pull-back of 2240 h s l5^(10) by d_x is NOT a stage-9 functional (fails on a stage-9 column)', not ok9)
    print('   stage-9 columns not annihilated by the pull-back: %s' % [k for k in DIRS if not sum(
        (w * cols9[k].get(m, ZERO) for m, w in pull.items()), ZERO).is_zero()])
    # negative control: a perturbed pull-back must fail
    bad = dict(pull)
    bad[(2, 0, 3)] = bad[(2, 0, 3)] + h * s
    okbad = all(sum((w * cols9[k].get(m, ZERO) for m, w in bad.items()), ZERO).is_zero() for k in DIRS)
    report('negative control: the pull-back with [x^2z^3]-coefficient + h s is NOT a stage-9 functional', not okbad)
    print('stage-9 fifth functional (pull-back), coefficients:')
    for m, w in sorted(pull.items()):
        print('   [x^%d y^%d z^%d]: %s' % (m[0], m[1], m[2], w))
print('ALL CHECKS PASS' if allok else 'SOME CHECK FAILED', '(%.1fs)' % (time.time() - T0))
