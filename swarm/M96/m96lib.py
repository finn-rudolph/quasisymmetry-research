"""M96 library: at a Galois orbit of invariant stage-9 jets of a slice (M63's m63lib.Slice, M40's engine, unchanged)
the objects of the stratified Cramer rule (theorem.md):
  M = [C | c_P | c_u] (28 x 32), the left kernel Kc of C, S = Kc [c_P, c_u], Lm = (5 k_104, 4 k_113, 3 k_122, 2 k_311),
  v = (q + 4hs, -q + (g - 4h)s), M63's five functions F1..F5 (formulas as in swarm/M96/prior/cramer.py).
Last updated 2026-11-26 09:04 by M96 (Claude Fable 5.2)
"""
import sys, os
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp, modp  # noqa: E402


def dot(u, v, K):
    out = K(0)
    for a, b in zip(u, v):
        out += a * b
    return out


def lab(l):
    return ''.join(str(int(t)) for t in l[1])


class Ctx:
    """per-slice constants"""

    def __init__(self, sl):
        self.sl = sl
        self.p = sl.p
        self.hh, self.gg, self.ss = [modp(a, sl.p) for a in sl.hgs]
        self.row10 = {m: i for i, m in enumerate(sl.mons10)}
        self.n10 = len(sl.mons10)
        _, self.Tm3 = L.to_canon(sl.M10, 3, 'even')
        self.names9 = sl.B['names']
        self.e3 = [n for n in sl.names9 if n.startswith('e3_')]

    def Lfun(self, K, Om):
        hh, ss, n10, row10 = self.hh, self.ss, self.n10, self.row10

        def e(m, c=1):
            v = [K(0)] * n10
            v[row10[m]] = K(c)
            return v

        def lin(*terms):
            out = [K(0)] * n10
            for c, v in terms:
                out = [o + c * x for o, x in zip(out, v)]
            return out
        one = K(1)
        R3 = e((3, 0, 3))
        F1 = e((1, 0, 5))
        F2 = e((1, 1, 4))
        F3 = lin((K(3), R3), (one, e((1, 2, 3))))
        F4 = lin((one, e((3, 1, 2))), (one, e((1, 3, 2))), (K(-12 * (hh + 2 * ss)), R3))
        l5o = lin((one, e((3, 2, 1))), (K(2), e((1, 4, 1))), (K(-2 * (hh + 2 * ss)), e((3, 1, 2))),
                  (K(2 * (hh + 2 * ss)), e((1, 3, 2))))
        F5 = lin((K(2240 * hh * ss), l5o), (-Om, R3))
        return [F1, F2, F3, F4, F5]

    def jet(self, ob, free_vals=None, with_F=True):
        """dict with everything at the orbit (base point of the free family unless free_vals is given)"""
        sl, K = self.sl, ob.K
        hh, gg, ss = self.hh, self.gg, self.ss
        out = dict(K=K)
        if with_F:
            sy = sl.system(ob, free_base=free_vals)
            v0 = sy['v0']
            A = [sy['Af'][i] + sy['A9'][i] for i in range(self.n10)]
            b = sy['b']
            c3 = L.kmul(L.kmat(self.Tm3, K), [[v0[n]] for n in self.e3], K)
            s03, s23, g3, k3 = [c[0] for c in c3]
            q = mp.eval_poly(sl.q, self.names9, {**v0, 'zz': K(0)}, K)
            Om = (K(40320 * hh) * (s03 - s23) + K(161280 * ss) * g3
                  + q * K(134400 * hh * hh + 134400 * hh * ss - 107520 * ss * ss)
                  + K(967680 * hh ** 3 * ss - 436800 * hh * hh * gg * ss + 322560 * hh * hh * ss * ss
                      - 430080 * hh * gg * ss * ss - 967680 * hh * ss ** 3 + 13440 * hh * ss - 10080 * gg * ss))
            Ls = self.Lfun(K, Om)
            out.update(A=A, b=b, Ls=Ls, F=[dot(Li, b, K) for Li in Ls], Om=Om,
                       LA_ok=all(dot(Li, [A[r][j] for r in range(self.n10)], K).is_zero()
                                 for Li in Ls for j in range(len(A[0]))))
        else:
            v0 = sl.point(ob, free_vals)
            q = mp.eval_poly(sl.q, self.names9, {**v0, 'zz': K(0)}, K)
        labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**v0, 'zz': K(0)}, K)
        iP, iu = cols.index('Pp'), cols.index('q11')
        kc = [j for j in range(len(cols)) if j not in (iP, iu)]
        C = [[r[j] for j in kc] for r in mat]
        Ct = [list(r) for r in zip(*C)]
        Kc, _ = mp.kernel_K(Ct, K)                       # left kernel of C: vectors kappa with kappa^T C = 0
        idx = {lab(l): i for i, l in enumerate(labels) if l[0] == 9}
        S = [[dot(k, [r[iP] for r in mat], K), dot(k, [r[iu] for r in mat], K)] for k in Kc]
        Lm = [[K(5) * k[idx['104']], K(4) * k[idx['113']], K(3) * k[idx['122']], K(2) * k[idx['311']]] for k in Kc]
        v = [q + K(4 * hh * ss), K((gg - 4 * hh) * ss) - q]
        out.update(labels=labels, cols=cols, mat=mat, iP=iP, iu=iu, Kc=Kc, S=S, Lm=Lm, v=v, q=q, idx=idx,
                   rkC=len(cols) - 2 - 0 if False else mp.rank_K(C, K), rkM=mp.rank_K(mat, K),
                   rkS=mp.rank_K(S, K) if S else 0, rkL=mp.rank_K(Lm, K) if Lm else 0, gs=K(gg * ss), v0=v0)
        return out
