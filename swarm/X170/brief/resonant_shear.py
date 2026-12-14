"""X170 brief, first test (b): a resonant angular QS torus with shear.

Straight-field-line coordinates (s, theta, phi) near the torus s = 0, with field-line derivative
B.grad = Bphi(s,theta,phi) * (d_phi + iota(s) d_theta), Bphi > 0, and iota(0) = N/M (resonance M iota - N = 0).
On s = 0 resonant angular QS means F = |B|^2 = F0(M theta - N phi): F is constant on the closed lines.

Claim checked here, exactly in sympy for generic trigonometric data:
  the integral of (d_s G)/Bphi along each closed line of s = 0 (phi over [0, 2 pi M]) equals
  2 pi M^2 iota'(0) F0'(alpha), alpha = M theta_0 the line label, where G = B(F).
Hence iota'(0) != 0 and nonconstant F0 force d_s G != 0 somewhere on the torus: G vanishes to exactly first
order in the label. The single-torus vacuum test of X140 (graph a03ad950: G = O(s^3) forces B = c grad phi) can
never apply to a sheared resonant torus, and conversely G = O(s^2) forces iota'(0) = 0.
Exit 0 if all identities hold, 1 otherwise.
"""
import sys
import sympy as sp

s, th, ph, t0, i1, i2 = sp.symbols('s theta phi theta0 iota1 iota2', real=True)


def check(M, N):
    iota = sp.Rational(N, M) + i1 * s + i2 * s**2
    alpha = M * th - N * ph
    F0 = sp.cos(alpha) + sp.Rational(3, 10) * sp.sin(2 * alpha) + sp.Rational(1, 7) * sp.cos(3 * alpha)
    # generic first and second normal corrections and a generic positive Bphi
    F1 = sp.Rational(2, 5) * sp.cos(th + 2 * ph) - sp.Rational(1, 3) * sp.sin(2 * th - ph) + sp.Rational(1, 4) * sp.cos(alpha)
    F2 = sp.sin(th) * sp.cos(ph)
    Bphi = 2 + sp.Rational(1, 5) * sp.cos(th - ph) + s * sp.sin(3 * th)
    F = F0 + s * F1 + s**2 * F2
    G = Bphi * (sp.diff(F, ph) + iota * sp.diff(F, th))
    ok = True
    # G vanishes on the resonant torus
    G0 = sp.simplify(sp.expand_trig(G.subs(s, 0)))
    ok &= (G0 == 0)
    # first normal derivative, integrated along the closed line theta = theta0 + (N/M) phi, phi in [0, 2 pi M]
    dG = sp.diff(G, s).subs(s, 0) / Bphi.subs(s, 0)
    on_line = sp.expand(sp.expand_trig(dG.subs(th, t0 + sp.Rational(N, M) * ph)))
    integral = sp.simplify(sp.integrate(on_line, (ph, 0, 2 * sp.pi * M)))
    F0p = sp.diff(F0, th).subs(th, t0).subs(ph, 0) / M  # F0'(alpha) at alpha = M theta0
    target = 2 * sp.pi * M**2 * i1 * F0p
    diff = sp.simplify(sp.expand_trig(integral - target))
    ok &= (diff == 0)
    print(f"(M,N)=({M},{N}): G|_(s=0) = {G0};  line integral of d_sG/Bphi = {sp.factor(integral)}")
    print(f"   minus 2 pi M^2 iota'(0) F0'(M theta0) = {diff}   ->  {'OK' if diff == 0 else 'FAIL'}")
    # nonvanishing: at iota1 = 1 the integral is a nonzero function of theta0
    nz = sp.simplify(integral.subs(i1, 1)) != 0
    print(f"   integral not identically zero for iota'(0)=1: {nz}")
    return ok and nz


allok = True
for (M, N) in [(1, 0), (1, 1), (2, 1), (3, 2)]:
    allok &= check(M, N)
print("ALL OK" if allok else "SOME CHECK FAILED")
sys.exit(0 if allok else 1)
