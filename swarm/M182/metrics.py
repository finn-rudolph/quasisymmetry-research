"""M182 competing metrics on one surface: frozen score R (D_lin), Q1, E, S_half.

Score: frozen/metric.py (copy of X166 metric.py at 71e6ad3). Guard rule of PROTOCOL.md section 0: the frozen
value is used when its sufficient guard passes; otherwise the same frozen formula with the guard disabled is
reported as guard-bypassed (only if the direct topology check is simple, decided by the caller).
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "frozen"))
import metric  # noqa: E402


def qs_norms(rows, N, nfp, x=None, nth=None, nph=None):
    """Q1 (flat off-line RMS of b/B00), E (two-term, Boozer volume weight), S_half; x = multipliers per row."""
    rows = np.asarray(rows, dtype=float)
    m, n, C, S = rows.T
    b00 = C[(m == 0) & (n == 0)][0]
    k = m * N - n
    off = k != 0
    f = np.ones(len(rows)) if x is None else np.where(off, 1 + x, 1.0)
    C, S = C * f / b00, S * f / b00
    amp2 = 0.5 * (C ** 2 + S ** 2)
    Q1 = float(np.sqrt(np.sum(amp2[off])))
    Sh = float(np.sqrt(np.sum(np.abs(k[off]) * amp2[off])))
    mmax = int(np.abs(m).max())
    nmax = int(np.abs(n).max()) // nfp
    nth = nth or max(64, 4 * mmax + 8)
    nph = nph or max(64, 4 * nmax + 8)
    th = 2 * np.pi * np.arange(nth) / nth
    ph = 2 * np.pi * np.arange(nph) / (nph * nfp)
    A = C - 1j * S
    mu, mi = np.unique(m.astype(int), return_inverse=True)
    nu, ni = np.unique(n.astype(int), return_inverse=True)
    M = np.zeros((len(mu), len(nu)), complex)
    Mk = np.zeros_like(M)
    np.add.at(M, (mi, ni), A)
    np.add.at(Mk, (mi, ni), 1j * k * A)
    L = np.exp(1j * np.outer(th, mu))
    R = np.exp(-1j * np.outer(nu, ph))
    b = (L @ M @ R).real
    Kb = (L @ Mk @ R).real
    E = float(np.sqrt(np.mean(Kb ** 2 / b ** 4) / np.mean(b ** -2)))
    return dict(Q1=Q1, E=E, Sh=Sh, bmin=float(b.min()))


class Score:
    """Frozen kernel at the unperturbed surface; evaluates D_lin^2 for multiplier vectors."""

    def __init__(self, rows, iota, N, band=(0.15, 0.85), nq=128, nb=512):
        self.rows = [list(r) for r in rows]
        self.table = metric.from_real(self.rows)
        self.guard_build = True
        self.error = None
        try:
            self.K = metric.build(self.table, iota, N, band, nq, nb)
        except ValueError as e:
            if "simple well" not in str(e):
                self.K = None
                self.error = str(e)
                return
            self.guard_build = False
            saved = metric.Kernel.guards
            metric.Kernel.guards = lambda self_, c=None: {}
            try:
                self.K = metric.build(self.table, iota, N, band, nq, nb)
            except ValueError as e2:
                self.K = None
                self.error = "bypass: " + str(e2)
            finally:
                metric.Kernel.guards = saved
        if self.K is not None:
            # map each kernel key to its row index, for multipliers
            idx = {}
            for i, (m, n, c, s) in enumerate(self.rows):
                idx[(int(m), int(n))] = i
                idx[(-int(m), -int(n))] = i
            self.key_rows = np.array([idx[p] for p in self.K.keys])
            self.c0 = self.K.strengths.copy()
            self.probability = self.K.probability

    @property
    def ok(self):
        return self.K is not None

    def vector(self, x=None):
        if x is None:
            return self.c0
        return self.c0 * (1 + np.asarray(x)[self.key_rows])

    def value(self, x=None):
        """Return (D_lin^2, guard_passed) for multipliers x per row (None: base)."""
        c = self.vector(x)
        guard = True
        try:
            self.K.guards(c)
        except ValueError:
            guard = False
        cost = 0.0
        for ids, R in self.K.groups:
            sig = R @ c[ids]
            cost += float(np.vdot(sig, sig).real)
        return cost, guard and self.guard_build

    def quad(self):
        """Real quadratic form in multipliers: D_lin^2(x) = (a + Mx)^T (a + Mx) with real stacking."""
        nrow = len(self.rows)
        blocks_a, blocks_M = [], []
        for ids, R in self.K.groups:
            c = self.c0[ids]
            a = R @ c
            Mx = np.zeros((R.shape[0], nrow), complex)
            np.add.at(Mx.T, self.key_rows[ids], (R * c[None, :]).T)
            blocks_a.append(np.concatenate([a.real, a.imag]))
            blocks_M.append(np.vstack([Mx.real, Mx.imag]))
        return np.concatenate(blocks_a), np.vstack(blocks_M)
