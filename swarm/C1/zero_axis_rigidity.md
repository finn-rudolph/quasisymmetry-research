# Zero-field axis with closed poloidal field lines: quasisymmetry forces axisymmetry

Agent C1. Method: near-axis expansion in field-line coordinates with the quasisymmetry gauge built in.
Complements `swarm/C2/proof_axis_rigidity.md` (strain argument, needs `C(p)`, `D(p)`): the result here
also covers the weakest form of quasisymmetry, in which `C` and `D` are constant only along field lines.

## 0. Three forms of quasisymmetry when all field lines are closed

Setting: `J x B = grad p`, `div B = 0`, nested tori `p = const`, all field lines closed, and the symmetry
direction transverse to `B` (the resonant case `u || B` is isodynamic: item 1 of `NOTES.md`, and C3).

Closed-line coordinates `X(rho,theta,zeta)`: `theta` = 2 pi-periodic angle along the lines proportional
to the field-line time, `zeta` labels the lines on a surface, `B = lam X_theta`, `p = p(rho)`,
`E = |X_theta|^2`, `g_ij = X_i.X_j`, `Jac = det(X_rho, X_theta, X_zeta)`. Then

    div B = 0            <=>  d_theta(lam Jac) = 0
    (J x B)_zeta = 0     <=>  d_zeta(lam E) = d_theta(lam g_{theta zeta})
    (J x B)_rho = p'     <=>  -lam [d_rho(lam E) - d_theta(lam g_{rho theta})] = p'

and the theta-averages give `I(rho) := lam oint E dtheta = oint B.dl` and `lam = -2 pi p'/I'`, so
`lam = lam(rho)` (the period `T = 2 pi/lam = -dI/dp` is a flux function).

* (W) symmetry field (`u.grad B = 0`, `B x u = grad p`, `div u = 0`) <=> triple product
  `(grad p x grad B).grad(B.grad B) = 0` <=> all loops on a flux surface carry the same profile of `B`
  along the loop up to a shift: `E = E(rho, theta + H(rho,zeta))`.
  Proof sketch: with `theta -> theta + H` one has `E = E(rho,theta)`; then `u := p'/(lam Jac) d_zeta`
  satisfies the three conditions identically (`B x u = lam mu Jac grad rho`, `div u = Jac^{-1} d_zeta(Jac mu)`).
  Conversely `u` is tangent to the surfaces and to the level sets of `B`. `C := u.B` satisfies only
  `B.grad C = 0`, so `C = C(rho,zeta)`; likewise `J = -u - D B` with `D = D(rho,zeta)`.
* (B) Boozer form `B(psi, M theta_B - N phi_B)` <=> (W) and `C = C(rho)` (two-term form). The Boozer angles
  are unique here: `phi_B = f(rho,zeta)` with `f_zeta = lam Jac/chi'`, and the covariant form
  `B_zeta = I d_zeta theta_B + G f_zeta` then forces `g_{theta zeta}/Jac` to be a flux function.
* (S) one-system form <=> (B) and `D = D(rho)`.

On ergodic surfaces the three coincide. With closed lines they are different:
`sk_weak_qs.py` verifies symbolically that the Salat-Kaiser straight equilibria with constant eccentricity
and arbitrary twist `alpha(z)` satisfy (W) exactly with `C = -2 alpha'(z)(p0 - p)`, `D = 2 alpha'(z)`.
They have no continuous Euclidean symmetry unless `alpha'' = 0`, and `|B|` varies on the surfaces; the
domain is a periodic cylinder. More generally `B = R_{alpha(z)} B0(R_{-alpha(z)} x_perp)` is an exact
(W)-quasisymmetric equilibrium for every planar steady Euler flow `B0` with a homogeneous stream function
`r^{m+1} h(theta)` (its total pressure is radial because `x x B0 = -(m+1) psi` is constant on streamlines).

## 1. Statement

Let `(B,p)` be a real-analytic equilibrium near a closed curve `Gamma` with `B = 0` on `Gamma`, nested
pressure tori around `Gamma`, `p` with a nondegenerate transversal maximum on `Gamma`, all field lines
closed poloidal loops, and quasisymmetric in the sense (W). Assume the curvature of `Gamma` is not
identically zero. Then `Gamma` is a round circle and `(B,p)` is axisymmetric.

Evidence level. Orders 2 and 3: symbolic for all eccentricities (`run3.py`). Order 4: symbolic in the
eccentricity `a = A1/A2` (`run4sym.py`, output `run4sym.txt`), with the two values `a^2 = 5, 1/5` where
that script's elimination degenerates done separately (`run4_r5.py`, `run4_r5.txt`) and the circle `a = 1`
in `run_circ.py`. Kernel lemma (Section 4): by hand. The existence of closed-line coordinates as a formal
power series is the Poincare-Dulac normal form of a vector field with linear part (0, +-i omega) along a
curve of zeros (quoted, not re-proved); the conclusion "the Taylor jet of (B,p) along the axis is
axisymmetric" needs nothing more, and analyticity then gives axisymmetry. For (B) and (S) the conclusion
already follows at order 2 (Section 5) and is proved independently by C2.

Finite smoothness. The conditions of order n use only the jet of order n+1 of `B` on the axis. So for a
`C^6` solution the axis is already a round circle with the ellipse fixed in its frame, and for a smooth
solution every jet on the axis is axisymmetric: a non-symmetric smooth solution could differ from an
axisymmetric one only by terms that are flat on the axis. Not excluded here (see Section 6).

## 2. Expansion

Coordinates as in Section 0 with `rho = r`, `p = p_a - r^2`, `1/lam^2 = Lam(r^2)`, `X` analytic in
`(r cos theta, r sin theta)` and in `zeta`, `zeta` = arclength on the axis, gauge (W): `E = E(r,theta)`:

    X = r0(zeta) + sum_{n>=1} r^n X_n(theta,zeta),   X_n = trigonometric polynomial of degree n, parity n.

    Q1: d_zeta E = 0            Q2: d_theta g_{theta zeta} = 0          Q3: d_theta Jac = 0
    Q4: Lam (d_theta g_{r theta} - d_r E) + (Lam_r/2) E + 2 r Lam^2 = 0

Remaining gauge: `zeta -> zeta + r^2 f(zeta) + ...` (fixed by: theta-mean of `X_n.t` vanishes) and
`theta -> theta + g(r^2)`.

Order 1. `X_1 = a cos theta + b sin theta`. Q2: `a, b` normal to the axis (this is `J0 || t`; GLT's `tau`
vanishes). Q1: `|a|, |b|, a.b` constant; with `g(0)` one takes `a.b = 0`. Q4: `|a|^2 + |b|^2 = 2 Lam(0)`.
So `X_1 = A1 cos theta n1 + A2 sin theta n2` with constants `A1, A2` and a frame `(n1,n2,t)` rotating with
the ellipse: `n1' = w n2 - k1 t`, `n2' = -w n1 - k2 t`, `t' = k1 n1 + k2 n2`. Free data: `k1, k2, w` as
functions of `zeta` (shape of the axis and twist of the ellipse).

Order n >= 2. `X_n` enters Q1 at `r^{n+1}`, Q2-Q4 at `r^n`, linearly and without `zeta`-derivatives:
`A_n X_n = S_n`, with `A_n` a constant matrix depending only on `A1/A2`, and `S_n` built from lower orders,
their `zeta`-derivatives, and constants (the Fourier coefficients of `E_{n+1}(theta)`, and `Lam`).
The bookkeeping is checked independently in `check_series.py` (exact residual orders of a truncated
solution).

## 3. Results of the computer algebra (`nae.py`)

* Order 2 (all `A1, A2`): 8 unknowns, 10 equations, rank 8. The two solvability conditions are
  `(5 A2^2 - A1^2) E3c1 + (A2^2 - A1^2) E3c3 + 2 A1^3 A2^2 k1(zeta) = 0` and the analogue for `k2`.
  Hence `k1, k2` are constants: constant curvature, and the ellipse is locked to the Frenet frame
  (`w` = torsion). `X_2` is constant in the frame and has no tangential part.
* Order 3 (all `A1, A2`): 12 unknowns, 14 equations, rank 12; two conditions among constants only.
  The torsion `w(zeta)` is still free; `X_3` is constant in the frame except for a tangential part
  proportional to `w(zeta)`.
* Order 4 (all `a = A1/A2 != 1`, `A2 = 1`): 14 unknowns, 18 equations, rank 14; four conditions
  `a_i w^2 + b_i w' = c_i` with free constants `c_i` and

      a_3 = -E3c3 + K1 a (a^2-1),      b_4 = -E3c3 (a^2+3) + K1 a^3 (a^2-1),
      a_4 = -E3s3 + K2 (a^2-1),        b_3 =  E3s3 (3a^2+1) - K2 (a^2-1),

  (and `a_1, a_2, b_1, b_2` in `NOTES.md`). `a_3 = b_4 = 0` gives `3 K1 a (a^2-1) = 0`, `a_4 = b_3 = 0` gives
  `3 a^2 K2 (a^2-1) = 0`. So unless the axis is straight some `(a_i, b_i) != 0`. On a closed axis `w` is
  periodic, and a periodic solution of an autonomous first-order equation (or of `w^2 = const`) is constant.
  So the torsion is constant, and a closed curve of constant curvature and torsion is a circle.
  (`a^2 = 5`: `run4_r5.txt`, coefficient matrix of rank 4, same conclusion.)
* Circular cross-section `A1 = A2`: order 2 gives `E3c1 = -k1/2`, `E3s1 = -k2/2`, again `k1, k2` constant;
  order 4 (frame chosen with `k2 = 0`) contains `12 k1 w^2 = const`, so `w` is constant.

## 4. Kernel lemma (all orders, by hand)

Write `X_1 = (a cos, sin)` (scaling), `P` = in-plane part of `X_n`, `n >= 2`. The homogeneous equations are

    X_1' . P' = 0,     n det(P, X_1') + det(X_1, P') = c2,     n P.X_1' + X_1.P' = c1,

(`'` = `d/d theta`; `c1, c2` are the unconstrained theta-means of `g_{r theta}` and `Jac`), and `X_n.t = 0`
from Q2 and the gauge. The first gives `P' = h (cos, a sin)` with a trigonometric polynomial `h`, because
`cos` and `sin` are coprime. Solving the other two for `P`:

    P = (h/n)(sin, -a cos) + (c1 (-a sin, cos) + c2 (cos, a sin)) / (n Delta),   Delta = a^2 sin^2 + cos^2.

If `a != 1`, `Delta` has no real zeros but is not a unit, so `P` is a polynomial only if `c1 = c2 = 0`;
then `P' = h (cos, a sin)` reads `h' (sin, -a cos) = (n-1) h (cos, a sin)`, so `h = 0`.
Hence `ker A_n = 0` for all `n >= 2` and all `a != 1`: there are no resonant eccentricities.
If `a = 1` the kernel is spanned by `X_1'` for odd `n`: the shift `theta -> theta + r^{n-1} g(zeta)`. It is not
a symmetry of the gauge Q1 once `E` depends on `theta`, which it does at order `r^3`
(`E3c1 = -k1/2`), so `g` is forced to be constant two orders later (seen at order 4: `-48 k1 g = const`).

Consequence. Once `k1, k2, w` are constants, `S_n` is independent of `zeta` by induction, so every `X_n` is
constant in the frame: `X(r,theta,zeta) = g_zeta X(r,theta,0)` with `g_zeta` the one-parameter group of screw
motions generated by the frame. A closed axis has `w = 0`: rotations. So the formal solution, and by
analyticity the solution, is axisymmetric.

## 5. Stronger forms need only order 2

In (B), `g_{theta zeta}/Jac` is a flux function. At leading order its theta-mean is proportional to
`w(zeta) A1 A2`, so the torsion is constant already at order 2. The same holds when the lines are not
closed (`B = lam(r)(X_theta + nu(r) X_zeta)`, `nu = O(r^2)` because `B.t = O(r^2)` on a nondegenerate
zero-field axis): the in-plane equations at order 2 do not contain `nu`, and `B.X_zeta = G(r)` gives
`w A1 A2 + nu_2 = const`. This reproduces C2's lemma by a different method (not re-run in code).

## 6. What is not covered, and partial results there

* Smooth but not analytic: only the jets on the axis are controlled (they are axisymmetric).
* The cylinder examples cannot be bent into a torus with a nondegenerate zero-field axis: their freedom is
  the twist `w(zeta)`, and order 4 ties `w' ` and `w^2` to the curvature as soon as the curvature is not zero.
  The obstruction is local and needs only six derivatives. (There is also no second mechanism of the same
  kind: the stack works because the total pressure `p + B^2/2` is invariant under a two-dimensional group of
  motions, rotations about and translations along the axis; no other two-dimensional subgroup of the
  Euclidean group has closed orbits around a curve.)
* Axes on which `B` vanishes to order `m >= 2` (by hand, `NOTES.md` item 7): for a smooth field `m` is odd and
  the leading cross-section is a circle, `B = c r^{m-1} t x x_perp + O(r^{m+1})` (the leading stream function
  is a homogeneous polynomial with `Laplace psi = c psi^{(m-1)/(m+1)}`, hence `psi = Q^{(m+1)/2}` with `Q`
  quadratic, and then `|grad Q|^2` proportional to `Q`). At first order in the curvature the local toroidal
  Grad-Shafranov equation gives `B^2 = c^2 r0^{2m} (1 + kappa r0 cos(theta)/(m+1))` on a flux surface, so
  (W) forces constant curvature and locks the gauge to the Frenet frame; in (B)/(S) the mean of
  `g_{theta zeta}` then forces constant torsion. So the axis is again a round circle. Higher orders
  (axisymmetry of all jets) were not done; the closed-line coordinates are not power series in `y` there.
* A straight axis (`k = 0`): the Salat-Kaiser family of Section 0, not a torus.
* Closed-line (W) or (B) configurations without a zero-field axis (toroidal shell; closed toroidal lines
  around a regular axis): C3 is looking at these.
