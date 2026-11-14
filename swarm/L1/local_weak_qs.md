# Local weak QS = same |B| profile on every line of a surface, up to a time shift (L1)

**Statement.** Let B be divergence-free, B != 0, with a flux function psi (B.grad psi = 0, d psi != 0) on an open
set, and use Clebsch-time coordinates (psi, alpha, t): B = grad psi x grad alpha, B = d/dt (t = time along the
lines from a transversal section). Then there is u with B x u = grad psi, div u = 0, u.grad|B| = 0 (weak QS)
iff

    |B| = f(psi, t + K(psi, alpha))   for some functions f, K,                                   (*)

and then u = -d_alpha + K_alpha d_t.  Every line of a surface carries the same |B|(t) profile, shifted by K.

**Proof.** B = grad psi x grad alpha and B.grad t = 1 give Jacobian 1/(B.grad t) = 1, so div w = d_a w^a.
u.grad psi = 0 (from B x u = grad psi), so u = u^alpha e_alpha + u^t e_t. With Jacobian 1, e_alpha x e_t = grad psi,
hence B x u = e_t x u^alpha e_alpha = -u^alpha grad psi, so u^alpha = -1. div B = 0, div u = 0 and
curl(B x u) = 0 give [u, B] = 0, i.e. d_t u^alpha = d_t u^t = 0: u^t = k(psi, alpha). Then div u = d_t k = 0
holds, and u.grad|B| = -d_alpha|B| + k d_t|B| = 0 says |B| is constant on the characteristics
t + K(psi, alpha) = const with K_alpha = k: this is (*). Conversely (*) and u = -d_alpha + K_alpha d_t satisfy
all three conditions. QED.

**Global consequence and what it means for the surface-free test.** Boozer QS is (*) with K linear in the field-line
label (K = -alpha/iota for QA in Boozer time). On a torus with irrational iota a field line returns to its own
surface shifted in alpha by 2 pi iota; single-valuedness of |B| then forces K - (linear part) to be invariant
under an irrational rotation, hence constant: on irrational tori local weak QS is Boozer QS. But the defect is
measured by a small divisor: a breaking mode (m, n) of |B| costs, to a local test, only in proportion to its
frequency along the lines, omega = m iota - n NFP. The surface-free test nu is local, so it is nearly blind to
near-resonant breaking.

**Numerical confirmation** (precise QA, `opt2.py`, `fl_spectrum.py`, `nu_compare.py`): minimising rms nu in
rho <= .5 lowers nu 10-30x (all normalisations: pointwise rms, median, shell-normalised), but the Boozer breaking
measured on traced lines moves from the high-frequency modes (0,2) omega=-4, (0,1) -2, (1,1) -1.58 into the
near-resonant (4,1) omega=-0.33 and (3,1) -0.75: max breaking at rho .5 grows from 2.8e-5 to 2.3e-4 while nu there
falls from 1.7e-2 to 1.7e-3. So a small nu does not certify small Boozer breaking, and a nu floor is not a QS floor.
