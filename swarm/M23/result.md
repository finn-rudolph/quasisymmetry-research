# M23 result: the near-axis axis conditions as a dynamical system; explicit axes that pass orders 2, 3, 4

15 Nov 2026. Lane ended; all runs ended. Proofs and statements: `theorem.md`; log and reproduction: `NOTES.md`.

**No exact quasisymmetric field, and no nonexistence theorem for all closed axes.** Everything below concerns FORMAL
near-axis (Boozer) expansions in the sense of X28's Theorems A/B (regular axis, kappa > 0, eta nu != 0, prescribed
quasisymmetric B_n; with pressure: X28's phi-independent particular beta branch). "Passes order n" = X28's level-n
conditions hold = P_(n+1) can be completed (physical quasisymmetry through order n). Formal expansions are not fields;
an obstruction to the expansion is an obstruction to a smooth field with a regular axis, a formal solution proves no
existence. Normalisation: arclength (g = 1), eta = 1 (scaling), B0 = 1, psi = r^2/2; nu = helical transform per unit
length.

## 1. What is proved (exact computer algebra over Q, python-flint/sympy, with written arguments)

| # | Statement | Where |
|---|---|---|
| 1 | Quadrupole variables: P = kappa'/kappa - nu sigma, T = tau (- I2) + nu/kappa^2 are the components of the normal Hessian of the potential on the axis; Riccati <=> kappa'' = 2P kappa' - (P^2 - P' + nu^2) kappa + nu^2/kappa^3 - 2 nu T/kappa; in a parallel frame first order is a linear su(1,1) system for the Hasimoto curvature | Lemma 1 |
| 2 | Vacuum second order: Q2 = (8/3) Theta'' + explicit lower order, Theta = (P^2 + T^2)/2 (44 terms) | Thm 2 |
| 3 | Vacuum third order <=> the 7 numbers (kappa, kappa', P, P', P'', T, T') move along an explicit rational vector field (T'' from Q2, P''' from C3) inside ONE explicit polynomial hypersurface Xi-hat = 0 (1698 terms). The top jets of Q2, C3, Q3 enter only through derivatives of Theta (proportional separants) | Thm 3, `runs/xi_polys.txt` |
| 4 | Generic helices are isolated third-order solutions (observability rank 7 at 6 rational helices) | Lemma 4 |
| 5 | Vacuum, zero on-axis quadrupole (P = T = 0: kappa^2 = A + B cos 2 nu s, tau = -nu/kappa^2; Bishop curvature on a centred ellipse): second order holds identically with B2 = (r cos theta)^2/2; third order never, unless helix (Q3 contains nu^2/kappa^2) | Lemma 5 |
| 6 | MHS, same class with current (tau = I2 - nu/kappa^2): third order holds identically for EVERY (nu, A, I2) with explicit constants, e.g. p_psi(0) = nu^2 B^2 I2^2 + 2 nu I2 - A nu^2/2, iota_2 = -nu(2 A I2^2 - 1)/4 | Thm 6 |
| 7 | Same class: fourth order holds iff two explicit polynomials vanish, F4(nu, A, I2) = D4(nu, A, I2) = 0; never at I2 = 0 | Thm 7 |
| 8 | The class is isolated among third-order MHS solutions (linearised tower of nullity 5 = class + gauge at a rational point) | Lemma 9 |

Items 6-7 are verified end to end by an independent exact substitution of the constructed coordinate map into the
five Boozer equations E1-E5 (`g0_direct.py`): E1, E3, E4, E5 vanish identically at their orders and [E2]_(n+1) equals
q times the level-n conditions (n = 2, 3, 4) for random rational constants; with the constants of item 6 at a rational
point, [E2]_k = 0 exactly for k <= 4. Item 5 has an independent 40/50-digit check (`g0_check.py`, `g0_verify.py`).
The engines reproduce X28's helical vacuum control and circular pressure control exactly.

## 2. Numerical statements (CLAIMS)

* Closed non-planar members of the class exist (closure 1e-13 in the Bishop-frame ODE): isolated curves for I2 = 0
  (q = 3, 4, 5 field periods found), one-parameter families for I2 != 0; they have iota_0 - N = q/2. Data of three
  3-period examples with all constants: `runs/closed_examples.json`. Hence: **explicit closed non-planar axes pass
  second order in vacuum (constant B20 exactly) and third order in MHS**; in the family the on-axis pressure gradient
  changes sign, so there is also a force-free member.
* On the fourth-order locus F4 = D4 = 0 (real curves for A >= 1.15 and a component near A = 1.02) the two symmetry axes
  of the curve meet only at isolated points, where the rotation angle is not a rational multiple of pi with small
  denominator (0.28582 pi, 0.65573 pi): no closed fourth-order axis in the class was found.
* Fifth order fails at every sampled point of the fourth-order locus (50 digits; the affine system for the 8 new
  constants is inconsistent, least-squares residual >= 0.0107).
* So within the class: closed axes pass exactly order 3, open arcs order 4, nothing order 5.

## 3. Answers to the brief

1. *The conditions as a statement about curves.* Done in vacuum through third order (items 1-3): an explicit
   ODE system; the axis is determined by 7 numbers and the prescribed constants (equivalently, by the functions
   B(psi, chi), iota(psi) to that order). The helical control is a fixed point. With pressure the same engine exists
   (`engine_p.py`), the reduction to a flow was only carried out on the class P = T = 0.
2. *Global argument.* None found. The periodic weight M = a^2 E^2 (E the positive Floquet solution of the Hill
   equation E'' + [nu^2 - tau^2 + T^2] E = 0) gives (M c1)' = -(n-1) nu M c0 and no sign; no Lyapunov function of the
   reduced flow was found. For MHS no such argument can exist at third order: closed axes pass (item 6 with closure).
   For vacuum third order on general closed axes the question is open; it is now the question whether the invariant
   set of an explicit 7-dimensional flow inside {Xi-hat = 0} contains a periodic orbit (other than nothing: helices
   are not closed). The class P = T = 0 is excluded exactly (item 5), a neighbourhood of generic helices too (item 4).
   Counting (15-dimensional extended space, one condition per derivative order) puts a complete local decision at
   Taylor order 15-20 of the axis, out of reach of the exact tools here; a float64 search was inconclusive by
   construction (numerical rank 12 < 15).
3. *Pressure.* Third order is not an obstruction on closed axes; on the explicit class the first obstruction for closed
   axes is fourth order, for open arcs fifth order. This agrees with X30 (nearly circular, fourth order): the nearly
   circular members of the class have 2 nu-bar integer, outside X30's non-resonant hypothesis, and F4 = 5 != 0 at the
   mode-2 circle point (nu, A, I2) = (1, 1, 1).
4. *Secondary (flux-torus identity).* Not pursued beyond one remark: for vacuum fields
   |B|^2 Laplace(ln|B|) = 2 |sigma|^2 - (d_parallel |B|)^2/2 = -2 det(Hess_perp Phi) (sigma = shear of the field-line
   congruence), which is the three-dimensional Stein-Weiss identity; on the axis it reads Laplace ln B = |G|^2, so
   G = 0 is "ln B harmonic on the axis". No integral consequence was derived.

## 4. Open, in order of promise

* Other components of the third-order MHS solution set. The class P = T = 0 itself is isolated: the linearised
  third-order system about a member has only the tangent to the class and the gauge as solutions (Lemma 9, exact
  ranks at one rational point, hence generically), so fourth order and closure cannot both be met by a small
  deformation of the class.
* An exact elimination for the fifth order on the locus F4 = D4 = 0 (82 affine equations with coefficients in
  Q(nu, A, I2); the models are produced by `g0_level5.py`), and exact (interval) closure of the listed curves.
* Vacuum third order on general axes: the tower xi_k = X^k(Xi-hat) (item 3); stellarator-symmetric points reduce the
  state to (kappa, P', T) with 6 constants.
* Resonant homogeneous beta modes (closed members have 2 nu-bar integer) were not used; with iota_2 = 0, i.e.
  2 A I2^2 = 1, they survive one more order.
* Cross-check suggested to the orchestrator: P2/X8's P4 residual on `runs/closed_examples.json` should vanish to
  truncation error.
