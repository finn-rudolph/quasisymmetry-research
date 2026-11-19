"""M45: does a kernel element of the first-order one-torus system extend to the SECOND-order neighbourhood?

Second-order neighbourhood of the torus: unknowns (f, g, h) = (v, G v, G^2 v)|Gamma, equations
    E1..E4, G(E1), G(E2)                      (first order: six equations for (f, g))
    G(E3), G(E4), G^2(E1), G^2(E2)            (four more equations, three new unknown functions h)
i.e. Y = 0, div v = 0 to first order in the normal direction and Y.B, Y.K to second order: 10 equations for 9
functions (M4's "5 for 4"). Given a first-order kernel element (f, g):
    G(E3), G(E4): two components of h algebraically;  G^2(E2): h_phi' = ... (periodic solution, Fourier collocation);
    G^2(E1): compatibility condition; its residual r(tau) is the obstruction.
Calibration: for the Killing fields (k = 1) the residual must vanish and h must equal G^2 v.

Usage:  swarm/sw run M45 swarm/M45/secondorder.py <s> <k> <N> [c]     (float64; s = an exceptional torus for k >= 2)
"""
import sys
import functools
import numpy as np
import sympy as sp

sys.path.insert(0, 'swarm/M45')
import calc                     # noqa: E402
import regular as rg            # noqa: E402
import onetorus as ot           # noqa: E402

SYMS = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)]


@functools.lru_cache(maxsize=None)
def compiled(c):
    psi = (calc.R ** 2 - 1) ** 2 + sp.nsimplify(c) * calc.R ** 2 * calc.z ** 2
    cal = calc.Calc(psi, sp.Integer(1))
    forms = cal.first_order() + cal.second_order_extra()          # 10 forms
    flat = []
    for form in forms:
        for key in form:
            if (key[0], key[1]) not in SYMS:
                assert sp.simplify(form[key]) == 0, ('unexpected symbol', key)
        for ab in SYMS:
            for j in range(3):
                flat.append(sp.together(form.get((ab[0], ab[1], j), sp.Integer(0))))
    fn = sp.lambdify((calc.R, calc.z, calc.k), flat, modules='numpy', cse=True)
    return fn


def coeffs(c, Rv, zv, kv):
    vals = compiled(c)(Rv, zv, kv)
    return np.array([complex(v) for v in vals]).reshape(10, 6, 3)        # [equation, symbol, component]


def fourier_D(N):
    D = np.zeros((N, N))
    for m in range(N):
        for n in range(N):
            if m != n:
                D[m, n] = 0.5 * (-1) ** ((m - n) % 2) / np.sin(np.pi * (m - n) / N)
    return D


def extend(s, kv, N, c, f, g):
    """Solve G(E3), G(E4), G^2(E2) for h; return h, the residual of G^2(E1), the first-order residuals."""
    cf = float(sp.Rational(c))
    taus = 2 * np.pi * np.arange(N) / N
    D = fourier_D(N)
    pts = [rg.curve_point(float(s), cf, t) for t in taus]
    C = np.array([coeffs(c, p[0], p[1], kv) for p in pts])              # [node, eq, sym, comp]
    td = np.array([p[2] for p in pts])
    Dt = td[:, None] * D
    ft = (Dt @ f.T).T
    gt = (Dt @ g.T).T
    known = lambda e: sum(C[:, e, 0, j] * f[j] + C[:, e, 1, j] * ft[j] + C[:, e, 2, j] * g[j] + C[:, e, 3, j] * gt[j]
                          for j in range(3))
    first = [np.max(np.abs(known(e))) for e in range(6)]
    K = np.zeros((3 * N, 3 * N), dtype=complex)
    rhs = np.zeros(3 * N, dtype=complex)
    for row, e in enumerate((6, 7, 9)):                                 # G(E3), G(E4), G^2(E2)
        for j in range(3):
            K[row * N:(row + 1) * N, j * N:(j + 1) * N] = np.diag(C[:, e, 4, j]) + C[:, e, 5, j][:, None] * Dt
        rhs[row * N:(row + 1) * N] = -known(e)
    sv = np.linalg.svd(K, compute_uv=False)
    h = np.linalg.solve(K, rhs).reshape(3, N)
    ht = (Dt @ h.T).T
    e = 8                                                               # G^2(E1)
    terms = [C[:, e, 0, j] * f[j] for j in range(3)] + [C[:, e, 1, j] * ft[j] for j in range(3)] + \
            [C[:, e, 2, j] * g[j] for j in range(3)] + [C[:, e, 3, j] * gt[j] for j in range(3)] + \
            [C[:, e, 4, j] * h[j] for j in range(3)] + [C[:, e, 5, j] * ht[j] for j in range(3)]
    r = sum(terms)
    size = max(np.max(np.abs(t)) for t in terms)
    return h, r, size, first, sv[-1], sv[0], pts


def kernel_first_order(s, kv, N, c):
    """Null vectors of the regular collocation matrix (float64) -> (f, g) on the nodes."""
    psi = ot.solovev_psi(sp.nsimplify(c))
    L, _ = rg.colloc(s, kv, N, c)
    U, S, Vh = np.linalg.svd(L)
    out = []
    cf = float(sp.Rational(c))
    taus = 2 * np.pi * np.arange(N) / N
    for idx in range(1, 4):
        if S[-idx] > 1e-8 * S[0]:
            break
        w = Vh[-idx].conj().reshape(5, N)
        f = w[:3].copy()
        g = np.zeros((3, N), dtype=complex)
        for m in range(N):
            Rv, zv, td = rg.curve_point(float(s), cf, taus[m])
            A, defect, Mft, Mg = rg.state_matrix(psi, Rv, zv, kv)
            g[:, m] = Mg @ w[:, m]
        nrm = np.max(np.abs(f))
        out.append((f / nrm, g / nrm, S[-idx]))
    return out, S[::-1][:6]


if __name__ == '__main__':
    s = float(sys.argv[1]); kv = int(sys.argv[2]); N = int(sys.argv[3])
    c = sys.argv[4] if len(sys.argv) > 4 else '2'
    if kv == 1:
        # calibration: Killing fields, exact (f, g, h)
        psi = ot.solovev_psi(sp.nsimplify(c))
        cf = float(sp.Rational(c))
        taus = 2 * np.pi * np.arange(N) / N
        pts = [rg.curve_point(s, cf, t) for t in taus]
        pR, pz = sp.diff(psi, ot.R), sp.diff(psi, ot.z)
        Gs = lambda e: pR * sp.diff(e, ot.R) + pz * sp.diff(e, ot.z)
        for ve in ot.KILLING[1]:
            fl = [sp.lambdify((ot.R, ot.z), sp.sympify(x), 'numpy') for x in ve]
            gl = [sp.lambdify((ot.R, ot.z), Gs(sp.sympify(x)), 'numpy') for x in ve]
            hl = [sp.lambdify((ot.R, ot.z), Gs(Gs(sp.sympify(x))), 'numpy') for x in ve]
            ev = lambda fs: np.array([[complex(fn(p[0], p[1])) for p in pts] for fn in fs])
            f, g, hex_ = ev(fl), ev(gl), ev(hl)
            h, r, size, first, smin, smax, _ = extend(s, 1, N, c, f, g)
            print(f'calibration, Killing field {ve}: first-order residuals {max(first):.2e}; |h - G^2 v| = '
                  f'{np.max(np.abs(h - hex_)):.2e} (|h| = {np.max(np.abs(hex_)):.2e}); residual of G^2(E1) = '
                  f'{np.max(np.abs(r)):.2e} (terms {size:.2e}); h-system singular values {smin:.2e} .. {smax:.2e}')
    kers, S = kernel_first_order(s, kv, N, c)
    print(f's = {s!r} k = {kv} N = {N} c = {c}: smallest singular values of the first-order (regular) collocation:',
          ' '.join(f'{x:.2e}' for x in S))
    for f, g, sval in kers:
        h, r, size, first, smin, smax, pts = extend(s, kv, N, c, f, g)
        rc = np.fft.fft(r) / N
        print(f'  kernel element (sing. value {sval:.1e}): first-order residuals (E1..E6) max {max(first):.2e}; '
              f'|h| = {np.max(np.abs(h)):.3e}; h-system singular values {smin:.2e} .. {smax:.2e}')
        print(f'  OBSTRUCTION: residual of G^2(E1): max |r| = {np.max(np.abs(r)):.6e}, L2 = '
              f'{np.sqrt(np.mean(np.abs(r) ** 2)):.6e}; largest term of the equation {size:.3e}; '
              f'ratio {np.max(np.abs(r)) / size:.3e}')
        print('  Fourier tail of r (|n| = N/2):', f'{abs(rc[N // 2]):.1e}', ' leading |r_n|, n = 0..4:',
              ' '.join(f'{abs(x):.3e}' for x in rc[:5]))
