# Copy of swarm/M57/res_modp.py (M57, unchanged code) by M59, 2026-11-19 17:25
"""res_modp.py: S_XY(g) = Res_h(X', Y') mod P for the stripped denominators X', Y' (D with its monomial content
h^a g^b removed), deterministically: evaluation at deg_X' * deg_Y' + 1 + 20 points g = c (Bezout bound on deg_g of the
resultant; the h-leading coefficients of X', Y' must be non-zero constants so that the h-degrees never drop), univariate
resultants in h (flint), interpolation by a subproduct tree; 20 extra points check the interpolant.
Reports ord_g S_XY, deg S_XY, and for three files the gcd of S_12 and S_13 (and S_23) mod P.
usage: res_modp.py D1.npz D2.npz [D3.npz] [--save PREFIX]   (files: bp_<P>.npz of biv_cert.py or D_*.npz)"""
import sys, time, random
import numpy as np
from flint import nmod_poly
T0 = time.time()


def log(*a):
    print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def load_stripped(fn):
    Z = np.load(fn)
    P = int(Z['P'])
    D = Z['D'].astype(np.int64)
    nz = np.argwhere(D != 0)
    vh, vg = int(nz[:, 0].min()), int(nz[:, 1].min())
    D = D[vh:, vg:]
    nz = np.argwhere(D != 0)
    D = D[:nz[:, 0].max() + 1, :nz[:, 1].max() + 1].copy()
    tot = int(nz.sum(axis=1).max())
    assert D.shape[0] - 1 == tot and D[tot, 0] != 0, 'h-leading coefficient is not a constant'
    return P, D, tot


def resultant_g(A, B, P, dA, dB, seed=99):
    bound = dA * dB
    M = bound + 1
    rng = random.Random(seed)
    pts, seen = [], set()
    while len(pts) < M + 20:
        c = rng.randrange(0, P)
        if c not in seen:
            seen.add(c)
            pts.append(c)
    pa = np.array(pts, dtype=np.int64)

    def evalcols(C):
        """C[i, j] (h^i g^j) -> E[k, i] = sum_j C[i, j] c_k^j"""
        K = C.shape[1]
        V = np.ones((len(pa), K), dtype=np.int64)
        for k in range(1, K):
            V[:, k] = V[:, k - 1] * pa % P
        Vhi, Vlo = V >> 16, V & 0xFFFF
        Ct = C.T.copy()
        return ((Vhi @ Ct) % P * 65536 + (Vlo @ Ct)) % P
    EA = evalcols(A)
    EB = evalcols(B)
    vals = [int(nmod_poly(EA[k].tolist(), P).resultant(nmod_poly(EB[k].tolist(), P))) for k in range(len(pts))]
    del EA, EB
    xs, ys = pts[:M], vals[:M]
    level = [nmod_poly([(-a) % P, 1], P) for a in xs]
    tree = [level]
    while len(level) > 1:
        nxt = [level[i] * level[i + 1] if i + 1 < len(level) else level[i] for i in range(0, len(level), 2)]
        tree.append(nxt)
        level = nxt
    dM = tree[-1][0].derivative()
    rem = [dM]
    for lv in range(len(tree) - 1, -1, -1):
        rem = [rem[i // 2] % node for i, node in enumerate(tree[lv])]
    w = [ys[i] * pow(int(rem[i].coeffs()[0]) if rem[i].degree() >= 0 else 0, -1, P) % P for i in range(M)]
    cur = [nmod_poly([wi], P) for wi in w]
    for lv in range(0, len(tree) - 1):
        nodes = tree[lv]
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                nxt.append(cur[i] * nodes[i + 1] + cur[i + 1] * nodes[i])
            else:
                nxt.append(cur[i])
        cur = nxt
    R = cur[0]
    for c, v in zip(pts[M:], vals[M:]):
        assert int(R(c)) == v, 'interpolation check failed'
    return R


def ordg(R):
    c = [int(x) for x in R.coeffs()]
    return next(i for i, x in enumerate(c) if x)


def main():
    argv = sys.argv[1:]
    save = None
    if '--save' in argv:
        i = argv.index('--save')
        save = argv[i + 1]
        del argv[i:i + 2]
    loaded = [load_stripped(f) for f in argv]
    P = loaded[0][0]
    assert all(x[0] == P for x in loaded)
    log('P %d; total degrees %s' % (P, [x[2] for x in loaded]))
    Rs = {}
    pairs = [(0, 1), (0, 2), (1, 2)] if len(loaded) == 3 else [(0, 1)]
    for a, b in pairs:
        (_, A, dA), (_, B, dB) = loaded[a], loaded[b]
        R = resultant_g(A, B, P, dA, dB)
        Rs[(a, b)] = R
        log('S_%d%d = Res_h: degree %d (Bezout %d, deficit %d), ord_g %d' % (
            a + 1, b + 1, R.degree(), dA * dB, dA * dB - R.degree(), ordg(R)))
        if save:
            np.savez_compressed('%s_S%d%d_%d.npz' % (save, a + 1, b + 1, P), P=P,
                                R=np.array([int(c) for c in R.coeffs()], dtype=np.int64))
    if len(loaded) == 3:
        for (a, b), (c, d) in [((0, 1), (0, 2)), ((0, 1), (1, 2)), ((0, 2), (1, 2))]:
            G = Rs[(a, b)].gcd(Rs[(c, d)])
            og = ordg(G)
            log('gcd(S_%d%d, S_%d%d) mod P: degree %d, ord_g %d -> %s' % (
                a + 1, b + 1, c + 1, d + 1, G.degree(), og, 'a power of g' if G.degree() == og else
                'NOT a power of g (other factor degree %d)' % (G.degree() - og)))


if __name__ == '__main__':
    main()
