"""M140: interval certificate (Krawczyk) for real points of Z_3 and the sign of D^2 k there.

The series engine (series_engine.py) is rebuilt by textual substitution over mpmath interval arithmetic (iv), once
with plain complex intervals (F at the centre) and once with forward-mode duals of intervals (the Jacobian over the
box). Z_3 is a curve (13 equations, 14 unknowns): one coordinate m (largest tangent component) is fixed at an exact
binary value, leaving a square 13 x 13 system in the other coordinates x.
Krawczyk: X = xc + [-r, r]^13, Y ~ J(xc)^-1 (any real matrix),
   K = xc - Y F(xc) + (I - Y J(X)) (X - xc);  K inside int X  =>  exactly one zero of F in X.
Then D^2 k is enclosed over X (dual pass, value part) and its sign read off.
Inputs: a JSON of 40-digit points (refine_mp.py output). Usage: krawczyk.py <mp json> <index> [r]
"""
import sys, json, time
from pathlib import Path
import numpy as np
import mpmath as mp
from mpmath import iv

iv.dps = 50
mp.mp.dps = 50
HERE = Path(__file__).resolve().parent


# ------------------------------------------------------------------ interval duals
class D:
    __slots__ = ('v', 'g')

    def __init__(self, v, g):
        self.v, self.g = v, g

    @staticmethod
    def lift(x):
        return x if isinstance(x, D) else None

    def __add__(a, b):
        if isinstance(b, D):
            return D(a.v + b.v, a.g + b.g)
        return D(a.v + _c(b), a.g)
    __radd__ = __add__

    def __neg__(a):
        return D(-a.v, -a.g)

    def __sub__(a, b):
        if isinstance(b, D):
            return D(a.v - b.v, a.g - b.g)
        return D(a.v - _c(b), a.g)

    def __rsub__(a, b):
        return D(_c(b) - a.v, -a.g)

    def __mul__(a, b):
        if isinstance(b, D):
            return D(a.v * b.v, b.g * a.v + a.g * b.v)
        b = _c(b)
        return D(a.v * b, a.g * b)
    __rmul__ = __mul__

    def __truediv__(a, b):
        if isinstance(b, D):
            return a * b.recip()
        b = _c(b)
        return D(a.v / b, a.g / b)

    def __rtruediv__(a, b):
        return a.recip() * _c(b)

    def recip(a):
        r = 1 / a.v
        return D(r, a.g * (-(r * r)))

    def __pow__(a, e):
        out = D(_c(1), np.array([_c(0)] * len(a.g), dtype=object))
        for _ in range(e):
            out = out * a
        return out

    @property
    def real(self):
        return D(iv.mpc(self.v.real, 0), np.array([iv.mpc(x.real, 0) for x in self.g], dtype=object))

    @property
    def imag(self):
        return D(iv.mpc(self.v.imag, 0), np.array([iv.mpc(x.imag, 0) for x in self.g], dtype=object))


def _patch_iv():
    """mpmath's interval types raise on unknown operands instead of returning NotImplemented: make them defer to D."""
    for cls in (type(iv.mpf(1)), type(iv.mpc(1, 1))):
        for name in ('__add__', '__radd__', '__sub__', '__rsub__', '__mul__', '__rmul__', '__truediv__',
                     '__rtruediv__'):
            orig = getattr(cls, name, None)
            if orig is None:
                continue

            def make(orig):
                def f(self, other):
                    if isinstance(other, (D, np.ndarray)):
                        return NotImplemented
                    return orig(self, other)
                return f
            setattr(cls, name, make(orig))


def _c(x):
    if isinstance(x, (int, float)):
        return iv.mpc(iv.mpf(x), 0)
    if isinstance(x, complex):
        return iv.mpc(iv.mpf(x.real), iv.mpf(x.imag))
    return x


def build_engine():
    src = (HERE / 'series_engine.py').read_text()
    src = src.replace('dtype=complex', 'dtype=object')
    src = src.replace('c = complex(num / den)', 'c = iv.mpc(iv.mpf(num) / den, 0)')
    src = src.replace('c *= 1j ** e', 'c *= iv.mpc(0, 1) ** e')
    src = src.replace('half_i = -0.5j', 'half_i = iv.mpc(0, -0.5)')
    src = src.replace("x[..., n] = np.linalg.solve(A0, rhs[..., None])[..., 0]", "x[..., n] = gsolve(A0, rhs)")
    src = src.replace("out['detA0'] = np.linalg.det(Amat[..., 0])", "out['detA0'] = None")
    src = src.replace("if np.all(np.abs(env[v][:, 1:T + 1]) == 0):", "if False:")
    src = src.replace("out['w0'] = -2j * (Kb * g - K * gb)", "out['w0'] = None")
    src = src.replace('import numpy as np', 'import numpy as np\nfrom mpmath import iv')
    for bad in ('dtype=complex', 'np.linalg'):
        assert bad not in src, bad
    ns = {'gsolve': gsolve, '__name__': 'series_iv', '__file__': str(HERE / 'series_engine.py')}
    exec(compile(src, 'series_engine_iv', 'exec'), ns)
    return ns


def mid_abs(x):
    v = x.v if isinstance(x, D) else x
    return float(abs(mp.mpc(v.real.mid, v.imag.mid)))


def gsolve(A0, rhs):
    """Gaussian elimination on object entries (intervals or duals), partial pivoting by midpoint size."""
    B, n = rhs.shape[0], rhs.shape[1]
    out = np.zeros(rhs.shape, dtype=object)
    for b in range(B):
        M = [[A0[b, i, j] for j in range(n)] + [rhs[b, i]] for i in range(n)]
        for c in range(n):
            p = max(range(c, n), key=lambda r: mid_abs(M[r][c]))
            M[c], M[p] = M[p], M[c]
            inv = 1 / M[c][c]
            M[c] = [x * inv for x in M[c]]
            for r in range(n):
                if r != c:
                    f = M[r][c]
                    M[r] = [x - f * y for x, y in zip(M[r], M[c])]
        for i in range(n):
            out[b, i] = M[i][n]
    return out


def state(zs, w0, exp_):
    """zs: 14 entries (intervals or duals), as zj.py: (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, log(-hF), ...)."""
    I = iv.mpc(0, 1)
    kap = exp_(zs[0])
    g = zs[1] + I * (iv.mpf(w0) / 4) * (1 / kap)
    gb = zs[1] - I * (iv.mpf(w0) / 4) * (1 / kap)
    Q, Qb = zs[2] + I * zs[3], zs[2] - I * zs[3]
    Q1, Qb1 = zs[4] + I * zs[5], zs[4] - I * zs[5]
    x0 = np.array([[kap, kap, g, gb, Q, Qb, Q1, Qb1, zs[6] + 0 * I]], dtype=object)
    consts = np.array([[-exp_(zs[7])] + [zs[i] + 0 * I for i in range(8, 14)]], dtype=object)
    return x0, consts


def residual_cols(ns, x0, consts, J):
    out = ns['phi_series'](x0, consts, J=J, extra_k=3)
    a = out['a'][0]
    cols = [out['k'][0, 1].real]
    for j in range(1, J + 1):
        m_ = [out['M'][0, c, j] for c in range(4)]
        MA = m_[0] + 3 * a * m_[1] + 3 * a * a * m_[2] + a * a * a * m_[3]
        cols += [out['Xi'][0, j].real, MA.real, MA.imag, out['L'][0, j].real]
    return cols, out


def iexp_dual(x):
    e = iv.exp(x.v.real)
    return D(iv.mpc(e, 0), x.g * e)


def main():
    _patch_iv()
    pts = json.load(open(sys.argv[1]))
    p = pts[int(sys.argv[2])]
    r = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-18
    J = p['J']
    zc = [mp.mpf(s) for s in p['z']]
    # tangent direction from a float Jacobian, to choose the fixed coordinate
    import zj
    zf = np.array([float(v) for v in zc])
    F, Jm = zj.jacobian(zf[None, :], J)
    _, _, Vt = np.linalg.svd(Jm[0])
    m = int(np.argmax(np.abs(Vt[-1])))
    free = [i for i in range(14) if i != m]
    Jsq = Jm[0][:, free]
    Y = np.linalg.inv(Jsq)
    print('fixed coordinate %d (tangent component %.3f); cond(J) %.2e' % (m, Vt[-1][m], np.linalg.cond(Jsq)), flush=True)
    ns = build_engine()
    # centre: round to exact binary (mpf at 50 digits is exact as an interval endpoint)
    t0 = time.time()
    zi = [iv.mpf(v) for v in zc]
    x0, consts = state(zi, 6, lambda x: iv.exp(x))
    cols, out = residual_cols(ns, x0, consts, J)
    Fc = [c.real for c in cols]
    print('F(centre) enclosed (%.0f s): max |F| <= %s' % (time.time() - t0, mp.nstr(max(abs(x).b for x in Fc), 5)), flush=True)
    # duals over the box
    t0 = time.time()
    n = 13
    zero = iv.mpc(0, 0)
    zd = []
    for i in range(14):
        g = np.array([zero] * n, dtype=object)
        if i == m:
            zd.append(D(iv.mpc(iv.mpf(zc[i]), 0), g))
        else:
            g[free.index(i)] = iv.mpc(1, 0)
            zd.append(D(iv.mpc(iv.mpf([zc[i] - r, zc[i] + r]), 0), g))
    x0, consts = state(zd, 6, iexp_dual)
    cols, out = residual_cols(ns, x0, consts, J)
    JX = [[c.g[j].real for j in range(n)] for c in cols]
    print('J(X) enclosed (%.0f s)' % (time.time() - t0), flush=True)
    # Krawczyk
    Ym = [[iv.mpf(float(Y[i, j])) for j in range(n)] for i in range(n)]
    ok = True
    worst = 0.0
    for i in range(n):
        yF = sum((Ym[i][k] * Fc[k] for k in range(n)), iv.mpf(0))
        acc = iv.mpf(0)
        for j in range(n):
            cij = (iv.mpf(1) if i == j else iv.mpf(0)) - sum((Ym[i][k] * JX[k][j] for k in range(n)), iv.mpf(0))
            acc += cij * iv.mpf([-r, r])
        Ki = -yF + acc                 # K - xc, component i
        rad = max(abs(Ki.a), abs(Ki.b))
        worst = max(worst, float(rad) / r)
        if not (Ki.a > -r and Ki.b < r):
            ok = False
    print('Krawczyk: K - xc within %.3e of the box radius r = %.1e: %s' % (worst, r, 'CONTAINED (unique zero in X)' if ok else 'NOT contained'), flush=True)
    d2k = 2 * out['k'][0, 2].v.real
    d3k = 6 * out['k'][0, 3].v.real
    print('D^2 k over X: [%s, %s]; D^3 k over X: [%s, %s]' % (mp.nstr(d2k.a, 20), mp.nstr(d2k.b, 20), mp.nstr(d3k.a, 12), mp.nstr(d3k.b, 12)), flush=True)
    Da = out['Da'][0].v
    print('|Da| over X >= %s; h_F = -exp(z7) over X: %s' % (mp.nstr(abs(Da).a, 8), mp.nstr((-iv.exp(iv.mpf(zc[7]))).mid, 12)), flush=True)
    json.dump(dict(point=p['z'], fixed=m, r=r, contained=ok, ratio=worst, D2k=[str(d2k.a), str(d2k.b)],
                   D3k=[str(d3k.a), str(d3k.b)]), open(sys.argv[1].replace('.json', '_krawczyk%s.json' % sys.argv[2]), 'w'), indent=1)


if __name__ == '__main__':
    main()
