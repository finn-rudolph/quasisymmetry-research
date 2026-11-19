"""M45: the one-torus system (S1) as a REGULAR linear ODE system of dimension 5 along the poloidal curve.

State w = (f_R, f_P, f_Z, pi, gamma):  f = v|Gamma (cylindrical components of the mode e^{i k phi}),
pi := (coefficient vector of f' in E3) . f'   (= grad psi . f' / 2),   gamma := g_P = (grad psi . grad v_phi)|Gamma.
    E1, E2, definition of pi  ->  f' = F(f, pi)
    E3, E4, gamma             ->  g = g(f, f', gamma)
    E5 - lambda d/dt E3       ->  pi'      (lambda: E5 has lambda * (g'-coefficient of d/dt E3))
    E6                        ->  gamma'
No division by P_t = (|B|^2)_t / 2 occurs: the singular points of M28's reduced form (C1)/(C2) are artefacts of
eliminating beta. Periodic solutions <=> eigenvalue 1 of the monodromy matrix over one poloidal circuit.

Usage (repository root):
    swarm/sw run M45 swarm/M45/regular.py sv <s> <k> <N,N,...> [c]      # collocation of w' = A w: singular values
    swarm/sw run M45 swarm/M45/regular.py mono <s> <k> [c]              # monodromy (float64, DOP853), eigenvalues
    swarm/sw run M45 swarm/M45/regular.py scan <k> <s0> <s1> <n> [c]    # det(M - 1) along s
"""
import sys
import functools
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import solve_ivp

sys.path.insert(0, 'swarm/M45')
from onetorus import R, z, k, COMPS, JET, Dtot, equations, solovev_psi   # noqa: E402

F = {j: sp.symbols(f'f_{j} ft_{j} g_{j} gt_{j}') for j in COMPS}


@functools.lru_cache(maxsize=None)
def reduced(psi, Ipol=1):
    """Symbolic coefficients of the six equations in (f, ft, g, gt) and the pieces needed for the state matrix."""
    eqs, Mjet, Bf, dpsi = equations(psi, Ipol)
    psiR, psiz = dpsi
    n2 = psiR ** 2 + psiz ** 2
    # d_R = a T + b G, d_z = c T + d G   (T = B_pol . grad, G = grad psi . grad)
    a_, b_, c_, d_ = R * psiz / n2, psiR / n2, -R * psiR / n2, psiz / n2
    Tf = lambda e: sp.together((psiz * sp.diff(e, R) - psiR * sp.diff(e, z)) / R)
    Gf = lambda e: sp.together(psiR * sp.diff(e, R) + psiz * sp.diff(e, z))
    # commutator [G, T] = wT T + wG G
    WR = Gf(psiz / R) - Tf(psiR)
    Wz = Gf(-psiR / R) - Tf(psiz)
    wT, wG = sp.together(WR * a_ + Wz * c_), sp.together(WR * b_ + Wz * d_)
    sub = {}
    for j in COMPS:
        v, p, q, r, s_, w = JET[j]
        f, ft, g, gt = F[j]
        ftt, h = sp.symbols(f'ftt_{j} h_{j}')
        pe, qe = a_ * ft + b_ * g, c_ * ft + d_ * g
        # T and G of p = a ft + b g and of q = c ft + d g, as functions on the plane
        Tp = Tf(a_) * ft + a_ * ftt + Tf(b_) * g + b_ * gt
        Gp = Gf(a_) * ft + a_ * (gt + wT * ft + wG * g) + Gf(b_) * g + b_ * h
        Tq = Tf(c_) * ft + c_ * ftt + Tf(d_) * g + d_ * gt
        Gq = Gf(c_) * ft + c_ * (gt + wT * ft + wG * g) + Gf(d_) * g + d_ * h
        sub.update({v: f, p: pe, q: qe, r: a_ * Tp + b_ * Gp, s_: c_ * Tp + d_ * Gp, w: c_ * Tq + d_ * Gq})
    red = [e.subs(sub, simultaneous=True) for e in eqs]
    names = ('f', 'ft', 'g', 'gt')
    coef = {}
    for i, e in enumerate(red):
        for m, nm in enumerate(names):
            coef[i, nm] = [sp.together(sp.diff(e, F[j][m])) for j in COMPS]
    junk = []
    for i, e in enumerate(red):
        for j in COMPS:
            for nm in (f'ftt_{j}', f'h_{j}'):
                junk.append(sp.diff(e, sp.Symbol(nm)))
    # t-derivatives of the E3 coefficients
    d3 = {nm: [Tf(cc) for cc in coef[2, nm]] for nm in ('f', 'ft', 'g')}
    return coef, d3, junk, (psiR, psiz)


def check_symbolic(c=2):
    psi = solovev_psi(c)
    coef, d3, junk, _ = reduced(psi)
    print('ftt and h coefficients (must vanish):', set(sp.simplify(x) for x in junk))
    print('E1, E2 free of g, gt:', [sp.simplify(x) for i in (0, 1) for nm in ('g', 'gt') for x in coef[i, nm]])
    print('E3, E4 free of gt:', [sp.simplify(x) for i in (2, 3) for x in coef[i, 'gt']])
    print('E3 ft-coefficients:', [sp.simplify(x) for x in coef[2, 'ft']])
    print('E3 g-coefficients :', [sp.simplify(x) for x in coef[2, 'g']])
    print('E4 g-coefficients :', [sp.simplify(x) for x in coef[3, 'g']])
    print('E5 gt-coefficients:', [sp.simplify(x) for x in coef[4, 'gt']])
    print('E6 gt-coefficients:', [sp.simplify(x) for x in coef[5, 'gt']])


@functools.lru_cache(maxsize=None)
def compiled(psi, Ipol=1, modules='numpy'):
    coef, d3, junk, dpsi = reduced(psi, Ipol)
    order = [(i, nm) for i in range(6) for nm in ('f', 'ft', 'g', 'gt')]
    flat = [x for key in order for x in coef[key]] + [x for nm in ('f', 'ft', 'g') for x in d3[nm]]
    fn = sp.lambdify((R, z, k), flat, modules=modules, cse=True)
    return fn, order


def state_matrix(psi, Rv, zv, kv, Ipol=1, modules='numpy'):
    """5 x 5 matrix A with w' = A w (derivative along the field line: d/dt = B_pol . grad), at one point."""
    fn, order = compiled(psi, Ipol, modules)
    vals = fn(Rv, zv, kv)
    if modules == 'numpy':
        mat = lambda rows: np.array(rows, dtype=complex)
        solve = np.linalg.solve
        zeros = lambda n, m: np.zeros((n, m), dtype=complex)
    else:
        mat = lambda rows: mp.matrix(rows)
        solve = lambda Am, Bm: mp.inverse(Am) * Bm
        zeros = lambda n, m: mp.zeros(n, m)
    C = {}
    pos = 0
    for key in order:
        C[key] = [vals[pos + j] for j in range(3)]
        pos += 3
    D3 = {}
    for nm in ('f', 'ft', 'g'):
        D3[nm] = [vals[pos + j] for j in range(3)]
        pos += 3
    # columns of the state: f_R, f_P, f_Z, pi, gamma.  Step 1: ft = Mft * state
    M1 = mat([C[0, 'ft'], C[1, 'ft'], C[2, 'ft']])
    rhs1 = zeros(3, 5)
    for j in range(3):
        rhs1[0, j] = -C[0, 'f'][j]
        rhs1[1, j] = -C[1, 'f'][j]
    rhs1[2, 3] = 1
    Mft = solve(M1, rhs1)                      # 3 x 5
    # Step 2: g = Mg * state, from E3, E4 and g_P = gamma
    M2 = mat([C[2, 'g'], C[3, 'g'], [0, 1, 0]])
    rhs2 = zeros(3, 5)
    for i, e in ((0, 2), (1, 3)):
        for col in range(5):
            acc = 0
            for j in range(3):
                acc += C[e, 'ft'][j] * Mft[j, col]
            if col < 3:
                acc += C[e, 'f'][col]
            rhs2[i, col] = -acc
    rhs2[2, 4] = 1
    Mg = solve(M2, rhs2)                       # 3 x 5
    # lambda: gt-coefficient of E5 = lambda * g-coefficient of E3
    jmax = max(range(3), key=lambda j: abs(C[2, 'g'][j]))
    lam = C[4, 'gt'][jmax] / C[2, 'g'][jmax]
    A = zeros(5, 5)
    for col in range(5):
        for j in range(3):
            A[j, col] = Mft[j, col]
        # pi' = cft3' . ft + cft3 . ftt, with
        # lam * cft3 . ftt = (a5 - lam a3') . f + (cft5 - lam a3 - lam cft3') . ft + (cg5 - lam cg3') . g
        acc = 0
        for j in range(3):
            fj = 1 if col == j else 0
            acc += (C[4, 'f'][j] - lam * D3['f'][j]) * fj
            acc += (C[4, 'ft'][j] - lam * C[2, 'f'][j] - lam * D3['ft'][j]) * Mft[j, col]
            acc += (C[4, 'g'][j] - lam * D3['g'][j]) * Mg[j, col]
        pid = acc / lam
        for j in range(3):
            pid += D3['ft'][j] * Mft[j, col]
        A[3, col] = pid
        # gamma' from E6: cgt6_P * gt_P = -(a6 . f + cft6 . ft + cg6 . g)
        acc = 0
        for j in range(3):
            fj = 1 if col == j else 0
            acc += C[5, 'f'][j] * fj + C[5, 'ft'][j] * Mft[j, col] + C[5, 'g'][j] * Mg[j, col]
        A[4, col] = -acc / C[5, 'gt'][1]
    # consistency: E5 gt-coefficient parallel to E3 g-coefficient; E6 gt only in the phi component
    defect = max(abs(C[4, 'gt'][j] - lam * C[2, 'g'][j]) for j in range(3))
    defect = max(defect, abs(C[5, 'gt'][0]), abs(C[5, 'gt'][2]))
    return A, defect, Mft, Mg


def curve_point(s, c, tau, lib=np):
    Rv = lib.sqrt(1 + lib.sqrt(s) * lib.cos(tau))
    zv = lib.sqrt(s / c) * lib.sin(tau) / Rv
    return Rv, zv, -4 * lib.sqrt(c) * Rv        # R, z, d tau / dt


def monodromy(s, kv, c=2.0, rtol=1e-12, atol=1e-13):
    """Fundamental matrix of dw/dtau = A w / taudot from tau = 0 to 2 pi (float64)."""
    psi = solovev_psi(sp.nsimplify(c))

    def rhs(tau, y):
        Rv, zv, td = curve_point(s, c, tau)
        A, _, _, _ = state_matrix(psi, Rv, zv, kv)
        return ((A / td) @ y.reshape(5, 5)).reshape(-1)

    sol = solve_ivp(rhs, (0.0, 2 * np.pi), np.eye(5, dtype=complex).reshape(-1), method='DOP853',
                    rtol=rtol, atol=atol)
    return sol.y[:, -1].reshape(5, 5), sol.nfev


def colloc(s, kv, N, c=2):
    """Collocation matrix of taudot * D_tau - A on N (odd) equispaced points in tau; float64."""
    psi = solovev_psi(sp.nsimplify(c))
    cf = float(sp.Rational(c))
    taus = 2 * np.pi * np.arange(N) / N
    D = np.zeros((N, N))
    for m in range(N):
        for n in range(N):
            if m != n:
                D[m, n] = 0.5 * (-1) ** ((m - n) % 2) / np.sin(np.pi * (m - n) / N)
    L = np.zeros((5 * N, 5 * N), dtype=complex)
    dmax = 0.0
    for m in range(N):
        Rv, zv, td = curve_point(float(s), cf, taus[m])
        A, defect, _, _ = state_matrix(psi, Rv, zv, kv)
        dmax = max(dmax, defect)
        for a in range(5):
            L[a * N + m, a * N:(a + 1) * N] += td * D[m]
            for b in range(5):
                L[a * N + m, b * N + m] -= A[a, b]
    return L, dmax


def q_factor(s, c=2.0):
    return mp.quad(lambda t: (1 + mp.sqrt(s) * mp.cos(t)) ** mp.mpf(-1.5), [0, mp.pi, 2 * mp.pi]) / (8 * mp.pi * mp.sqrt(c))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'checksym':
        check_symbolic()
    elif cmd == 'sv':
        s = sp.Rational(sys.argv[2]); kv = int(sys.argv[3])
        c = sp.Rational(sys.argv[5]) if len(sys.argv) > 5 else 2
        for N in [int(a) for a in sys.argv[4].split(',')]:
            L, dmax = colloc(s, kv, N, c)
            sv = np.linalg.svd(L, compute_uv=False)
            print(f's = {s} k = {kv} N = {N}: smallest singular values', ' '.join(f'{x:.3e}' for x in sv[::-1][:7]),
                  f'| largest {sv[0]:.2e} | defect {dmax:.1e}', flush=True)
    elif cmd == 'mono':
        s = float(sp.Rational(sys.argv[2])); kv = int(sys.argv[3])
        c = float(sp.Rational(sys.argv[4])) if len(sys.argv) > 4 else 2.0
        M, nfev = monodromy(s, kv, c)
        ev = np.linalg.eigvals(M)
        print(f's = {s} k = {kv} c = {c}: q = {float(q_factor(s, c)):.6f}, nfev = {nfev}, det M = {np.linalg.det(M):.6f}')
        print('  eigenvalues of M:', ' '.join(f'{e:.6f}' for e in ev))
        print('  |eig - 1|:', ' '.join(f'{abs(e - 1):.3e}' for e in ev), ' det(M - 1) =', f'{np.linalg.det(M - np.eye(5)):.6e}')
        print('  singular values of M - 1:', ' '.join(f'{x:.3e}' for x in np.linalg.svd(M - np.eye(5), compute_uv=False)))
    elif cmd == 'scan':
        kv = int(sys.argv[2]); s0 = float(sys.argv[3]); s1 = float(sys.argv[4]); n = int(sys.argv[5])
        c = float(sp.Rational(sys.argv[6])) if len(sys.argv) > 6 else 2.0
        for s in np.linspace(s0, s1, n):
            M, nfev = monodromy(s, kv, c)
            d = np.linalg.det(M - np.eye(5))
            dm = np.linalg.det(M)
            sv = np.linalg.svd(M - np.eye(5), compute_uv=False)
            # real form: conj(d) = -d / det M  =>  rho = Im-part of d * exp(-i arg(det M) / 2) (see NOTES)
            rho = d * np.exp(-0.5j * np.angle(dm))
            print(f's = {s:.5f} q = {float(q_factor(s, c)):.5f} k q = {kv * float(q_factor(s, c)):.4f} '
                  f'det(M-1) = {d:.4e} |detM| = {abs(dm):.6f} rho = {rho:.4e} smin = {sv[-1]:.3e} {sv[-2]:.3e}', flush=True)
