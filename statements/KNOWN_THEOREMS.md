# Known results and open questions on exact quasisymmetric equilibria

State of 11 December 2026, after round 20. What is marked proved or exact below is known: use it and cite it, do not
re-prove it. The main open questions are in Section 6. Ids in brackets are for the referee; you need not use them.

**Evidence.** *proved*: a written proof; *exact*: an exact computation (over Q, or a certificate). Then a referee's
grade: *ACCEPTED* (checked in full) or *in outline* (argument checked, routine parts not written); no grade means
unrefereed. *CLAIM*: not checked independently (includes computer algebra modulo primes and results on parameter
slices). *numerical*, *heuristic*. "Given X": the implication is proved; X is open.

## Conventions

- F = |B|^2, G = B.grad F, H = B.grad G, W = det(grad F, grad G, B), T = det(grad F, grad G, grad H); U = {dF ^ dG != 0,
  G != 0}; S_u = (grad u + grad u^T)/2 is the strain of u.
- QS is the Boozer form. (W), weak QS: some u != 0 with B x u = grad psi, div u = 0, u.grad|B| = 0; weaker than QS only
  on surfaces on which all field lines close.
- Vacuum: B = grad chi, chi harmonic. A normalised witness is u with div u = 0, [u, B] = 0, u.B = 1; then locally B x u
  = grad psi and u.grad|B| = 0, and u = (grad F x grad G)/W where W != 0. A (W) field u gives one, u/(u.B), if u.B is
  constant on flux surfaces (automatic if surfaces with dense lines are dense); u.B != 0 is automatic near an elliptic
  axis (proved, ACCEPTED, within [0aaac2d6]).
- Symmetric solutions have u = a(psi) K, K a Euclidean Killing field (rotation, translation, screw motion), with a
  constant for a normalised witness; "u is Killing" means this form [190c9e49]. With pressure and B x u = grad p, u
  itself is Killing only if a is constant.
- A magnetic axis is a closed field line Gamma, B != 0 on it, with nested flux tori around it; it is elliptic if the
  Hessian of psi on the normal planes of Gamma is definite. Stellarator symmetry: a rotation sigma by pi about a line l
  with d sigma B(x) = -B(sigma x), p o sigma = p; a symmetric axis crosses l twice.
- A jet is a Taylor polynomial at a point. Stage L: the QS equations at a point truncated at order L, a polynomial
  system in the jet's coefficients and a few normal-form parameters.

## 1. What exists

- Exact non-symmetric toroidal equilibria (Landreman; Issan et al.; vacuum: López, Sengupta et al.) (published)
  [8c2d990e]. None tested is QS: López's field, Landreman's iota = 2 family and its asymmetric extension, and the
  field-period families of Issan et al. are not even (W); Landreman's sheared family, the complex-phase family of Issan
  et al. and Sengupta et al.'s fields have |B| varying along the axis, which QS excludes (Sec. 2), and the first two
  have no (W) generator C^1 up to the axis (proved and exact, ACCEPTED, for these families) [2e5d241d, 796115d9].
  Gómez-Serrano, Liehr and Taylor: the straight seed is (W) with a non-Killing generator, QS only if its twist is
  uniform (exact, ACCEPTED); the bent branch is not QS for large N (in outline) [2e5d241d].
- Non-Killing u locally. Without force balance: fields with a non-Killing u, div u = 0, [u, B] = 0, S_u B = 0 and |B|
  varying on the surfaces (proved, ACCEPTED) [20072a76]. In vacuum and with pressure: exact analytic QS germs with
  non-Killing u and translation-invariant B, all in dF ^ dG = 0 (exact, ACCEPTED) [93d5fe31]. So a proof must use force
  balance and exclude the rank-one set.
- Other metrics. In R^{2,1} (or complex-valued on a real tube) a Killing pair has an elliptic closed axis [1120cdc4].
  For every closed curve and elliptic near-axis data on it (Sec. 3), a positive-definite curved metric on a tube,
  matching the curve along its core, carries a non-Killing normalised QS harmonic field with Ric(B, B) = 0 [3ce08a68].
  Both proved, ACCEPTED: a proof near an axis must use that the metric is Euclidean, beyond the scalar Bochner identity.
- Truncations have spurious solutions: non-symmetric stage-10 vacuum jets arbitrarily close to symmetric ones,
  non-symmetric only in their top orders (exact, ACCEPTED) [226f63e0]; a real, elliptic, stellarator-symmetric,
  non-Killing solution of the near-axis levels <= 4 (Sec. 3) that fails level 5 (exact, ACCEPTED) [42a45e8c].

## 2. Unconditional nonexistence and rigidity

- Degenerate branches. (a) QS with grad p != 0 and |B| constant along closed lines is isodynamic; none exists around a
  regular axis (proved, unrefereed) [bde114cd]. (b) A vacuum field with B.grad|B| = 0 on a connected open set is
  symmetric [edee85c6]; so is an analytic equilibrium with B.grad|B| = 0 and closed curved lines [c8f41894]. (c) A
  non-degenerate elliptic zero-field axis (|B| not constant on the surfaces) is a round circle, and the field is
  axisymmetric if analytic [fc1ac294]. (d) J.B = 0 is impossible with nested regular pressure tori around a closed curve
  with B != 0; no QS assumed [de2cb6c8]. (b)-(d) proved, ACCEPTED.
- The axis. Nested regular tori {s = c} collapsing to a closed curve with B != 0 (vacuum or MHS) and the two-term
  condition (B x grad s).grad|B|^2 = C(s) B.grad|B|^2 with any function C give |B| constant on the axis (proved,
  ACCEPTED) [950a3d5f]. In vacuum, or in MHS with grad p = 0 on the axis, a C^1 field u near the axis, nonzero and
  tangent on it, with u.grad|B| = 0 makes |B| constant on the axis and its curvature nowhere zero; so kappa > 0, assumed
  by the near-axis expansions, holds for every QS field with a closed elliptic axis. At a nondegenerate elliptic
  pressure axis a C^1 (W) generator is cB on the axis, c constant, and c = 0 forces |B| to vary on the axis with zero
  curvature at its critical points; the two-term condition excludes c = 0 (proved, ACCEPTED) [d062b43e].
- Rank one and magnetic symmetry. Near a regular closed axis (p = P(psi), u.B = c(psi) C^1 up to the axis) and on vacuum
  shells, dF ^ dG = 0 on an open set forces isodynamic tori, so U is open and dense for analytic fields [f362d280].
  Where dF ^ dG != 0 a Euclidean symmetry of B forces u Killing [71397e8e]. On nested tori with dense irrational lines
  every frame symmetry of B/|B| is a constant multiple of u [46c1e2cb]. All proved, ACCEPTED.
- Tests. Local (W) forces T = 0, and on U it is equivalent to T = 0 (proved, ACCEPTED) [3d5d4760]. For an open dense set
  of solid-torus domains (C^m, m >= 8, every knot type) the vacuum field tangent to the boundary has T != 0 somewhere,
  hence is QS on no open set (proved, in outline) [d67d502a].
- The circle action and the bundle form (pressure). On a shell of pressure tori with |B| nonconstant on a dense set, a
  (W) generator u has closed orbits of one period T(p) on each torus; K = T u/(2 pi) is a free circle action with
  annulus quotient. Under the full system curl B = -u - D(p) B, B.u = C(p): L_K B^flat = 0 and D = C' + C (log T)'
  [cd3e43ce]. Such an equilibrium is planar data on the quotient plus a fibre-periodic metric g with vol_g = dt ^ omega
  and g(B, .) = a + F dt; every positive such g solves the equations for g, and K is Killing iff g does not depend on
  the fibre angle [bfb4fc4c]. For a Euclidean one with F = B.K != 0 and |B| nonconstant on dense tori: K is Killing iff
  K preserves the area of every torus, iff K(|K|^2) = 0, iff (P' != 0) |J| is constant along K-orbits [6628b8e7]. All
  proved, ACCEPTED. On a flat analytic tube (any holonomy) about a nondegenerate elliptic pressure axis, B, K and Psi
  analytic up to the axis (B x K = grad Psi), (L_K g)(K, grad Psi) = 0 near an arc forces K Killing [c4785b0e]. With
  curl B = -P'(Psi) K - F'(Psi) B, F != 0 on the axis and an arc with kappa > 0 (both automatic for a closed embedded
  Euclidean axis): K is Killing iff K preserves the area of every torus, iff kappa and Hess Psi(N, L) (N the normal, L
  the binormal) are constant along the axis [256043c4]. Both proved, ACCEPTED.
- Near symmetric solutions. A QS germ (vacuum or MHS) whose jet at a point of U is close to that of a symmetric solution
  meeting an explicit rank condition is symmetric [795c032a]. An analytic equilibrium whose jet at one point is close to
  that of Solov'ev's equilibrium (c = 2) or of a generic analytic tokamak-like one is symmetric, about a rotation axis
  if it has a compact regular pressure surface [bc834f11, 2abeef12]. All proved, ACCEPTED. Every positive Solov'ev
  equilibrium psi = a(R^2 - R0^2)^2 + c R^2 z^2 (a, c, R0 > 0, I != 0 constant) meets the rank condition arbitrarily
  close to its axis, so the same holds near it (exact, ACCEPTED) [b7775a90]. Class T: axisymmetric analytic
  Grad-Shafranov equilibria with a circular magnetic axis, I(0) != 0, P'(0) != 0 and definite axis Hessian. A member
  meets the rank condition at some stage iff it does at stage 15 next to its axis, iff it carries no analytic
  non-Killing germ of V(B) = {v : div v = 0, (sym Dv) B = 0} (proved, in outline) [54ffed61]; an exceptional member has
  one at its axis, fixed by its flux and mode data through flux degree 6, and a two-row rank test at the axis decides
  regularity (exact, in outline) [638b32fe, 0f918f54, 5362666b].
- Near the toroidal vacuum c grad(phi). For each solid torus of revolution there is a C^80-neighbourhood of embeddings
  in which a nonzero vacuum field tangent to the boundary and QS ((W) suffices) on a boundary collar is c grad(phi) on a
  solid of revolution; no axis or analyticity assumed (proved, in outline) [3a5d9eb7]. With pressure: analytic QS
  branches from c grad(phi) are axisymmetric, and a nearby QS equilibrium deviates mainly by an axisymmetric poloidal
  field (proved, in outline) [fff33442, 89b7aa3e].

## 3. Vacuum fields with a closed axis

(N): no vacuum field with a normalised witness u near a closed embedded curve Gamma, B != 0 tangent to Gamma, u || B on
Gamma, Gamma elliptic. A Killing u would be a rotation and psi would have no strict extremum, so (N) says: u must be
Killing. **(N) holds** for C^1 fields and witnesses with the Hessian definite at one point of Gamma; the proof uses B in
C^6, not analyticity (exact, ACCEPTED) [2f15dd88, aaa52484]; so does (N_sigma), (N) with stellarator symmetry
[7f470209]. For B in C^infinity and u in C^1 this one-point form is also proved in Lean 4 with Mathlib, every step and
certificate kernel-checked, Lean's standard axioms only (no referee grade) [a221f893]. **If W != 0 at one point of a
closed axis**, with any Hessian, Gamma is a circle, u a rotation and the Hessian indefinite (exact, ACCEPTED) [f27f23fa,
568b700f]; so a degenerate closed axis has W = 0 on Gamma (open, Sec. 6). Not covered: pressure, non-flat metrics.

W u = grad F x grad G near Gamma, so W is constant on Gamma: W = -Hess psi(grad F x B, grad F x B) != 0 if Gamma is
elliptic, grad F = 2|B|^2 kappa N (proved, ACCEPTED) [9307579c, d062b43e]. If W != 0, H = h(F, G), W = w(F, G) near
Gamma for analytic h, w; Gamma is elliptic iff h_F < 0, degenerate iff h_F = 0. Level n: these identities to order n - 1
and n - 2 in the distance from Gamma, ODEs for the axis data (curvature, torsion, normal Hessian of chi) with the Taylor
constants of h, w, adding n - 2 real conditions [9229f3d5, c0286807]. Killing solutions have helical axes.
- Levels <= 4 are the integral curves of an explicit vector field on 9 dimensions with one conserved function
  [7f4c1a9f], and are not rigid (Sec. 1, [42a45e8c]); level 5 makes rational first integrals Phi = (w_0, Xi_4, M, L) of
  this flow constant along the orbit [d5aef20e] (both exact, ACCEPTED).
- A solution of levels <= 5 is Killing if its curvature is constant on an arc [90f798f4], if it is real with zero normal
  Hessian of chi on an arc (levels <= 4 suffice) [8af2d63b], or if its orbit in the frame quotient is algebraic (real;
  complex with k = K Kb not identically 0) [c398917b] (all exact, ACCEPTED).
- (T) (exact, ACCEPTED) [a6f912ca]: at all complex constants with w_0 != 0, on the frame quotient of the level-<=4 phase
  space where K Kb, Q Kb/K and Qb K/Kb are nonzero, no irreducible invariant subvariety of dimension >= 2 on which the
  flow is nonzero satisfies level 5. Proof: dimension <= 3 [bd5c8b3e]; a threefold would dominate the positions
  [5d4db2d5], over which the generic velocity fibre of the level-5 rows is empty [866bc8b6]; a surface is excluded at
  its primes over k = infinity [0e11e0c0, 1acb4528; at h_F = 0: 30ee138c, e7997b82, 8deda986]. The fibre is empty
  already for the level-4 row and the level-5 rows W12, W21 with their first two derivatives (free of h_FFFF and the
  quintupole): these three rows admit no invariant threefold of nonconstant curvature, at any constants (exact,
  ACCEPTED) [fa81b4a3, cce31876]. On formal germs over any algebraically closed field, at delta h_F != 0, the curvature
  poles lie in four explicit cells, type (ii) forced by the field equations alone (exact, ACCEPTED) [58f63063,
  29da3975].
- (T*_4), from the previous two items: at all complex constants with w_0 != 0 every solution of levels <= 5 on that
  quotient is constant there, i.e. Killing: every invariant subvariety of the zero set Z of the level-5 rows at fixed
  constants consists of equilibria; the level-4 row and W12, W21, H04 suffice (proved by composition; row identities
  exact, ACCEPTED) [61eecf32, 9229f3d5]. w_0 != 0 is needed: at all constants zero a moving algebraic curve carries
  every row (exact) [9311f53e]. Real solutions with h_F != 0 are Killing [38754102]; an (N) field gives one with h_F <
  0 on every arc, and Killing data on a closed curve have h_F > 0 [aaa52484] (exact, ACCEPTED).
- On any flat metric, an analytic QS vacuum germ along an axis arc with W h_F != 0 is Killing [59382f99]; so is every
  flat QS vacuum tube about an elliptic axis, of any holonomy; none has trivial holonomy [d1f7594a] (exact, ACCEPTED).

## 4. Reductions to finite statements

The jets of an analytic solution at a crossing x0 of the axis with the symmetry line (without symmetry: at an axis
point) solve the stage-L system for every L. Each theorem: if a finite statement on the real solutions holds (a
parameter must vanish, or more coefficients must), then u is Killing near x0. The implications are proved, ACCEPTED; the
finite statements are the open inputs.
- Theorem A_p [190c9e49]: analytic, pressure, stellarator symmetry, u.B != 0 near the axis, a closed symmetric axis with
  definite transverse Hessian of p: axisymmetric, given (AX_p) [5120c321]; (AX_p) is CLAIM on parameter slices.
- Theorems A0, B [881d8f5d, 0aaac2d6]: vacuum, stellarator symmetry, W = 0 at the crossing (A0: a simple zero along the
  symmetry line, so the axis Hessian has rank one) or a degenerate axis allowed (B): no QS field, given other finite
  statements (CLAIM; exact on parts).

## 5. Near-axis expansion, numerics, literature

- Garren-Boozer expansion about a closed axis [5b666e97], with pressure (B0 = 1, nu != 0, on its phi-independent
  particular branch). Closed non-planar axes pass third order (exact, ACCEPTED) [e9ddaa30]; both explicit families of
  them fail fifth order (level 6), but a real non-Killing point of them with varying curvature and an algebraic orbit
  passes level 5, so the analogue of (R5) fails at level 5 (exact, in outline) [1c5c866f]. A germ of levels <= 5 whose
  curvature is constant on an arc is Killing, at all profile constants and any torsion; level 4 is not enough:
  helical-axis germs form a 3-dimensional level-4 family, containing the vacuum solution of Sec. 1 [42a45e8c], none of
  which satisfies level 5 [121e6f10, 1685d63f]. Levels 5 and 6 are affine in their new constants, of rank 6 and 7 on
  real orbits of varying curvature, and say that 6, resp. 7, rational functions of the lower state are constant
  [f485e47f, 384b89d8]. With real profile constants, level 6 excludes every curvature pole with bounded tilt, speed and
  spin on an algebraic lower orbit of varying curvature [7beb21a4, eff94faa]. All exact, ACCEPTED.

## 6. Main open questions

1. The problem itself: no theorem covers the general case, in vacuum or with pressure [8ecf4f4c].
2. Vacuum near an axis, beyond (N). A closed axis with W = 0 on it (every degenerate closed axis): is u Killing
   [b43e3abd]? With stellarator symmetry: Theorems A0, B; (AX0) [67940337]. Over C where K Kb Q Qb = 0 (k = 0, one-sided
   Q = 0): is every solution of levels <= 5 Killing [4033d044]?
3. The finite inputs of Sec. 4, exactly: (AX_p) [5120c321], (AX0) [67940337].
4. Pressure. The stellarator-symmetric elliptic case waits on (AX_p) [4b61b244]. In general: on an analytic flat tube
   about an elliptic pressure axis, are kappa and Hess Psi(N, L) constant along the axis (Sec. 2) [5c4e1065]? Routes: a
   pressure analogue of (R5), at level 6 since level 5 fails: (R6_p) [c94dfb8a], with its cases algebraic lower orbits
   [e8042d77], transcendental lower orbits [0b7ac780] and complex orbits with -sigma +- i/kappa^2 constant [ebb25eb6];
   it needs the hierarchy's branch to cover every such tube [00ab7b15]. Or a single-point test at the axis [f169f79b].
   Near an axisymmetric equilibrium with poloidal field (Solov'ev, tokamaks): is every QS equilibrium bounded by a
   nearby regular flux torus axisymmetric? Resonant surfaces n + m iota = 0 are the obstacle [0b1d2410]. Near c
   grad(phi): must the non-axisymmetric part vanish? [89b7aa3e]
5. Vacuum near c grad(phi) on a fixed solid torus, the flux tori not assumed close to tori of revolution [f9b10ec8].
6. Far from symmetry: a real stage-10 vacuum jet with S_u != 0 at a point of U? About 370000 least-squares runs found
   none; isolated zeros with small basins are not excluded (numerical) [b4e9106f]. Exceptional symmetric data: symmetric
   solutions with a non-symmetric linearised deformation to all orders exist (translation-invariant vacuum,
   hyperboloidal pressure surfaces; obstructed at second order where tested: proved and exact, ACCEPTED [906451f7,
   b5a948c8]); so does a spherical force-free family with an invariant non-Killing V(B) mode, without an elliptic axis
   (exact, ACCEPTED) [bebf5a9c, 2361a749]. Open with nested tori: does a tokamak of class T carry an analytic
   non-Killing germ of V(B) [cb872ec6]? On up-down symmetric members only strict invariant shear at a non-round axis
   Hessian is left (CLAIM at two primes, exact on parts) [2492410d, beabaee1]; on all members the sectors are excluded
   off a Zariski-closed set (exact, in outline) [54fb1e1b, 5b51296f]. Isodynamic seeds [f67de93b, 5057053f].
7. Outside every theorem [06d4c149]: degenerate or zero-field axes (B = O(r^m), m >= 2), u.B = 0 on a degenerate axis,
   smooth non-analytic fields with pressure, shells without an axis, J.B = 0 with a null axis or constant p.
8. A shorter proof of (N). (T) without the case tree: Z of Sec. 3 is empty or a curve off a closed set of constants of
   dimension <= 12 in C^14 (exact, ACCEPTED) [7a3db9fc]; at every constant with w_0 != 0 [19a7fd1f]? (T*_3): at
   h_F != 0, is every invariant set on K Kb Q Qb != 0 on which the level-4 row and W12, W21 vanish with their
   derivatives a set of equilibria [bb93df15]? Threefolds are excluded (Sec. 3), surfaces in outline, curves open; at
   Q = 0 a complex invariant curve carries these rows but no level 5 (exact, ACCEPTED) [cb52114e].
