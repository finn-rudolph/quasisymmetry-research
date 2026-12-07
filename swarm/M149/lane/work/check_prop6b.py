"""Float sanity check of Proposition 6b (i),(ii): for an arbitrary curve a(s) in the upper half-plane (omega = 1,
hF < 0), q := (a' - V(a))/(4 i Im a), tau := Im a - 2 Im q; the co-rotating curve at(s) = R_{-s}(a(s)) has
hyperbolic speed 4|q| and geodesic curvature k with 4|q| k = (arg q)' + 2 tau.      python3 work/check_prop6b.py"""
import numpy as np
hF = -1.3; mu = np.sqrt(-hF)
a = lambda s: (0.3 + 0.5 * np.sin(1.1 * s) + 0.2 * np.cos(2.3 * s)) + 1j * (1.4 + 0.6 * np.cos(0.7 * s + 0.4))
R = lambda s, z: mu * (z * np.cos(mu * s) - mu * np.sin(mu * s)) / (mu * np.cos(mu * s) + z * np.sin(mu * s))   # flow of V = hF - z^2
d = lambda f, s, h=1e-4: (f(s + h) - f(s - h)) / (2 * h)
d2 = lambda f, s, h=1e-4: (f(s + h) - 2 * f(s) + f(s - h)) / h**2
q = lambda s: (d(a, s) - (hF - a(s)**2)) / (4j * a(s).imag)
at = lambda s: R(-s, a(s))
for s0 in (0.3, 1.7, 4.2):
    z, z1, z2 = at(s0), d(at, s0), d2(at, s0)
    speed = abs(z1) / z.imag
    kg = (z.imag * (z1.real * z2.imag - z1.imag * z2.real) / abs(z1)**3 + z1.real / abs(z1))      # y*kappa_e + cos(theta)
    th1 = d(lambda s: np.angle(q(s)), s0)
    tau = a(s0).imag - 2 * q(s0).imag
    print(f"s={s0}: speed {speed:.6f} vs 4|q| {4 * abs(q(s0)):.6f};  4|q| k = {speed * kg:.5f} vs theta' + 2 tau = {th1 + 2 * tau:.5f}")
