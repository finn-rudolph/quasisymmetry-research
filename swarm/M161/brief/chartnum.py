"""M161 brief writer: numeric chart field D and row R_0 at fixed constants, in the real coordinates of the real
locus, with exact (analytic) gradients and Hessians.  Exploration tool, floating point (numpy complex128).

Source: swarm/M146/attach/rows/{field.txt,rows_chart.txt} (the chart of statements/N_periodic.md), parsed with that
directory's laurent.py (exact Fractions), then collapsed at numeric constants.

Real locus (omega real, dl = -2 i omega): t real, d = conj(c), Im a = omega t, v = conj(u), eta imaginary.
Real coordinates X = (t, x, y, al, p, r, z):  t=t, c=x+iy, d=x-iy, a=al+i omega t, u=p+ir, v=p-ir, e=iz.
Real field F(X) = (Re Dt, Re Dc, Im Dc, Re Da, Re Du, Im Du, Im De); the script checks the consistency
(Im Dt = 0, Dd = conj Dc, Im Da = omega Dt, Dv = conj Du, Re De = 0) at every point it uses.
"""
import os, sys, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ROWDIR = os.path.join(ROOT, "swarm", "M146", "attach", "rows")
sys.path.insert(0, ROWDIR)
import laurent  # noqa: E402

CH = laurent.CHART
CONST = laurent.CONST
NAMES = laurent.ALL


def _read_some(path, wanted):
    out = {}
    for line in open(path):
        if not line.startswith("poly "):
            continue
        lhs, rhs = line.split(" = ", 1)
        nm = lhs.replace("poly ", "").strip()
        if nm in wanted:
            out[nm] = laurent._parse(rhs.strip().rstrip(";"), NAMES)
    return out


_SYM = None


def symbolic(rows=("R0_Xi",)):
    global _SYM
    if _SYM is None:
        f = _read_some(os.path.join(ROWDIR, "field.txt"), {f"D_{k}" for k in CH})
        r = _read_some(os.path.join(ROWDIR, "rows_chart.txt"), set(rows))
        _SYM = {"field": [f[f"D_{k}"] for k in CH], "rows": {k: r[k] for k in rows}}
    return _SYM


class P:
    """Laurent polynomial in the 7 chart variables with complex coefficients."""

    def __init__(self, E, c):
        self.E = np.asarray(E, dtype=np.int64).reshape(-1, 7)
        self.c = np.asarray(c, dtype=complex)

    _cache = {}

    @staticmethod
    def collapse(f, consts):
        key = id(f)
        if key not in P._cache:
            ex = np.array(list(f.keys()), dtype=np.int64)
            co = np.array([float(v) for v in f.values()])
            Ech, inv = np.unique(ex[:, :7], axis=0, return_inverse=True)
            P._cache[key] = (Ech, inv.ravel(), ex[:, 7:], co)
        Ech, inv, Ec, co = P._cache[key]
        cv = np.array([consts[k] for k in CONST], dtype=complex)
        val = co * np.prod(np.power(cv[None, :], Ec), axis=1)
        c = np.zeros(len(Ech), dtype=complex)
        np.add.at(c, inv, val)
        return P(Ech, c)

    def _mon(self, z, E):
        return np.prod(np.power(z[None, :], E), axis=1)

    def __call__(self, z):
        return np.dot(self.c, self._mon(z, self.E))

    def grad(self, z):
        g = np.zeros(7, dtype=complex)
        for j in range(7):
            m = self.E[:, j] != 0
            if m.any():
                E2 = self.E[m].copy(); ej = E2[:, j].copy(); E2[:, j] -= 1
                g[j] = np.dot(self.c[m] * ej, self._mon(z, E2))
        return g

    def hess(self, z):
        H = np.zeros((7, 7), dtype=complex)
        for j in range(7):
            for k in range(j, 7):
                E2 = self.E.copy()
                ej = E2[:, j].copy(); E2[:, j] -= 1
                ek = E2[:, k].copy(); E2[:, k] -= 1
                co = self.c * ej * ek
                m = co != 0
                if m.any():
                    H[j, k] = H[k, j] = np.dot(co[m], self._mon(z, E2[m]))
        return H


def chart_point(X, om):
    t, x, y, al, p, r, zz = X
    return np.array([t, x + 1j * y, x - 1j * y, al + 1j * om * t, p + 1j * r, p - 1j * r, 1j * zz], dtype=complex)


def Lmat(om):
    """d(chart)/d(X): constant complex 7x7."""
    L = np.zeros((7, 7), dtype=complex)
    L[0, 0] = 1
    L[1, 1] = 1; L[1, 2] = 1j
    L[2, 1] = 1; L[2, 2] = -1j
    L[3, 3] = 1; L[3, 0] = 1j * om
    L[4, 4] = 1; L[4, 5] = 1j
    L[5, 4] = 1; L[5, 5] = -1j
    L[6, 6] = 1j
    return L


def T(w):
    """Real components of a chart vector (or of rows of a matrix along axis 0)."""
    return np.array([w[0].real, w[1].real, w[1].imag, w[3].real, w[4].real, w[4].imag, w[6].imag])


def consistency(w, om):
    """Size of the violation of the real structure for a chart tangent vector w = D(z) at a real point."""
    return max(abs(w[0].imag), abs(w[2] - np.conj(w[1])), abs(w[3].imag - om * w[0].real),
               abs(w[5] - np.conj(w[4])), abs(w[6].real))


class Model:
    def __init__(self, consts, om):
        S = symbolic()
        self.om = om
        self.F = [P.collapse(f, consts) for f in S["field"]]
        self.R0 = P.collapse(S["rows"]["R0_Xi"], consts)
        self.L = Lmat(om)

    def field(self, X):
        z = chart_point(X, self.om)
        w = np.array([f(z) for f in self.F])
        return T(w), consistency(w, self.om)

    def jac(self, X):
        z = chart_point(X, self.om)
        Jc = np.array([f.grad(z) for f in self.F]) @ self.L      # 7 chart comps x 7 real coords
        return np.array([T(Jc[:, k]) for k in range(7)]).T        # real 7x7

    def hessians(self, X):
        """Real Hessians of the 7 real field components: array (7, 7, 7) [comp, j, k]."""
        z = chart_point(X, self.om)
        Hc = [self.L.T @ f.hess(z) @ self.L for f in self.F]      # chart comps
        out = np.zeros((7, 7, 7))
        for j in range(7):
            for k in range(7):
                out[:, j, k] = T(np.array([Hc[i][j, k] for i in range(7)]))
        return out

    def R0val(self, X):
        return self.R0(chart_point(X, self.om))

    def R0grad(self, X):
        g = self.R0.grad(chart_point(X, self.om)) @ self.L
        return g

    def R0hess(self, X):
        z = chart_point(X, self.om)
        return self.L.T @ self.R0.hess(z) @ self.L

    def Da(self, X):
        z = chart_point(X, self.om)
        return self.F[3](z)

    def Dagrad(self, X):
        return self.F[3].grad(chart_point(X, self.om)) @ self.L
