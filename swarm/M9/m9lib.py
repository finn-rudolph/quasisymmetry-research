"""M9 tools: M2's chart jets (s-gauge, swarm/M2) -> P1's adapted coordinates (psi, s, t) and P1's operator M_N.

Chart (L5/M2, s-gauge): embedding X(p, b, s) around q0 = (0, 1, 0), u_os = mu X_s (mu = 1 + O(N)), B = beta X_b + nu X_s,
nu = beta (C Delta - G_bs)/G_ss, B x u_os = grad p, u_os . B = C(p), J = -u_os - D(p) B.
P1 (swarm/P1/theoremA.md): flux label psi with L_u B^flat = 0 (u = u_P1 = m(p) u_os, B x u_P1 = grad psi), coordinates
(psi, s, t) with u_P1 = d_s, B = d_t; data E = |grad psi|^2, F = grad psi . grad s, b = |B|^2, w = g_psi t,
C_P1 = u_P1 . B = m C, P = p'(psi) = w_t - b_psi = 1/m.  Normalisation: L_{m u} B^flat = ((C m)_p - D m)/m dpsi = 0
<=> m_p / m = (D - C_p)/C, m(0) = 1, psi = int_0^p m dp.
Construction: transversal gamma(psi) = (p(psi), b = 1, s = 0); B-flow in chart space (Picard, power series);
q(psi, s, t) = Phi_B^t(gamma(psi)) + (0, 0, m s); x = X(q); metric g_ij = x_i . x_j; E, F = adjugate entries.
All series: dense float64 truncated Taylor series in 3 variables (total degree <= n), monomials ordered as PAlg.
"""
import sys, os, itertools, pickle
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
sys.path.insert(0, os.path.join(HERE, '..', 'P1'))


class Alg:
    """Truncated power series in 3 variables, total degree <= n (monomials sorted by (degree, exponents))."""

    def __init__(self, n):
        self.N = n
        monos = sorted((m for m in itertools.product(range(n + 1), repeat=3) if sum(m) <= n), key=lambda m: (sum(m), m))
        self.monos = np.array(monos)
        self.deg = self.monos.sum(axis=1)
        self.n = len(monos)
        self.index = {m: i for i, m in enumerate(monos)}
        I, J, K = [], [], []
        for a, ma in enumerate(monos):
            for b, mb in enumerate(monos):
                if sum(ma) + sum(mb) <= n:
                    I.append(a); J.append(b); K.append(self.index[(ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])])
        self.I, self.J, self.K = np.array(I), np.array(J), np.array(K)
        self.dsrc, self.dtgt, self.dfac, self.isrc, self.itgt, self.ifac = [], [], [], [], [], []
        for ax in range(3):
            e = np.zeros(3, dtype=int); e[ax] = 1
            src = np.where(self.monos[:, ax] >= 1)[0]
            self.dsrc.append(src)
            self.dtgt.append(np.array([self.index[tuple(self.monos[s] - e)] for s in src]))
            self.dfac.append(self.monos[src, ax].astype(float))
            src2 = np.where(self.deg < n)[0]
            self.isrc.append(src2)
            self.itgt.append(np.array([self.index[tuple(self.monos[s] + e)] for s in src2]))
            self.ifac.append(1.0 / (self.monos[src2, ax] + 1.0))

    def mul(self, a, b):
        return np.bincount(self.K, weights=a[self.I] * b[self.J], minlength=self.n)

    def const(self, c):
        z = np.zeros(self.n); z[0] = c
        return z

    def var(self, ax):
        z = np.zeros(self.n); e = [0, 0, 0]; e[ax] = 1
        z[self.index[tuple(e)]] = 1.0
        return z

    def d(self, a, ax):
        z = np.zeros(self.n)
        z[self.dtgt[ax]] = a[self.dsrc[ax]] * self.dfac[ax]
        return z

    def integ(self, a, ax):
        z = np.zeros(self.n)
        z[self.itgt[ax]] = a[self.isrc[ax]] * self.ifac[ax]
        return z

    def inv(self, a):
        b = self.const(1.0 / a[0])
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 2):
            b = self.mul(b, 2.0 * self.const(1.0) - self.mul(a, b))
        return b

    def trunc(self, a, deg):
        z = a.copy(); z[self.deg > deg] = 0.0
        return z

    def restrict(self, a, axes):
        """Set the variables in `axes` to zero."""
        z = a.copy()
        for ax in axes:
            z[self.monos[:, ax] > 0] = 0.0
        return z

    def transfer(self, a, other):
        """Copy series a of Alg `other` into this algebra (truncate or pad)."""
        z = np.zeros(self.n)
        for i, m in enumerate(other.monos):
            j = self.index.get(tuple(m))
            if j is not None:
                z[j] = a[i]
        return z

    def compose(self, coef, other, q):
        """f(q0, q1, q2) where f has coefficients `coef` in Alg `other` and q = 3 series of this algebra with zero
        constant term."""
        n = self.N
        pw = [[self.const(1.0)] for _ in range(3)]
        for k in range(3):
            for e in range(1, n + 1):
                pw[k].append(self.mul(pw[k][-1], q[k]))
        out = np.zeros(self.n)
        for i, m in enumerate(other.monos):
            if m.sum() > n or coef[i] == 0.0:
                continue
            out += coef[i] * self.mul(self.mul(pw[0][m[0]], pw[1][m[1]]), pw[2][m[2]])
        return out

    def exp(self, f):
        """exp(f) for f with zero constant term."""
        out, term = self.const(1.0), self.const(1.0)
        for k in range(1, self.N + 1):
            term = self.mul(term, f) / k
            out = out + term
        return out


class S3:
    """Operator wrapper so that sympy.lambdify can evaluate polynomials of series."""
    __slots__ = ('a', 'A')

    def __init__(self, a, A):
        self.a, self.A = a, A

    def _c(self, o):
        return o if isinstance(o, S3) else S3(self.A.const(float(o)), self.A)

    def __add__(self, o): return S3(self.a + self._c(o).a, self.A)
    __radd__ = __add__
    def __sub__(self, o): return S3(self.a - self._c(o).a, self.A)
    def __rsub__(self, o): return S3(self._c(o).a - self.a, self.A)
    def __neg__(self): return S3(-self.a, self.A)
    def __mul__(self, o):
        if isinstance(o, S3):
            return S3(self.A.mul(self.a, o.a), self.A)
        return S3(self.a * float(o), self.A)
    __rmul__ = __mul__

    def __pow__(self, k):
        k = int(k)
        out = self.A.const(1.0)
        for _ in range(k):
            out = self.A.mul(out, self.a)
        return S3(out, self.A)


# ---------------------------------------------------------------------------------------------------------------
def chart_parts(Sc, y):
    """Unpack an s-gauge chart solution into numpy series of its own algebra (Alg(N) ordering = PAlg ordering)."""
    import jax.numpy as jnp
    X, beta, C, D = Sc.unpack(jnp.asarray(y))
    d = Sc.basic(jnp.asarray(y))
    return dict(X=[np.asarray(v) for v in X], beta=np.asarray(beta), C=np.asarray(C), D=np.asarray(D),
                nu=np.asarray(d['nu']), mu=np.asarray(d['mu']), Delta=np.asarray(d['Delta']))


def convert(Sc, y, nt, sigma=1.0, verbose=False, uflow=False):
    """Adapted-coordinate jets (series in (psi, s, t), degree <= nt) of a chart s-gauge solution y of Chart Sc.
    Returns (A, bg, info): bg has P1's symbol names (E, E_p, ..., P_p)."""
    N = Sc.N
    Ac = Alg(N)
    parts = chart_parts(Sc, y)
    A = Alg(nt)
    psi_v, s_v, t_v = A.var(0), A.var(1), A.var(2)
    # --- normalised label: m_p/m = (D - C_p)/C (1D series in p = axis 0 of A)
    Cp = A.transfer(parts['C'], Ac)
    Dp = A.transfer(parts['D'], Ac)
    f = A.mul(Dp - A.d(Cp, 0), A.inv(Cp))
    m_of_p = A.exp(A.integ(f, 0))
    psi_of_p = A.integ(m_of_p, 0)
    h = psi_of_p - psi_v                      # O(p^2)
    p_of_psi = psi_v.copy()
    for _ in range(nt + 1):
        p_of_psi = psi_v - A.compose(h, A, [p_of_psi, A.const(0.0), A.const(0.0)])
    zero = A.const(0.0)
    m_psi = A.compose(m_of_p, A, [p_of_psi, zero, zero])
    # --- B-flow in chart space from gamma(psi) = (p(psi), 0, 0) (xi coordinates), Picard in t
    q1, q2 = zero.copy(), zero.copy()
    for _ in range(nt + 2):
        qq = [p_of_psi, q1, q2]
        b1 = A.compose(parts['beta'], Ac, qq)
        b2 = A.compose(parts['nu'], Ac, qq)
        q1, q2 = A.integ(b1, 2), A.integ(b2, 2)
    if uflow:
        # u-flow in chart space: dq2/ds = sigma m(p) mu(p, q1, q2) (exact for any third coordinate; mu = 1 + O(N) in
        # the s-gauge, mu = 1/(beta Delta) in the e-chart)
        Q2 = q2.copy()
        for _ in range(nt + 2):
            muq = A.compose(parts['mu'], Ac, [p_of_psi, q1, Q2])
            Q2 = q2 + sigma * A.integ(A.mul(m_psi, muq), 1)
        q = [p_of_psi, q1, Q2]
    else:
        q = [p_of_psi, q1, q2 + sigma * A.mul(m_psi, s_v)]
    x = [A.compose(parts['X'][k], Ac, q) for k in range(3)]
    xd = [[A.d(x[k], ax) for k in range(3)] for ax in range(3)]
    dot = lambda u, v: sum(A.mul(u[k], v[k]) for k in range(3))
    g = [[dot(xd[i], xd[j]) for j in range(3)] for i in range(3)]
    det = (A.mul(g[0][0], A.mul(g[1][1], g[2][2]) - A.mul(g[1][2], g[1][2]))
           - A.mul(g[0][1], A.mul(g[0][1], g[2][2]) - A.mul(g[1][2], g[0][2]))
           + A.mul(g[0][2], A.mul(g[0][1], g[1][2]) - A.mul(g[1][1], g[0][2])))
    E = A.mul(g[1][1], g[2][2]) - A.mul(g[1][2], g[1][2])
    F = -(A.mul(g[0][1], g[2][2]) - A.mul(g[0][2], g[1][2]))
    b_full, w_full, C_full = g[2][2], g[0][2], g[1][2]
    b = A.restrict(b_full, [1])
    w = A.restrict(w_full, [1])
    C = A.restrict(C_full, [1, 2])
    P_full = A.d(w, 2) - A.d(b, 0)
    P = A.restrict(P_full, [1, 2])
    D_ = lambda a, *axs: _dd(A, a, axs)
    bg = {}
    for nm, ser in (('E', E), ('F', F)):
        for sfx, axs in (('', ()), ('_p', (0,)), ('_s', (1,)), ('_t', (2,)), ('_pp', (0, 0)), ('_ps', (0, 1)),
                         ('_pt', (0, 2)), ('_ss', (1, 1)), ('_st', (1, 2)), ('_tt', (2, 2))):
            bg[nm + sfx] = D_(ser, *axs)
    for sfx, axs in (('', ()), ('_p', (0,)), ('_t', (2,)), ('_pp', (0, 0)), ('_pt', (0, 2)), ('_tt', (2, 2))):
        bg['b' + sfx] = D_(b, *axs)
    bg['w'], bg['w_p'] = w, A.d(w, 0)
    bg['C'], bg['C_p'], bg['C_pp'] = C, A.d(C, 0), A.d(A.d(C, 0), 0)
    bg['P'], bg['P_p'] = P, A.d(P, 0)

    def lowdeg(a, tol=1e-9):
        """lowest degree with a coefficient above tol (or None)."""
        big = np.where(np.abs(a) > tol)[0]
        return int(A.deg[big].min()) if len(big) else None
    info = dict(
        det_minus_1=lowdeg(det - A.const(det[0])), det0=det[0],
        b_sdep=lowdeg(b_full - b), w_sdep=lowdeg(w_full - w), C_dep=lowdeg(C_full - C), P_dep=lowdeg(P_full - P),
        P_vs_1overm=lowdeg(P - A.restrict(A.inv(m_psi), [1, 2])),
        C_vs_mC=lowdeg(C - sigma * A.mul(m_psi, A.compose(Cp, A, [p_of_psi, zero, zero]))),
        b_vs_chart=lowdeg(b - (A.const(1.0) + q1)),
        Es0=E[A.index[(0, 1, 0)]], E0=E[0], F0=F[0], b_t0=b[A.index[(0, 0, 1)]], C0=C[0], P0=P[0],
        x=x, g=g, m_psi=m_psi, q=q)
    if verbose:
        print({k: v for k, v in info.items() if not isinstance(v, (list, np.ndarray))})
    return A, bg, info


def _dd(A, a, axs):
    for ax in axs:
        a = A.d(a, ax)
    return a


# ---------------------------------------------------------------------------------------------------------------
def load_lin(which='lin'):
    """P1's linearised operator (which='lin': dict (eq, jet symbol) -> expr) or numerators (which='num')."""
    import sympy as sp
    with open(os.path.join(HERE, '..', 'P1', 'linop.pkl'), 'rb') as fh:
        dat = pickle.load(fh)
    names = dat['syms']
    syms = [sp.Symbol(nm) for nm in names]
    if which == 'num':
        f = sp.lambdify(syms, dat['num'], modules=[{}], cse=True)
        return (lambda bg: f(*[bg[nm] for nm in names])), None
    keys = sorted(dat['lin'].keys())
    f = sp.lambdify(syms, [dat['lin'][k] for k in keys], modules=[{}], cse=True)
    return (lambda bg: f(*[bg[nm] for nm in names])), keys


def wrap(A, bg):
    return {k: S3(v, A) for k, v in bg.items()}


ALPHA = {'': (0, 0, 0), '_p': (1, 0, 0), '_s': (0, 1, 0), '_t': (0, 0, 1), '_pp': (2, 0, 0), '_ps': (1, 1, 0),
         '_pt': (1, 0, 1), '_ss': (0, 2, 0), '_st': (0, 1, 1), '_tt': (0, 0, 2)}


def monos_p1(N):
    return [m for d in range(N + 1) for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def build_matrix3(A, coefs, keys, N, eqs=range(6)):
    """Float version of P1's rigid_rank.build_matrix for backgrounds depending on (psi, s, t).
    coefs: list of numpy series (Alg A) aligned with keys.  Columns: Taylor coefficients of dE, dF (P1's monos(N)
    ordering, E block then F block); rows: eq m at monomials of degree <= dmax[m] (5: N-1, else N-2)."""
    cols = monos_p1(N)
    ncol = 2 * len(cols)
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in eqs}
    rowmap, nrow = {}, 0
    for m in eqs:
        for mono in monos_p1(dmax[m]):
            rowmap[(m,) + mono] = nrow
            nrow += 1
    M = np.zeros((nrow, ncol))
    ff = lambda a, k: float(np.prod([a - r for r in range(k)])) if k else 1.0
    cmon = A.monos
    for (m, jn), c in zip(keys, coefs):
        if m not in dmax:
            continue
        comp = 0 if jn[0] == 'E' else 1
        al = ALPHA[jn[1:]]
        nz = np.where(c != 0.0)[0]
        for ci, (i, j, k) in enumerate(cols):
            if i < al[0] or j < al[1] or k < al[2]:
                continue
            fac = ff(i, al[0]) * ff(j, al[1]) * ff(k, al[2])
            k0 = (i - al[0], j - al[1], k - al[2])
            room = dmax[m] - sum(k0)
            if room < 0:
                continue
            col = comp * len(cols) + ci
            for jj in nz:
                mm = cmon[jj]
                if mm.sum() > room:
                    continue
                r = rowmap[(m, k0[0] + mm[0], k0[1] + mm[1], k0[2] + mm[2])]
                M[r, col] += fac * c[jj]
    return M, cols, dmax


def vhat(A, bg, N):
    """Column vector of v = d_s (E, F): Taylor coefficients up to degree N in P1's column ordering."""
    cols = monos_p1(N)
    out = np.zeros(2 * len(cols))
    for comp, nm in enumerate(('E_s', 'F_s')):
        ser = bg[nm]
        for ci, mono in enumerate(cols):
            out[comp * len(cols) + ci] = ser[A.index[mono]] if mono in A.index else 0.0
    return out


def row_degrees(N, eqs=range(6)):
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in eqs}
    return np.array([sum(mono) for m in eqs for mono in monos_p1(dmax[m])])


def scale_matrix(M, N, R):
    """Diagonal rescaling equivalent to the coordinate change x = R x' (rank unchanged):
    M' = diag(R^|r|) M diag(R^-|k|), and v' = diag(R^|k|) v."""
    cdeg = np.array([sum(m) for m in monos_p1(N)] * 2)
    rdeg = row_degrees(N)
    return (R ** rdeg)[:, None] * M * (R ** (-cdeg))[None, :], R ** cdeg
