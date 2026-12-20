"""Referee check of a saved M289 trace (out/trace_*.npz), written independently of trace.py / trace_verify.py.

Differences from the lane's code:
  * the surface and its first and second derivatives come from sympy (exact formulas, lambdified);
  * the angle map A, C is evaluated by direct Fourier sums at the points, its derivatives by complex step;
  * the tangent vectors of x(theta,phi) = S(theta + A, phi + C) are assembled by the chain rule from the
    sympy derivatives, the second fundamental form of S is evaluated from S_tt, S_tp, S_pp (no FFT);
  * tau_g = II(b, n x b) with n = x_theta x x_phi / |.|, b = B/|B|;
  * the means are over a uniform grid in the Boozer angles that is not the lane's grid (odd sizes, offset).
Checks: (T) residuals E1 = v.Y/r0^2 and E2 = (phi-variation of |v|^2)/r0^2, the covariant components of
B = v/sqrt(g) (beta_theta = kappa, beta_phi = 1), and the twist data a1, a2, T(0) = -2 (1 + iota kappa) a2.

Usage: SW_CORES=14-15 swarm/sw run M289 swarm/M289/review/indep_trace.py <file.npz> [Nt Np]
"""
import sys
import numpy as np
import sympy as sp

z = np.load(sys.argv[1])
u, mA, mC = z['u'], z['mA'], z['mC']
eps, iota, R0, r0, mf, nf = (float(z[k]) for k in ('eps', 'iota', 'R0', 'r0', 'mf', 'nf'))
nA, nC = len(mA), len(mC)
aA, aC, kappa = u[:2 * nA], u[2 * nA:2 * nA + 2 * nC], u[-1]
Nt = int(sys.argv[2]) if len(sys.argv) > 2 else 301
Np = int(sys.argv[3]) if len(sys.argv) > 3 else 61

# exact surface S(t,p) and derivatives
t, p = sp.symbols('t p', real=True)
r = r0 * (1 + eps * sp.cos(mf * t - nf * p))
rho = R0 + r * sp.cos(t)
S = sp.Matrix([rho * sp.cos(p), rho * sp.sin(p), r * sp.sin(t)])
St, Sp = S.diff(t), S.diff(p)
Stt, Stp, Spp = St.diff(t), St.diff(p), Sp.diff(p)
f = {k: sp.lambdify((t, p), list(v), 'numpy') for k, v in
     dict(S=S, St=St, Sp=Sp, Stt=Stt, Stp=Stp, Spp=Spp).items()}


def ev(name, T, P):
    out = f[name](T, P)
    return np.stack([np.broadcast_to(np.asarray(c, dtype=complex if np.iscomplexobj(T) else float), T.shape)
                     for c in out])


def series(modes, coef, th, ph):
    n = len(modes)
    m, k = modes[:, 0], modes[:, 1]
    arg = th[..., None] * m + ph[..., None] * k
    return np.cos(arg) @ coef[:n] + np.sin(arg) @ coef[n:]


def angle_map(th, ph):
    return th + series(mA, aA, th, ph), ph + series(mC, aC, th, ph)


h = 1e-20


def jac(th, ph):
    """derivatives of (t,p) = (th + A, ph + C) by complex step"""
    t1, p1 = angle_map(th + 1j * h, ph + 0j)
    t2, p2 = angle_map(th + 0j, ph + 1j * h)
    return t1.imag / h, p1.imag / h, t2.imag / h, p2.imag / h   # t_th, p_th, t_ph, p_ph


th1 = 2 * np.pi * (np.arange(Nt) + 0.37) / Nt
ph1 = 2 * np.pi * (np.arange(Np) + 0.61) / Np


def block(th_rows):
    TH, PH = np.meshgrid(th_rows, ph1, indexing='ij')
    T_, P_ = angle_map(TH, PH)
    t_th, p_th, t_ph, p_ph = jac(TH, PH)
    St_, Sp_ = ev('St', T_, P_), ev('Sp', T_, P_)
    xt = St_ * t_th + Sp_ * p_th
    xp = St_ * t_ph + Sp_ * p_ph
    v = xp + iota * xt
    Y = xt - kappa * xp
    E1 = np.einsum('i...,i...', v, Y) / r0**2
    v2 = np.einsum('i...,i...', v, v)
    E2 = (v2 - v2.mean(axis=1, keepdims=True)) / r0**2
    sqrtg = v2 / GI
    B = v / sqrtg
    beta_t = np.einsum('i...,i...', B, xt)
    beta_p = np.einsum('i...,i...', B, xp)
    nvec = np.cross(xt, xp, axis=0)
    area = np.sqrt(np.einsum('i...,i...', nvec, nvec))
    n = nvec / area
    gpsi = area / sqrtg
    Bmod = np.sqrt(np.einsum('i...,i...', B, B))
    b = B / Bmod
    e = np.cross(n, b, axis=0)
    G11 = np.einsum('i...,i...', St_, St_)
    G12 = np.einsum('i...,i...', St_, Sp_)
    G22 = np.einsum('i...,i...', Sp_, Sp_)
    det = G11 * G22 - G12**2

    def comps(w):
        w1, w2 = np.einsum('i...,i...', w, St_), np.einsum('i...,i...', w, Sp_)
        return (G22 * w1 - G12 * w2) / det, (G11 * w2 - G12 * w1) / det

    bt, bp = comps(b)
    et, ep = comps(e)
    tang = max(np.abs(b - (St_ * bt + Sp_ * bp)).max(), np.abs(e - (St_ * et + Sp_ * ep)).max())
    Stt_, Stp_, Spp_ = ev('Stt', T_, P_), ev('Stp', T_, P_), ev('Spp', T_, P_)
    IItt = np.einsum('i...,i...', n, Stt_)
    IItp = np.einsum('i...,i...', n, Stp_)
    IIpp = np.einsum('i...,i...', n, Spp_)
    tau_g = IItt * bt * et + IItp * (bt * ep + bp * et) + IIpp * bp * ep
    jacm = (t_th * p_ph - t_ph * p_th).min()
    return dict(E1=np.abs(E1).max(), E2=np.abs(E2).max(), bt=np.abs(beta_t - kappa).max(),
                bp=np.abs(beta_p - 1).max(), Bmin=Bmod.min(), Bmax=Bmod.max(),
                Bvar=np.abs(Bmod - Bmod.mean(axis=1, keepdims=True)).max(), tang=tang, jac=jacm,
                s1=np.sum(1 / gpsi**2), s2=np.sum(tau_g / gpsi**2), cnt=gpsi.size)


GI = 1 + iota * kappa
res = [block(th1[i:i + 8]) for i in range(0, Nt, 8)]
agg = lambda k, fn: fn([d[k] for d in res])
cnt = agg('cnt', sum)
a1 = agg('s1', sum) / cnt
a2 = agg('s2', sum) / cnt
print("file %s: eps = %g, iota = %.15f, kappa = %.12f, grid %d x %d (offset, not the lane's)" %
      (sys.argv[1], eps, iota, kappa, Nt, Np))
print("(T): max|E1| = %.2e, max|E2| = %.2e" % (agg('E1', max), agg('E2', max)))
print("beta_theta - kappa: %.2e, beta_phi - 1: %.2e" % (agg('bt', max), agg('bp', max)))
print("|B| in [%.6f, %.6f], max phi-variation at fixed theta %.2e" % (agg('Bmin', min), agg('Bmax', max),
                                                                    agg('Bvar', max)))
print("min Jacobian of the angle map %.4f; tangency check of b, e in the S frame %.1e" %
      (agg('jac', min), agg('tang', max)))
print("a1 = %.10f, a2 = %.10f, lambda_* = 2 a2/a1 = %.10f, T(0) = -2(G+iota I) a2 = %.8f" %
      (a1, a2, 2 * a2 / a1, -2 * GI * a2))
