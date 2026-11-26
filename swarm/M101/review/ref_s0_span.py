"""Referee of M101: the span facts of M101's T5 by a second engine, at random rational jets.

Engine: the M96 referee's code (swarm/M96/review/ref_lemma1.py, loaded unchanged up to its background section: the
system chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1 written from its definitions over Q, python-flint;
no M40 engine, no Q-model). Here: an invariant background through level 4 at random rational (h, g, s), invariant
level-3 and level-4 kernel values (as M101's Bareiss run: its columns involve e3_*, e4_*, h, g only).

Coordinate-free form of the span facts. Let W be the space of odd first-order perturbations of levels 6, 7, 8 that
solve the linearised level-6, -7, -8 equations (so their stage-7 and stage-8 columns vanish: checked), and
V = {stage-9 column of X : X in W} (9 odd rows). Each X in W is a tangent vector of M40's jet space whose column in M
is zero on the stages <= 8 and equals its stage-9 column there, so V lies in col C (in M40's row labels; row
scalings of M40 do not matter for unit vectors). Claims tested (M101 T5, at s = 0): e_311, e_131 in V, and
e_302 + c e_122 in V for one c (M101: c = -3); z-free rows in V ((T1)). Control: the same at s != 0, where M101 found
e_311 and e_302 - 3 e_122 NOT in col C (W is all of the legitimate level 6-8 directions only if consistency is the
only constraint; a negative answer here is consistent with M101, not a proof of it).
usage (repository root): swarm/sw run M101 swarm/M101/review/ref_s0_span.py [seed]
Written 2026-11-26 by the referee of M101 (Claude Opus 5.5).
"""
import sys, time, random
from fractions import Fraction
src = open('swarm/M96/review/ref_lemma1.py').read()
cut = src.index('# ---------------------------------------------------------------- background')
G = {'__name__': 'ref_lemma1_engine'}
exec(compile(src[:cut], 'swarm/M96/review/ref_lemma1.py', 'exec'), G)
t0 = time.time()
ctx, x, y, z = G['ctx'], G['x'], G['y'], G['z']
ZERO, ONE, cst, grad, lap, dot, bysp, deg_part, mon, mons, is_inv, Lin, resid, rows_at, Level = (
    G[k] for k in ('ZERO', 'ONE', 'cst', 'grad', 'lap', 'dot', 'bysp', 'deg_part', 'mon', 'mons', 'is_inv', 'Lin',
                   'resid', 'rows_at', 'Level'))
NV = len(G['VARS'])
from flint import fmpq_mat, fmpq

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
rnd = random.Random(seed)
L3, L4 = Level(3), Level(4)


def val(f):
    """a constant fmpq_mpoly -> fmpq"""
    d = f.to_dict()
    assert all(sum(e) == 0 for e in d), 'non-constant'
    return d.get((0,) * NV, fmpq(0))


def background(h0, g0, s0):
    h, g, s = cst(h0), cst(g0), cst(s0)
    u12 = h - cst(Fraction(1, 2)) * g
    u21 = cst(2) * s - h + cst(Fraction(1, 2)) * g
    chi = z + h * x * y + x * z
    u = [u12 * y + z, u21 * x, ONE - x]
    for n in (1, 2):
        assert not rows_at(resid(chi, u), n), 'the 2-jet fails at level %d' % n
    for Ln in (L3, L4):
        pc, pu = Ln.solve({k: -c for k, c in rows_at(resid(chi, u), Ln.n).items()})
        inv_free = [j for j in Ln.free if is_inv(*Ln.unk[j])]
        kc, ku = Ln.kernel({j: cst(Fraction(rnd.randint(-30, 30), rnd.randint(1, 9))) for j in inv_free})
        chi = chi + pc + kc
        u = [u[i] + pu[i] + ku[i] for i in range(3)]
    for n in (1, 2, 3, 4):
        assert not rows_at(resid(chi, u), n), 'background fails at level %d' % n
    return chi, u


def run(h0, g0, s0):
    chi, u = background(h0, g0, s0)
    Bv = grad(chi)
    Fv = dot(Bv, Bv)
    gF = grad(Fv)
    unk = []
    for n in (6, 7, 8):
        for m in mons(n):
            if not is_inv('chi', m):
                unk.append((n, mon(m), [ZERO] * 3))
        for c in range(3):
            for m in mons(n - 1):
                if not is_inv('u%d' % c, m):
                    du = [ZERO] * 3
                    du[c] = mon(m)
                    unk.append((n, ZERO, du))
    rowkeys, eqcols, stcols = {}, [], []
    for (n, dc, du) in unk:
        r = {}
        for lev in (6, 7, 8):
            if lev < n:
                continue
            for k, c in rows_at(Lin((chi, u), dc, du), lev).items():
                r[(lev,) + k] = val(c)
        for k in r:
            rowkeys.setdefault(k, len(rowkeys))
        eqcols.append(r)
        e = dot(du, gF) + dot(u, grad(cst(2) * dot(Bv, grad(dc))))
        st = {}
        for kk in (3, 4, 5):
            for m, c in bysp(lap(deg_part(e, kk + 2))).items():
                if (m[1] + m[2]) % 2 == 0 and not c.is_zero():
                    st[(kk + 4, m)] = val(c)
        stcols.append(st)
    nr, nc = len(rowkeys), len(unk)
    A = fmpq_mat(nr, nc)
    for j, r in enumerate(eqcols):
        for k, v in r.items():
            A[rowkeys[k], j] = v
    R, rk = A.rref()
    piv = []
    for i in range(rk):
        piv.append(next(j for j in range(nc) if R[i, j] != 0))
    free = [j for j in range(nc) if j not in set(piv)]
    null = []
    for f in free:
        v = [fmpq(0)] * nc
        v[f] = fmpq(1)
        for i, pj in enumerate(piv):
            v[pj] = -R[i, f]
        null.append(v)
    strows = sorted({k for st in stcols for k in st})
    img = {}
    for v in null:
        col = {k: sum((v[j] * stcols[j].get(k, fmpq(0)) for j in range(nc) if v[j] != 0), fmpq(0)) for k in strows}
        for k, c in col.items():
            img.setdefault(k, []).append(c)
    low = [k for k in strows if k[0] < 9 and any(c != 0 for c in img[k])]
    r9 = [(9, m) for m in mons(5) if (m[1] + m[2]) % 2 == 0]
    Vm = [[img.get(k, [fmpq(0)] * len(null))[t] for t in range(len(null))] for k in r9]    # 9 x dim W

    def rank(rows):
        return fmpq_mat(len(rows), len(rows[0]), [c for r in rows for c in r]).rank()
    rV = rank(Vm)
    lab = {k: '%d%d%d' % k[1] for k in r9}

    def inV(vec):
        return rank([row + [vec[i]] for i, row in enumerate(Vm)]) == rV
    unit = lambda m: [fmpq(1) if k[1] == m else fmpq(0) for k in r9]                     # noqa: E731
    res = {}
    for m in ((5, 0, 0), (3, 2, 0), (1, 4, 0), (3, 1, 1), (1, 3, 1), (3, 0, 2), (1, 2, 2), (1, 1, 3), (1, 0, 4)):
        res['%d%d%d' % m] = inV(unit(m))
    d31 = [a - b for a, b in zip(unit((3, 1, 1)), unit((1, 3, 1)))]
    res['311-131'] = inV(d31)
    # which e_302 + c e_122 lie in V: intersect V with span(e_302, e_122)
    cs = None
    i302, i122 = [k[1] for k in r9].index((3, 0, 2)), [k[1] for k in r9].index((1, 2, 2))
    for cand in range(-12, 13):
        vec = [fmpq(0)] * 9
        vec[i302], vec[i122] = fmpq(1), fmpq(cand)
        if inV(vec):
            cs = cand
    m3 = [fmpq(0)] * 9
    m3[i302], m3[i122] = fmpq(1), fmpq(-3)
    res['302-3*122'] = inV(m3)
    print('(h, g, s) = (%s, %s, %s): %d odd unknowns of levels 6-8, %d linearised equations of levels 6-8, rank %d; '
          'dim W = %d; stage-7/8 columns of W non-zero on rows %s; dim V = %d (%.0fs)'
          % (h0, g0, s0, nc, nr, rk, len(null), low, rV, time.time() - t0), flush=True)
    print('   in V: %s; e_302 + c e_122 in V for integer c in [-12, 12]: c = %s'
          % (', '.join('%s %s' % (k, v) for k, v in res.items()), cs), flush=True)
    return res, low


allok = True
for trial in range(2):
    h0 = Fraction(rnd.randint(-20, 20) or 1, rnd.randint(1, 7))
    g0 = Fraction(rnd.randint(-20, 20) or 1, rnd.randint(1, 7))
    res, low = run(h0, g0, Fraction(0))
    ok = (not low and res['311'] and res['131'] and res['302-3*122'] and res['500'] and res['320'] and res['140'])
    print('   s = 0: e_311, e_131, e_302 - 3 e_122 and the z-free rows in V (stage-7/8 columns of W zero): %s' % ok)
    allok &= ok
    s0 = Fraction(rnd.randint(1, 20), rnd.randint(1, 7))
    res, low = run(h0, g0, s0)
    print('   control s = %s: e_311 in V: %s, e_302 - 3 e_122 in V: %s, e_311 - e_131 in V: %s (M101: False, False, True)'
          % (s0, res['311'], res['302-3*122'], res['311-131']))
print('\nALL CHECKS PASS' if allok else '\nSOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
