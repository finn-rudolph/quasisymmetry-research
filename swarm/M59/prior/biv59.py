# Last updated 2026-11-19 14:59 by M57
"""biv_cert.py: the chart-B certificate of (AX)(ii-a) (stage 10) as a BIVARIATE object mod one prime, for many primes.
Engine of the M57 prior-art check (prior/bivN.py), made reproducible: series in g0 on L vertical lines h0 = a_j, one
horizontal line g0 = b* (series in h0) fixing the scale of every vertical line, Pade per line (cert_line.per_prime_series),
dense interpolation in h0; SPARE lines (the interpolated coefficients above the h0-degree seen on the horizontal line
must vanish); canonical normalisation (D's coefficient at its lex-largest monomial = 1); output per prime
OUTDIR/bp_<P>.npz with D (dense, uint32) and the numerators of the non-zero unknowns (dense, uint32).

The fixed linear system: unknowns u_(i,m) (cofactor i, x-monomial m) = the pivot unknowns of STRUCT (cert_line struct
on the line (3,-7) + t(2,5)); equations = the pivot monomials; entries in Z[h0, g0] from M53 runs/planeB_Q.json (21 rows
and G tt - 1, G = h0 g0 (16 h0 + g0) s1v).  The canonical solution u = A(h0, g0)^(-1) e = N / D, D = lcm of the
denominators.  Nothing here has to be trusted: the certificate is checked exactly afterwards (verify_flint.py,
verify_sing.py).
usage: biv_cert.py STRUCT OUTDIR --primes i0:i1 --L L --NV NV --NH NH [--workers 4] [--plane PLANE.json]"""
import sys, os, json, time, random
from fractions import Fraction
from math import comb
HERE = '/home/d92/Code/mhd/swarm/M57'
sys.path.insert(0, HERE)
import numpy as np
import cert_line as cl
from flint import nmod_mat, nmod_poly
import scipy.sparse as sp

ROOT = os.path.dirname(os.path.dirname(HERE))
PLANE = None
PLANE_SHA = '9630d264bbd6e767430628ea29f43776ce6458a14bdd72a2670939ff04ce8e59'
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def load_plane():
    E = json.load(open(PLANE))
    names = E['names']; act = E['active']
    unk = [n for n in act if n not in ('h', 's')]
    assert unk == ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2'], unk
    ih, is_ = names.index('h'), names.index('s')
    ju = [names.index(n) for n in unk]
    def conv(d, t2):
        out = {}
        for es, c in d.items():
            e = list(map(int, es.split(',')))
            key = (e[ih], e[is_], tuple(e[j] for j in ju) + (t2,))
            out[key] = out.get(key, 0) + Fraction(c)
        return {k: v for k, v in out.items() if v}
    polys = [conv(eq, 0) for eq in E['equations']]
    G = conv(E['gM'], 1)
    G[(0, 0, (0,) * 7)] = G.get((0, 0, (0,) * 7), 0) - 1
    polys.append(G)
    return polys


def build(structf):
    polys = load_plane()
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
    return st, piv_unk, rowpos, ent


STRUCT = None
DONLY = False                                          # --Donly: denominators only (K64 control), no numerators


def setup(structf):
    global STRUCT, piv_unk, rowpos, ent, n, one, amax, bmax, rows, cols
    STRUCT = structf
    st, piv_unk, rowpos, ent = build(structf)
    n = len(piv_unk)
    one = rowpos[(0,) * 7]
    amax = max(a for _, _, bp in ent for (a, b) in bp)
    bmax = max(b for _, _, bp in ent for (a, b) in bp)
    rows = np.array([r for r, _, _ in ent])
    cols = np.array([c for _, c, _ in ent])


def series_C(C, N, t0, P):
    """C: (kmax+1, nent) coefficients of the entries in the line variable u; power series (N terms) of the canonical
    solution A(u)^(-1) e in s = u - t0.  None if A(t0) is singular."""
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


def line(C, N, rng, P):
    while True:
        t0 = rng.randrange(1, P)
        X = series_C(C, N, t0, P)
        if X is not None:
            break
    Pp, Dc, Cm, degs = cl.per_prime_series(dict(P=P, t0=t0, ser=X), 12)
    return Dc, Cm, degs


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
    Dh, Cmh, degh = line(Ch, NH, rng, P)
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
        Dc, Cm, degs = line(Cv, NV, rng, P)
        dv = int(nmod_poly(Dc, P)(bs))
        if dv == 0:
            return 'ERROR prime %d: vertical line D vanishes at b*' % P
        lam = int(Dh_poly(a)) * pow(dv, -1, P) % P
        avals.append(a)
        Dl.append([c * lam % P for c in Dc])
        if not DONLY:
            Cl.append((Cm * lam) % P)
    dgs = sorted(set(len(d) - 1 for d in Dl))
    if len(dgs) != 1:
        return 'ERROR prime %d: deg_g D differs between vertical lines: %s' % (P, dgs)
    Kg = max(max(len(d) for d in Dl), max(c.shape[0] for c in Cl) if Cl else 0)
    DV = np.zeros((L, Kg), dtype=np.int64)
    for j, d in enumerate(Dl):
        DV[j, :len(d)] = d
    NVv = np.zeros((L, Kg, 0 if DONLY else n), dtype=np.int64)
    for j, c in enumerate(Cl):
        NVv[j, :c.shape[0], :] = c
    del Cl
    Vm = np.ones((L, L), dtype=np.int64)
    av = np.array(avals, dtype=np.int64)
    for k in range(1, L):
        Vm[:, k] = Vm[:, k - 1] * av % P
    Vi = np.array(nmod_mat(Vm.tolist(), P).inv().tolist(), dtype=object).astype(np.int64)
    Vhi, Vlo = Vi >> 16, Vi & 0xFFFF
    Dco = cl._split_dot(Vhi, Vlo, DV, P)                                # (L [h-degree], Kg [g-degree])
    Nco = (np.zeros((L, Kg, 0), dtype=np.int64) if DONLY else
           cl._split_dot(Vhi, Vlo, NVv.reshape(L, -1), P).reshape(L, Kg, n))
    del NVv
    # spare lines: nothing above the h-degrees of the horizontal line
    spare_bad = int(Dco[dh_D + 1:].any()) + (0 if DONLY else int(Nco[dh_N + 1:].any()))
    if spare_bad:
        return 'ERROR prime %d: spare coefficients non-zero (h-degree above %d / %d)' % (P, dh_D, dh_N)
    Dco = Dco[:dh_D + 1]
    Nco = Nco[:dh_N + 1]
    # consistency with the horizontal line: D(h, b*) = Dh(h)
    gp = np.array([pow(bs, k, P) for k in range(Kg)], dtype=object)
    chk = [int(sum(int(Dco[a, k]) * gp[k] for k in range(Kg)) % P) for a in range(dh_D + 1)]
    if chk != [int(x) for x in Dh]:
        return 'ERROR prime %d: D(h, b*) differs from the horizontal line' % P
    nz = np.argwhere(Dco != 0)
    top = max(map(tuple, nz.tolist()))
    inv = pow(int(Dco[top]), -1, P)
    Dco = Dco * inv % P
    Nco = Nco * inv % P
    nzu = np.array([i for i in range(Nco.shape[2]) if Nco[:, :, i].any()], dtype=np.int64)
    Nout = np.ascontiguousarray(np.transpose(Nco[:, :, nzu], (2, 0, 1))).astype(np.uint32)
    tmp = out + '.tmp.npz'
    np.savez_compressed(tmp, P=P, D=Dco.astype(np.uint32), N=Nout, nzu=nzu, top=np.array(top), L=L, NV=NV, NH=NH,
                        degh=np.array(degh), deg_g_lines=dgs[0], struct=os.path.basename(STRUCT))
    os.replace(tmp, out)
    return ('prime %d (%d): D %s (h-deg %d, g-deg %d), %d terms; numerators: %d unknowns, %d terms, h-deg <= %d, '
            'g-deg <= %d; spare h-lines %d; %.0f s' % (
                pidx, P, top, dh_D, dgs[0], len(nz), len(nzu), int((Nout != 0).sum()), dh_N, Nout.shape[2] - 1,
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
        PLANE = os.path.abspath(plane)                 # the K64 control (stage-9 plane); default: M53's stage-10 plane
    structf, outdir = argv[:2]
    os.makedirs(outdir, exist_ok=True)
    setup(structf)
    log('struct %s: n %d, entries %d, entry degrees h <= %d, g <= %d; L %d NV %d NH %d' % (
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
