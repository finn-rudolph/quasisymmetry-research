# Last updated 2026-11-19 17:00 by M59
"""biv59.py: bivariate fixed-support certificate of (AX0_2)(i) (stage 10) mod one prime, for many primes.
M57's engine (swarm/M57/biv_cert.py, refereed as a tool) adapted to this system:
  - system = the exact export over Q[h, s] (ax0_q59.py; 45 equations in x = k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, plus the
    guard row T2 * gM - 1), sha256 checked; parameters (h, s) play the roles of (h0, g0);
  - Pade step: the random combination by split int64 products (no object arrays), numerators only for the unknowns that
    are non-zero on the horizontal line (nzu, decided there), so the vertical lines carry len(nzu) columns, not n.
Method unchanged: series in s on L vertical lines h = a_j, one horizontal line s = b* (series in h) fixing the scale
of every vertical line, Pade per line, dense interpolation in h; spare lines (the interpolated coefficients above the
h-degree seen on the horizontal line must vanish); D(h, b*) compared with the horizontal line; canonical normalisation
(D's coefficient at its lex-largest monomial = 1).  Output per prime OUTDIR/bp_<P>.npz: D (dense, uint32), N
(numerators of the non-zero unknowns, dense, uint32), nzu, top.
The canonical solution u = A(h, s)^(-1) e of the fixed square system (pivot unknowns of STRUCT, equations = the pivot
monomials) is N / D.  Nothing here has to be trusted: the certificate is checked exactly afterwards
(verify59_flint.py, verify59_sing.py).
usage: biv59.py STRUCT OUTDIR --primes i0:i1 --L L --NV NV --NH NH [--workers 3] [--plane EXPORT.json] [--Donly]"""
import sys, os, json, time, random
from fractions import Fraction
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'M57'))
import numpy as np
import cert_line as cl
from flint import nmod_mat, nmod_poly
import scipy.sparse as sp

ROOT = os.path.dirname(os.path.dirname(HERE))
PLANE = os.path.join(HERE, 'work', 'm2iq_L10.json')
PLANE_SHA = '63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d'
UNK = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def load_plane():
    if os.path.basename(PLANE) == 'm2iq_L10.json':
        assert cl.sha256_file(PLANE) == PLANE_SHA, 'export file changed'
    E = json.load(open(PLANE))
    names = E['names']
    assert [x for x in E['active'] if x not in ('h', 's')] == UNK[:len(E['active']) - 2], E['active']
    unk = [x for x in E['active'] if x not in ('h', 's')]
    ih, is_ = names.index('h'), names.index('s')
    ju = [names.index(x) for x in unk]

    def conv(d, t2):
        out = {}
        for es, c in d.items():
            e = [int(x) for x in es.split(',')]
            key = (e[ih], e[is_], tuple(e[j] for j in ju) + (t2,))
            out[key] = out.get(key, 0) + Fraction(c)
        return {k: v for k, v in out.items() if v}
    polys = [conv(eq, 0) for eq in E['equations']]
    G = conv(E['gM'], 1)
    z = (0, 0, (0,) * (len(unk) + 1))
    G[z] = G.get(z, 0) - 1
    polys.append(G)
    return polys, len(unk) + 1


def build(structf):
    polys, nx = load_plane()
    st = json.load(open(structf))
    piv_unk = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
    rowpos = {tuple(m): a for a, m in enumerate(st['pivot_monomials'])}
    byx = []
    for F in polys:
        d = {}
        for (a, b, e), c in F.items():
            d.setdefault(e, {})[(a, b)] = c
        byx.append(d)
    ent = []
    for c, (i, m) in enumerate(piv_unk):
        for e, bp in byx[i].items():
            mu = tuple(x + y for x, y in zip(m, e))
            if mu in rowpos:
                ent.append((rowpos[mu], c, bp))
    return st, piv_unk, rowpos, ent, nx


STRUCT = None
DONLY = False


def setup(structf):
    global STRUCT, piv_unk, rowpos, ent, n, one, amax, bmax, rows, cols, NX
    STRUCT = structf
    st, piv_unk, rowpos, ent, NX = build(structf)
    n = len(piv_unk)
    one = rowpos[(0,) * NX]
    amax = max(a for _, _, bp in ent for (a, b) in bp)
    bmax = max(b for _, _, bp in ent for (a, b) in bp)
    rows = np.array([r for r, _, _ in ent])
    cols = np.array([c for _, c, _ in ent])


def series_C(C, N, t0, P):
    """C: (kmax+1, nent) coefficients of the entries in the line variable u; power series (N terms) of the canonical
    solution A(u)^(-1) e in s = u - t0.  None if A(t0) is singular.  (M57's code, unchanged.)"""
    kmax = C.shape[0] - 1
    B = []
    for j in range(kmax + 1):
        acc = np.zeros(len(ent), dtype=np.int64)
        for k in range(j, kmax + 1):
            acc = (acc + C[k] * (comb(k, j) * pow(t0, k - j, P) % P) % P) % P
        B.append(acc)
    A0 = np.zeros((n, n), dtype=np.int64)
    np.add.at(A0, (rows, cols), B[0])
    A0 %= P
    try:
        Ai = nmod_mat(A0.tolist(), P).inv()
    except ZeroDivisionError:
        return None
    Ai = np.array(Ai.tolist(), dtype=object).astype(np.int64)
    Ahi, Alo = Ai >> 16, Ai & 0xFFFF
    rr = np.concatenate([rows] * kmax)
    cc = np.concatenate([cols + n * (j - 1) for j in range(1, kmax + 1)])
    vv = np.concatenate(B[1:])
    Bc = sp.coo_matrix((vv, (rr, cc)), shape=(n, n * kmax)).tocsr()
    Bc.sum_duplicates()
    Bc.data %= P
    Bhi, Blo = Bc.copy(), Bc.copy()
    Bhi.data, Blo.data = Bc.data >> 16, Bc.data & 0xFFFF
    X = np.zeros((N + kmax, n), dtype=np.int64)
    e = np.zeros(n, dtype=np.int64)
    e[one] = 1
    X[kmax] = cl._split_dot(Ahi, Alo, e, P)
    for j in range(1, N):
        stack = X[j:j + kmax][::-1].reshape(-1)
        rhs = cl._split_dot(Bhi, Blo, stack, P)
        X[kmax + j] = cl._split_dot(Ahi, Alo, (P - rhs) % P, P)
    return X[kmax:]


WCACHE = {}


def pade(P, t0, X, margin, colsel):
    """cert_line.per_prime_series with the same random combination (weights from random.Random(5)), computed by split
    int64 products; numerators only for the columns colsel (None: all).  Returns (D coefficients in u, monic;
    numerator coefficient matrix (deg+1, len(colsel)); (deg num, deg den) of the combination)."""
    N, nn = X.shape
    if (P, nn) not in WCACHE:
        rw = random.Random(5)
        WCACHE[(P, nn)] = np.array([rw.randrange(1, P) for _ in range(nn)], dtype=np.int64)
    w = WCACHE[(P, nn)]
    y = ((X @ (w >> 16)) % P * 65536 + X @ (w & 0xFFFF)) % P
    f = nmod_poly([int(c) for c in y], P)
    m = nmod_poly([0] * N + [1], P)
    num, den = cl.ratrec_poly(f, m, P, (N - margin) // 2)
    assert den.degree() >= 0 and num.degree() + den.degree() + margin <= N, \
        'reconstruction not certain: deg num %d, deg den %d, N %d' % (num.degree(), den.degree(), N)
    shift = nmod_poly([(-t0) % P, 1], P)
    Dt = den.compose(shift)
    lc = pow(int(Dt.coeffs()[-1]), -1, P)
    Dt = Dt * lc
    sel = range(nn) if colsel is None else colsel
    outc, top = [], 0
    for j in sel:
        xs = nmod_poly(X[:, j].tolist(), P)
        Ns = xs.mul_low(den, N)
        d = Ns.degree()
        assert d + margin <= N, 'numerator %d not of low degree: %d, N %d' % (j, d, N)
        c = [int(v) for v in (Ns.compose(shift) * lc).coeffs()]
        top = max(top, len(c) - 1)
        outc.append(c)
    Cm = np.zeros((top + 1, len(outc)), dtype=np.int64)
    for j, c in enumerate(outc):
        Cm[:len(c), j] = c
    return [int(c) for c in Dt.coeffs()], Cm, (num.degree(), den.degree())


def line(C, N, rng, P, colsel):
    while True:
        t0 = rng.randrange(1, P)
        X = series_C(C, N, t0, P)
        if X is not None:
            break
    return pade(P, t0, X, 12, colsel)


def one_prime(args):
    pidx, outdir, L, NV, NH = args
    P = cl.PRIMES[pidx]
    out = os.path.join(outdir, 'bp_%d.npz' % P)
    if os.path.exists(out):
        return 'exists %s' % out
    t = time.time()
    E = np.zeros((len(ent), amax + 1, bmax + 1), dtype=np.int64)
    for j, (_, _, bp) in enumerate(ent):
        for (a, b), q in bp.items():
            E[j, a, b] = cl.mod_coef(q, P)
    rng = random.Random(4242 + pidx)
    bs = rng.randrange(1, P)
    bpw = np.array([pow(bs, k, P) for k in range(bmax + 1)], dtype=np.int64)
    Ch = np.zeros((amax + 1, len(ent)), dtype=np.int64)
    for k in range(bmax + 1):
        Ch = (Ch + (E[:, :, k].T * bpw[k]) % P) % P
    Dh, Cmh, degh = line(Ch, NH, rng, P, None)
    # unknowns with a non-zero numerator on the horizontal line (a polynomial vanishing on a random line is zero w.h.p.;
    # a wrong choice would only make the exact check fail)
    nzu = np.array([i for i in range(n) if Cmh[:, i].any()], dtype=np.int64)
    if DONLY:
        nzu = nzu[:0]
    Dh_poly = nmod_poly(Dh, P)
    dh_D = len(Dh) - 1
    dh_N = Cmh.shape[0] - 1
    if max(dh_D, 0 if DONLY else dh_N) + 1 > L:
        return 'ERROR prime %d: h-degrees D %d, numerators %d need more than L = %d lines' % (P, dh_D, dh_N, L)
    avals, Dl, Cl = [], [], []
    for j in range(L):
        while True:
            a = rng.randrange(1, P)
            if a not in avals:
                break
        apw = np.array([pow(a, k, P) for k in range(amax + 1)], dtype=np.int64)
        Cv = np.zeros((bmax + 1, len(ent)), dtype=np.int64)
        for k in range(amax + 1):
            Cv = (Cv + (E[:, k, :].T * apw[k]) % P) % P
        Dc, Cm, degs = line(Cv, NV, rng, P, nzu.tolist())
        dv = int(nmod_poly(Dc, P)(bs))
        if dv == 0:
            return 'ERROR prime %d: vertical line D vanishes at b*' % P
        lam = int(Dh_poly(a)) * pow(dv, -1, P) % P
        avals.append(a)
        Dl.append([c * lam % P for c in Dc])
        Cl.append((Cm * lam) % P)
    dgs = sorted(set(len(d) - 1 for d in Dl))
    if len(dgs) != 1:
        return 'ERROR prime %d: deg_s D differs between vertical lines: %s' % (P, dgs)
    Kg = max(max(len(d) for d in Dl), max(c.shape[0] for c in Cl))
    nk = len(nzu)
    DV = np.zeros((L, Kg), dtype=np.int64)
    for j, d in enumerate(Dl):
        DV[j, :len(d)] = d
    NVv = np.zeros((L, Kg, nk), dtype=np.int64)
    for j, c in enumerate(Cl):
        NVv[j, :c.shape[0], :] = c
    del Cl
    Vm = np.ones((L, L), dtype=np.int64)
    av = np.array(avals, dtype=np.int64)
    for k in range(1, L):
        Vm[:, k] = Vm[:, k - 1] * av % P
    Vi = np.array(nmod_mat(Vm.tolist(), P).inv().tolist(), dtype=object).astype(np.int64)
    Vhi, Vlo = Vi >> 16, Vi & 0xFFFF
    Dco = cl._split_dot(Vhi, Vlo, DV, P)                                # (L [h-degree], Kg [s-degree])
    Nco = cl._split_dot(Vhi, Vlo, NVv.reshape(L, -1), P).reshape(L, Kg, nk)
    del NVv
    spare_bad = int(Dco[dh_D + 1:].any()) + (0 if DONLY else int(Nco[dh_N + 1:].any()))
    if spare_bad:
        return 'ERROR prime %d: spare coefficients non-zero (h-degree above %d / %d)' % (P, dh_D, dh_N)
    Dco = Dco[:dh_D + 1]
    Nco = Nco[:dh_N + 1]
    gp = np.array([pow(bs, k, P) for k in range(Kg)], dtype=object)
    chk = [int(sum(int(Dco[a, k]) * gp[k] for k in range(Kg)) % P) for a in range(dh_D + 1)]
    if chk != [int(x) for x in Dh]:
        return 'ERROR prime %d: D(h, b*) differs from the horizontal line' % P
    # numerators on the horizontal line must agree too (scaled like D)
    if nk:
        g64 = np.array([int(x) for x in gp], dtype=np.int64)
        chkN = ((np.tensordot(Nco, g64 >> 16, axes=([1], [0])) % P) * 65536 +
                np.tensordot(Nco, g64 & 0xFFFF, axes=([1], [0]))) % P          # (h-degree, nk)
        ref = np.zeros_like(chkN)
        ref[:Cmh.shape[0]] = Cmh[:Nco.shape[0], nzu]
        if not np.array_equal(chkN, ref % P):
            return 'ERROR prime %d: numerators at s = b* differ from the horizontal line' % P
    nz = np.argwhere(Dco != 0)
    top = max(map(tuple, nz.tolist()))
    inv = pow(int(Dco[top]), -1, P)
    Dco = Dco * inv % P
    Nco = Nco * inv % P
    keep = np.array([k for k in range(nk) if Nco[:, :, k].any()], dtype=np.int64)
    nzu_out = nzu[keep] if nk else nzu
    Nout = np.ascontiguousarray(np.transpose(Nco[:, :, keep], (2, 0, 1))).astype(np.uint32) if nk else \
        np.zeros((0, 1, 1), dtype=np.uint32)
    tmp = out + '.tmp.npz'
    np.savez_compressed(tmp, P=P, D=Dco.astype(np.uint32), N=Nout, nzu=nzu_out, top=np.array(top), L=L, NV=NV,
                        NH=NH, degh=np.array(degh), deg_g_lines=dgs[0], struct=os.path.basename(STRUCT))
    os.replace(tmp, out)
    return ('prime %d (%d): D %s (h-deg %d, s-deg %d), %d terms; numerators: %d unknowns, %d terms, h-deg <= %d, '
            's-deg <= %d; spare h-lines %d; %.0f s' % (
                pidx, P, top, dh_D, dgs[0], len(nz), len(nzu_out), int((Nout != 0).sum()), dh_N, Nout.shape[2] - 1,
                L - 1 - max(dh_D, 0 if DONLY else dh_N), time.time() - t))


if __name__ == '__main__':
    argv = sys.argv[1:]
    pr = cl.opt(argv, '--primes', '0:1')
    L = cl.opt(argv, '--L', None, int)
    NV = cl.opt(argv, '--NV', None, int)
    NH = cl.opt(argv, '--NH', None, int)
    workers = cl.opt(argv, '--workers', 1, int)
    plane = cl.opt(argv, '--plane', None)
    if '--Donly' in argv:
        argv.remove('--Donly')
        DONLY = True
    if plane:
        PLANE = os.path.abspath(plane)                 # e.g. the K64 control (stage-9 export)
    structf, outdir = argv[:2]
    os.makedirs(outdir, exist_ok=True)
    setup(structf)
    log('struct %s: n %d, entries %d, entry degrees h <= %d, s <= %d; L %d NV %d NH %d' % (
        structf, n, len(ent), amax, bmax, L, NV, NH))
    i0, i1 = (int(x) for x in pr.split(':'))
    jobs = [(i, outdir, L, NV, NH) for i in range(i0, i1)]
    if workers == 1:
        for j in jobs:
            log(one_prime(j))
    else:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(workers) as pool:
            for r in pool.imap_unordered(one_prime, jobs):
                log(r)
    log('done')
