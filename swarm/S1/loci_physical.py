"""S1: the named special loci of (AX) in near-axis variables (exact, sympy).

Dictionary (swarm/S1/dictionary_check.py): kappa = k0 = 1, tau = g/2 - h (axis torsion), v = g - 4h + 4s,
mu^2 = g v / 4 (mu = 2 pi (iota - N) / L_axis in curvature units), A^2 = g / v (elongation a_n/a_b squared),
s = -sigma'_l / (2 A) (ellipse rotation rate at the crossing, LS19 sigma equation; sign convention of the script).
On s = 0: h = mu sinh(eta), tau = mu cosh(eta), A = e^eta (tanh eta = h / tau), mu^2 = tau^2 - h^2.
Prints each locus in (tau, h, s), and on the plane s = 0 its value of A^2 and of mu^2/h^2 where it is a line g = c h.
Run: .venv/bin/python swarm/S1/loci_physical.py
"""
import sympy as sp

h, g, s, tau = sp.symbols('h g s tau')
v = g - 4*h + 4*s
loci = {
    'g = 0 (W = 0)': g,
    'v = 0 (flux Hessian degenerate)': v,
    'h = 0': h,
    'h = s (U10)': h - s,
    'g = 2h': g - 2*h,
    'g = 4h (M78 corner)': g - 4*h,
    'g = -4h (M75 r + 4 = 0)': g + 4*h,
    '16h + g = 0 (Lemma F R1, (ii-b) line)': 16*h + g,
    '8h + g = 0 ((ii-a) guard)': 8*h + g,
    'g + 6h = 0 (ratio -6)': g + 6*h,
    'g = 8h (ratio 8)': g - 8*h,
    '4h + 5g = 0 (M31 drop plane)': 4*h + 5*g,
    '5g = 12h (M68 escape plane)': 5*g - 12*h,
    '5g = 12s (M68 escape plane)': 5*g - 12*s,
    '2h + s = 0 (M31 drop plane)': 2*h + s,
    '5h + 4s = 0 (X39 transfer plane)': 5*h + 4*s,
    'h + 2s = 0 (guard)': h + 2*s,
    '18g^2 - 30gh + 16h^2 = 1 (U24 conic)': 18*g**2 - 30*g*h + 16*h**2 - 1,
    '48gs = (g - 8h)(g + 14h) (U13/U18 cone)': 48*g*s - (g - 8*h)*(g + 14*h),
    'U22: 1 + h^2 - 2hg + g^2/2': 1 + h**2 - 2*h*g + g**2/2,
}
mu, A = sp.symbols('mu A', positive=True)
for name, f in loci.items():
    in_tau = sp.factor(sp.expand(f.subs(g, 2*tau + 2*h)))
    line = ''
    f0 = sp.expand(f.subs(s, 0))
    # on s = 0 parametrise by (mu, A): g = 2 mu A, h = mu (A^2 - 1) / (2 A)
    f0m = sp.factor(sp.together(f0.subs({g: 2*mu*A, h: mu*(A**2 - 1)/(2*A)})))
    if sp.Poly(f0, g, h).is_homogeneous and sp.Poly(f0, g, h).total_degree() == 1 and f0 != 0:
        c = sp.solve(f0.subs(g, sp.Symbol('c')*h), sp.Symbol('c'))
        if c:
            cval = c[0]
            A2 = sp.simplify(cval / (cval - 4)) if cval != 4 else sp.oo
            tau_h = sp.simplify(cval/2 - 1)
            line = ' | on s = 0: g/h = %s, tau/h = %s, A^2 = %s, mu^2/h^2 = %s, elliptic: %s' % (
                cval, tau_h, A2, sp.simplify(tau_h**2 - 1), bool(sp.simplify(tau_h**2 - 1) > 0))
        elif f0.free_symbols == {h}:
            line = ' | on s = 0: A^2 = 1 (circle), tau = +-mu'
    print('%-44s (tau,h,s): %s' % (name, in_tau))
    print('%-44s on s = 0 in (mu, A): %s%s' % ('', f0m, line))

# The first-order involution iota_1 (M23 Lemma 1 (iii): K <-> M, Gamma -> -Gamma). In M23's units (etabar = 1):
# kappa -> 1/kappa, A -> 1/A, T -> -T, nu fixed. In the (AX) normal form (kappa = 1): h -> -h/A, mu -> mu/A, A -> 1/A.
hh, mm, AA = sp.symbols('h mu A', positive=True)
def hgs(h_, mu_, A_):
    g_ = 2 * mu_ * A_
    s_ = h_ + mu_ / 2 * (1 / A_ - A_)
    return h_, g_, s_
h0_, g0_, s0_ = hgs(hh, mm, AA)
h1_, g1_, s1_ = hgs(-hh / AA, mm / AA, 1 / AA)
v0_ = g0_ - 4 * h0_ + 4 * s0_
print('iota_1 check: (h1, g1, s1) - (1/A)(-h, v, -s) =',
      [sp.simplify(a - b) for a, b in zip((h1_, g1_, s1_), (-h0_ / AA, v0_ / AA, -s0_ / AA))])
