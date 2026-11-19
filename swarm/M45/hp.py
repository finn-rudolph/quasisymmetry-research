"""M45: high-precision monodromy of the regular one-torus system (regular.py) and the exceptional tori.

Piecewise Chebyshev collocation of dW/dtau = (A / taudot) W on [0, 2 pi] (m subintervals, degree Nc), coefficients
evaluated with mpmath, linear algebra with python-flint (acb, approximate solve; precision set by `prec` bits).
    rho_k(s) = Im( det(M_k(s) - 1) * exp(-5 pi i k q(s)) ),   det M_k = exp(10 pi i k q)   (checked)

Usage (repository root):
    swarm/sw run M45 swarm/M45/hp.py rho  <s> <k> [c] [m] [Nc] [prec]        # rho, det, singular values of M - 1
    swarm/sw run M45 swarm/M45/hp.py root <s_guess> <k> [c] [m] [Nc] [prec]   # secant iteration on rho; saves the kernel
"""
import sys
import json
import mpmath as mp
import sympy as sp
import flint

sys.path.insert(0, 'swarm/M45')
import regular as rg                                   # noqa: E402
from onetorus import solovev_psi                       # noqa: E402


def cheb(N):
    """Chebyshev-Lobatto nodes x_j = cos(pi j / N) (x_0 = 1, x_N = -1) and the differentiation matrix (mpmath)."""
    x = [mp.cos(mp.pi * j / N) for j in range(N + 1)]
    cw = [2 if j in (0, N) else 1 for j in range(N + 1)]
    D = mp.zeros(N + 1, N + 1)
    for i in range(N + 1):
        for j in range(N + 1):
            if i != j:
                D[i, j] = mp.mpf(cw[i]) / cw[j] * (-1) ** ((i + j) % 2) / (x[i] - x[j])
    for i in range(N + 1):
        D[i, i] = -sum(D[i, j] for j in range(N + 1) if j != i)
    return x, D


def to_acb(v):
    v = mp.mpmathify(v)
    return flint.acb(flint.arb(mp.re(v)), flint.arb(mp.im(v)))


def q_factor(s, c, n=600):
    """Safety factor q(s) = (1 / (8 pi sqrt c)) int_0^{2 pi} (1 + sqrt(s) cos tau)^(-3/2) dtau (trapezoid, periodic)."""
    rs = mp.sqrt(s)
    tot = sum((1 + rs * mp.cos(2 * mp.pi * j / n)) ** mp.mpf(-1.5) for j in range(n))
    return tot * (2 * mp.pi / n) / (8 * mp.pi * mp.sqrt(c))


def transfer_matrices(s, kv, c=2, m=48, Nc=24):
    """Transfer matrices Phi_i over [tau_{i-1}, tau_i], tau_i = 2 pi i / m (lists of flint acb_mat 5 x 5)."""
    psi = solovev_psi(sp.nsimplify(c))
    s = mp.mpf(s); cm = mp.mpf(c)
    x, D = cheb(Nc)
    h = 2 * mp.pi / m
    n = 5 * (Nc + 1)
    Dfl = [[to_acb(D[i, j] * 2 / h) for j in range(Nc + 1)] for i in range(Nc + 1)]
    one, zero = flint.acb(1), flint.acb(0)
    Phis = []
    for i in range(m):
        ta = h * i
        ent = [[zero] * n for _ in range(n)]
        for j in range(Nc + 1):
            tau = ta + h * (1 + x[j]) / 2            # x = -1 (j = Nc) is the start, x = 1 (j = 0) the end
            if j == Nc:
                for a in range(5):
                    ent[j * 5 + a][j * 5 + a] = one
                continue
            Rv, zv, td = rg.curve_point(s, cm, tau, lib=mp)
            A, defect, _, _ = rg.state_matrix(psi, Rv, zv, kv, modules='mpmath')
            for a in range(5):
                row = ent[j * 5 + a]
                for l in range(Nc + 1):
                    row[l * 5 + a] = Dfl[j][l]
                for b in range(5):
                    row[j * 5 + b] = row[j * 5 + b] - to_acb(A[a, b] / td)
        K = flint.acb_mat(n, n, [e for row in ent for e in row])
        rhs = flint.acb_mat(n, 5, [one if (r >= Nc * 5 and r - Nc * 5 == col) else zero
                                   for r in range(n) for col in range(5)])
        W = K.solve(rhs, algorithm='approx')
        Phis.append(flint.acb_mat(5, 5, [W[a, b] for a in range(5) for b in range(5)]))   # node j = 0: the end
    return Phis


def to_mp(M):
    out = mp.zeros(M.nrows(), M.ncols())
    for a in range(M.nrows()):
        for b in range(M.ncols()):
            e = M[a, b]
            out[a, b] = mp.mpc(mp.mpf(e.real.mid().str(flint.ctx.dps + 5, radius=False)),
                               mp.mpf(e.imag.mid().str(flint.ctx.dps + 5, radius=False)))
    return out


def monodromy(s, kv, c=2, m=48, Nc=24):
    Phis = transfer_matrices(s, kv, c, m, Nc)
    M = Phis[0]
    for P in Phis[1:]:
        M = P * M
    return to_mp(M), Phis


def rho(s, kv, c=2, m=48, Nc=24, full=False):
    M, Phis = monodromy(s, kv, c, m, Nc)
    q = q_factor(mp.mpf(s), mp.mpf(c))
    alpha = 10 * mp.pi * kv * q
    d = mp.det(M - mp.eye(5))
    val = d * mp.exp(-0.5j * alpha)
    if full:
        return val, M, Phis, q, mp.det(M) - mp.exp(1j * alpha)
    return mp.im(val)


def setprec(prec):
    mp.mp.prec = prec
    flint.ctx.prec = prec


if __name__ == '__main__':
    cmd = sys.argv[1]
    s0 = sys.argv[2]; kv = int(sys.argv[3])
    c = sp.Rational(sys.argv[4]) if len(sys.argv) > 4 else sp.Integer(2)
    m = int(sys.argv[5]) if len(sys.argv) > 5 else 48
    Nc = int(sys.argv[6]) if len(sys.argv) > 6 else 24
    prec = int(sys.argv[7]) if len(sys.argv) > 7 else 200
    setprec(prec)
    cq = mp.mpf(c.p) / c.q
    if cmd == 'rho':
        s = mp.mpf(sp.Rational(s0).p) / sp.Rational(s0).q if '/' in s0 else mp.mpf(s0)
        val, M, Phis, q, dph = rho(s, kv, cq, m, Nc, full=True)
        U, S, V = mp.svd_c(M - mp.eye(5))
        print(f's = {mp.nstr(s, 40)} k = {kv} c = {c} m = {m} Nc = {Nc} prec = {prec}')
        print('  q =', mp.nstr(q, 40))
        print('  det(M-1) e^(-5 pi i k q) =', mp.nstr(val, 35))
        print('  |det M - e^(10 pi i k q)| =', mp.nstr(abs(dph), 5))
        print('  singular values of M - 1:', [mp.nstr(x, 12) for x in S])
        print('  eigenvalues of M:', [mp.nstr(e, 15) for e in mp.eig(M)[0]])
    elif cmd == 'root':
        sa = mp.mpf(s0)
        sb = sa * (1 + mp.mpf(10) ** -9)
        fa = rho(sa, kv, cq, m, Nc); fb = rho(sb, kv, cq, m, Nc)
        for it in range(12):
            sc = sb - fb * (sb - sa) / (fb - fa)
            print(f'  secant {it}: s = {mp.nstr(sc, 45)}  step {mp.nstr(sc - sb, 5)}  rho(prev) = {mp.nstr(fb, 5)}', flush=True)
            sa, fa = sb, fb
            sb = sc
            if abs(sb - sa) < mp.mpf(2) ** (-prec + 40) * abs(sb):
                break
            fb = rho(sb, kv, cq, m, Nc)
        s = sb
        val, M, Phis, q, dph = rho(s, kv, cq, m, Nc, full=True)
        U, S, V = mp.svd_c(M - mp.eye(5))
        print(f'root: k = {kv} c = {c} m = {m} Nc = {Nc} prec = {prec}')
        print('  s* =', mp.nstr(s, 45))
        print('  q(s*) =', mp.nstr(q, 40), ' k q =', mp.nstr(kv * q, 40))
        print('  det(M-1) e^(-5 pi i k q) =', mp.nstr(val, 10), ' |det M - e^(10 pi i k q)| =', mp.nstr(abs(dph), 5))
        print('  singular values of M - 1:', [mp.nstr(x, 12) for x in S])
        w0 = V[4, :].H            # right singular vector of the smallest singular value (svd_c: A = U diag(S) V)
        print('  |(M - 1) w0| =', mp.nstr(mp.norm((M - mp.eye(5)) * w0), 5))
        out = {'k': kv, 'c': str(c), 'm': m, 'Nc': Nc, 'prec': prec, 's': mp.nstr(s, 60), 'q': mp.nstr(q, 60),
               'singular_values': [mp.nstr(x, 20) for x in S],
               'w0': [[mp.nstr(mp.re(w0[a]), 60), mp.nstr(mp.im(w0[a]), 60)] for a in range(5)]}
        tag = f'k{kv}_c{str(c).replace("/", "o")}_s{mp.nstr(s, 4)}'
        with open(f'swarm/M45/runs/root_{tag}.json', 'w') as fh:
            json.dump(out, fh, indent=1)
        print('  saved swarm/M45/runs/root_' + tag + '.json')
