# Constant quadrupole on a closed axis: no additional family

Evidence: written proof, with an exact rational-polynomial audit of the only
second-order formula used (`pressure_constant_quadrupole.py`). The statement is
about the formal near-axis system, not convergent magnetic fields.

Use M23/X28's arclength normalization, eta = 1, nu != 0, curvature kappa > 0,
and the phi-independent particular beta branch with arbitrary real profile
constants. Define

    P = kappa'/kappa - nu sigma,
    T = tau - I2 + nu/kappa^2.

**Proposition.** Suppose kappa, sigma, and tau are smooth periodic functions,
the first-order Riccati equation and second-order condition Q2 = 0 hold, and
P and T are constant. Then either kappa and tau are constant, or P = T = 0.
Consequently this ansatz yields no new non-planar closed-axis family outside
M23's zero-quadrupole class. A closed curve in the constant-curvature case has
tau = 0 and is a circle (possibly multiply traversed).

**Proof.** Write k = kappa, p = P, t = T. The Riccati equation is equivalent to

    k'' = 2p k' - (p^2 + nu^2) k + nu^2/k^3 - 2nu t/k.

The mechanical energy

    H = (k')^2/2 + (p^2+nu^2) k^2/2 + nu^2/(2k^2) + 2nu t log k

satisfies H' = 2p (k')^2. Its period integral vanishes. Thus p != 0 forces
k' = 0, and tau = t + I2 - nu/k^2 is constant. It remains to take p = 0
and nonconstant periodic k. Assume t != 0, seeking a contradiction.

The exact second-order condition specialized to p = 0, T = t constant is

    Q2 = a (k')^2 - b11 (4t/k + 2nu k) k'
            + c[-4]/k^4 + c[-2]/k^2 + c[0] + c[2] k^2,

where a = (-4b20+2b02-pp+2)/3,

    c[-4] = 8nu^2 t^2/3,
    c[-2] = -4nu t^3 -(8/3)nu I2 t^2 +(4/3)nu I2^2 t
               -(4/3)nu^2 b20 +(2/3)nu^2 b02 -(1/3)nu^2 pp +(2/3)nu^2,
    c[0] = (2/3)nu^2 t^2 +(16/3)nu t b20 -(8/3)nu t b02
               +(4/3)nu t pp -4nu t -(2/3)nu^2 I2^2 +(4/3)nu I2 -(2/3)pp,
    c[2] = (nu^2/3)(2b20-4b02-pp-1).

Here pp = p_psi(0), and b20,b11,b02 denote the coefficients of
B2 = b20 cos^2(theta)+b11 cos(theta)sin(theta)+b02 sin^2(theta).
The exact engine audit reconstructs Q2 from X28's recurrence and checks this
display as a rational-polynomial identity.

The energy now reads

    (k')^2 = C - nu^2 k^2 - nu^2/k^2 - 4nu t log k.

For every interior regular curvature value in the range of a nonconstant
periodic solution, that value is crossed with both velocity signs, of equal
magnitude by the energy identity. Subtracting Q2 at these crossings gives
b11(4t/k+2nu k) = 0 on an interval. Since nu != 0, this implies b11 = 0.
Substituting the energy into Q2 leaves a linear combination of

    log k, k^-4, k^-2, 1, k^2

vanishing on an open interval. These functions are linearly independent:
set x = k^2, differentiate once, and multiply by x^3; the result is a
polynomial whose four distinct powers force all nonconstant coefficients
to vanish, followed by the constant one. The log coefficient is -4a nu t,
so a = 0. The k^-4 coefficient is then c[-4] = 8nu^2 t^2/3 != 0, a
contradiction. Thus t = 0, proving the stated dichotomy.

A curve with constant k > 0 and constant tau is a circular helix. If
tau != 0 the fixed vector tau*tangent + k*binormal has constant positive
dot product tau^2 with tangent after multiplication by tau; equivalently
the helix has nonzero axial advance. Such a curve cannot close. If tau = 0
it is a circle. QED.

## Scaling note

M23's normalization sentence `x -> x/eta` has its spatial scale reversed.
With eta_old > 0, the normalization consistent with all the following
formulas is x_new = eta_old*x_old, s_new = eta_old*s_old,
r_new = eta_old*r_old. Then kappa_new = kappa_old/eta_old,
tau_new = tau_old/eta_old, nu_new = nu_old/eta_old, and eta_new = 1.
This corrects that sentence only; it does not alter the eta = 1 calculations.
