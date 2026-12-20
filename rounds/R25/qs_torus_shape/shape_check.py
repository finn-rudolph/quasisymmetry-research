"""Leading-order shape of the selected QS tori of X144 (and the X144 cable core).

Checks for rounds/R25/qs_torus_shape/answer.md. Not a lane script.

A. X144 transverse (1,2m) [a808ac75]: the explicit first-order correction of swarm/X144/spin-checks.md.
   Verifies the trace identity, lists the label Fourier coefficients of the normal displacement y.eta on r=1,
   and maps label mode (j,n) of exp(i(js+nt)) to physical mode (poloidal j, toroidal (n-j)m).
B. X144 phase (4,5m) [987793c5]: the limiting solution of swarm/X144/phase.md section 1 with the leading phase
   z = beta sin 5s (the O(beta^2) part z_* is dropped, so the numbers are leading order in beta).
C. Numerical check of the label -> physical mode map: build the first-order surface
   X = e_R(tau) + eps P(tau) R(m tau)(y + u eta) on r=1 (axial term Z dropped, it is tangent to leading order),
   compute the scaled section radius rho(theta, phi) and its Fourier coefficients by exact change of variables.
D. X144 cable [8f47a28f]: the order-one core offset c(tau) of swarm/X144/construction.md section 2.

Run from the repository root:
  SW_CORES=18-19 SW_MEM_GB=1 SW_THREADS=1 swarm/sw run ORCH rounds/R25/qs_torus_shape/shape_check.py
"""
import numpy as np
import sympy as sp

print("== A. X144 (1,2m): explicit first-order correction (spin-checks.md)")
a = sp.Rational(1, 5)
xi, s = sp.symbols("xi s")
q = (1 / a - a) / (2 * a**2 * xi**3) * (a * xi**2 - sp.log(1 + a * xi**2))
ident = sp.simplify(xi * sp.diff(q, xi) + 3 * q - (1 / a - a) * xi / (1 + a * xi**2))
print("xi q' + 3q - (1/a-a) xi/(1+a xi^2) =", ident)
E = sp.exp(-sp.I * s) * (1 + a * sp.exp(2 * sp.I * s)) / (1 + a * sp.exp(-2 * sp.I * s))
E_alt = a * sp.exp(sp.I * s) + (1 - a**2) * sp.exp(-sp.I * s) / (1 + a * sp.exp(-2 * sp.I * s))
print("E(s) - [a e^{is} + (1-a^2) e^{-is}/(1+a e^{-2is})] =", sp.simplify(sp.expand(E - E_alt)))
rhs_circle = ((1 / a - a) * xi / (1 + a * xi**2)).subs(xi, sp.exp(-sp.I * s))
print("on the circle xi=e^{-is}: (1/a-a)xi/(1+a xi^2) - (E/a - e^{is}) =",
      sp.simplify(sp.expand(rhs_circle - (E / a - sp.exp(sp.I * s)))))
ser = sp.series(q, xi, 0, 10).removeO()
cs = {k: sp.nsimplify(ser.coeff(xi, k)) for k in range(10) if ser.coeff(xi, k) != 0}
print("q(xi) = sum c_k xi^k, c_k:", cs)
print("normal displacement per unit u on r=1: 1/4 + Re(e^{it} xi q'(xi)), xi = e^{-is}")
print("label mode (j,n) -> physical (poloidal j, toroidal (n-j) m); complex coefficient of e^{i(js+nt)}:")
print("  (0,0) -> (0,0): 1/4   [axisymmetric mean scaling]")
for k, ck in cs.items():
    print(f"  (-{k},1) -> (-{k}, {k+1}m): k c_k/2 = {sp.nsimplify(k * ck / 2)}  [NOT axisymmetric]")

print()
print("== B. X144 (4,5m): limiting solution of phase.md section 1, leading phase z = beta sin 5s")
Ns = 512
sg = 2 * np.pi * np.arange(Ns) / Ns
for beta in (0.05, 0.1, 0.2):
    chi = 4 * sg - beta * np.sin(5 * sg)
    Ehat = np.fft.fft(np.exp(-1j * chi)) / Ns  # Ehat[j] = coefficient of e^{ijs}
    Ej = lambda j: Ehat[j % Ns]
    aa = Ej(1).real
    nz = [j for j in range(-30, 31) if abs(Ej(j)) > 1e-14]
    assert all((j - 1) % 5 == 0 for j in nz)
    # y.QY on r=1 = (1/a) Re{ e^{it} [ sum_{j>=2} j E_j/(j-1) e^{ijs} + sum_{j>=1} j E_{-j}/(j+3) e^{-ijs} ] }
    rows = []
    for j in nz:
        if j >= 2:
            c = j * Ej(j) / (j - 1) / (2 * aa)
        elif j <= -1:
            c = (-j) * Ej(j) / (-j + 3) / (2 * aa)
        else:
            continue  # j = 1 is the resonant pair (free translations set to zero; axisymmetric anyway)
        rows.append((j, c))
    print(f" beta={beta}: a=E_1={aa:.6f} (J_1(beta)~beta/2={beta/2:.6f}), E_-4={Ej(-4).real:.6f}")
    for j, c in rows:
        if abs(c) > 1e-6:
            print(f"   label ({j},1) -> physical ({j}, {1-j}m): coefficient {c.real:+.6f}{c.imag:+.2e}i")

print()
print("== C. Numerical check of the label -> physical map on the first-order surface")


def surface_modes(m, eps, u, eta_r, eta_vec, modes, Ns=96, Nt_per_m=48):
    """rho(theta,phi) Fourier coefficients of the scaled section radius of
    X = e_R(tau) + eps*(U1 e_R - U2 e_z), U = R(t)(y + u eta(y,t)), y = (cos s, sin s), t = m tau, phi = tau."""
    Nt = Nt_per_m * m
    s1 = 2 * np.pi * np.arange(Ns) / Ns
    t1 = 2 * np.pi * np.arange(Nt) / Nt  # tau grid
    S, TAU = np.meshgrid(s1, t1, indexing="ij")
    T = m * TAU
    e1, e2 = eta_vec(S, T)
    Y1 = np.cos(S) + u * e1
    Y2 = np.sin(S) + u * e2
    U1 = np.cos(T) * Y1 - np.sin(T) * Y2
    U2 = np.sin(T) * Y1 + np.cos(T) * Y2
    # physical cylinder coordinates: R = 1 + eps U1, z = -eps U2, phi = tau; scaled section = (U1, U2)
    rho = np.hypot(U1, U2)
    theta = np.arctan2(U2, U1)
    per = np.angle(np.exp(1j * (theta - S - T)))  # periodic part of theta - s - t (small)
    k = np.fft.fftfreq(Ns, 1.0 / Ns)
    dper = np.real(np.fft.ifft(1j * k[:, None] * np.fft.fft(per, axis=0), axis=0))
    theta_s = 1.0 + dper  # d theta / d s at fixed tau
    out = {}
    for (kk, ll) in modes:
        val = np.mean(rho * np.exp(-1j * (kk * theta + ll * TAU)) * theta_s)  # = (1/4pi^2) int int ... dtheta dphi
        out[(kk, ll)] = val
    return out


# (1,2m): eta = y/4 + Re(e^{it} grad q(xi)), grad q = (q', -i q') for xi = x - i y
qp = sp.lambdify(xi, sp.diff(q, xi), "numpy")


def eta_12m(S, T):
    xiv = np.exp(-1j * S)
    g = np.exp(1j * T) * qp(xiv)
    return 0.25 * np.cos(S) + np.real(g), 0.25 * np.sin(S) + np.real(-1j * g)


for m in (5, 8):
    eps = m ** (-4.0 / 3.0)
    for u in (1e-3, 2e-3):
        modes = [(0, 0), (1, 0), (-1, 2 * m), (-3, 4 * m), (-5, 6 * m), (-1, m), (1, m), (0, m), (0, 2 * m)]
        out = surface_modes(m, eps, u, None, eta_12m, modes)
        print(f" (1,2m) m={m} u={u}: (rho_hat(0,0)-1)/u={((out[(0,0)]-1)/u).real:.5f}  "
              + "  ".join(f"{kl}:{(out[kl]/u).real:+.5f}{(out[kl]/u).imag:+.1e}i" for kl in modes[2:]))

# (4,5m) at beta = 0.1: same construction from the q_+, q_- series
beta = 0.1
chi = 4 * sg - beta * np.sin(5 * sg)
Ehat = np.fft.fft(np.exp(-1j * chi)) / Ns
aa = Ehat[1].real
Jp = [j for j in range(2, 60) if abs(Ehat[j % Ns]) > 1e-15]
Jm = [j for j in range(1, 60) if abs(Ehat[(-j) % Ns]) > 1e-15]


def eta_45m(S, T):
    w = np.exp(1j * S)
    # q_+(w) = sum_{j>=2} E_j/(j-1) w^j ;  q_-(wbar) = sum_{j>=1} E_{-j}/(j+3) wbar^j
    qpp = sum(Ehat[j % Ns] / (j - 1) * j * w ** (j - 1) for j in Jp)  # dq_+/dw
    qmp = sum(Ehat[(-j) % Ns] / (j + 3) * j * np.conj(w) ** (j - 1) for j in Jm)  # dq_-/dwbar
    # grad q_+ = (q_+', i q_+'), grad q_- = (q_-', -i q_-')
    g1 = np.exp(1j * T) * (qpp + qmp) / aa
    g2 = np.exp(1j * T) * (1j * qpp - 1j * qmp) / aa
    return 0.25 * np.cos(S) + np.real(g1), 0.25 * np.sin(S) + np.real(g2)


for m in (5, 9):
    eps = m ** (-4.0 / 3.0)
    u = 1e-4
    modes = [(0, 0), (-4, 5 * m), (6, -5 * m), (-9, 10 * m), (-1, 2 * m), (1, 0)]
    out = surface_modes(m, eps, u, None, eta_45m, modes, Ns=128, Nt_per_m=64)
    pred = 4 * Ehat[(-4) % Ns].real / 7 / (2 * aa)
    print(f" (4,5m) beta={beta} m={m} u={u}: predicted (-4,5m) coefficient {pred:+.5f};  "
          + "  ".join(f"{kl}:{(out[kl]/u).real:+.5f}" for kl in modes[1:]))

print()
print("== D. X144 cable core offset c(tau) = 4(cos(3tau/2), sin(3tau/2) + sin(5tau/2)/4), tau in [0,4pi]")
tt = np.linspace(0, 4 * np.pi, 400001)
for lam in (0.0, 0.5, 1.0):
    c = 4 * np.array([np.cos(1.5 * tt), np.sin(1.5 * tt) + lam * np.sin(2.5 * tt) / 4])
    ang = np.unwrap(np.arctan2(c[1], c[0]))
    c2 = 4 * np.array([np.cos(1.5 * (tt + 2 * np.pi)), np.sin(1.5 * (tt + 2 * np.pi)) + lam * np.sin(2.5 * (tt + 2 * np.pi)) / 4])
    print(f" lambda={lam}: min|c|={np.min(np.hypot(*c)):.4f}, max|c(tau+2pi)+c(tau)|={np.max(np.abs(c2 + c)):.2e}, "
          f"winding over [0,4pi]={(ang[-1]-ang[0])/(2*np.pi):.6f}")
print(" => core isotopic (lambda: 1 -> 0, strands stay antipodal and |c|>=3 > 1 = label radius) to the (2,3) torus knot")
