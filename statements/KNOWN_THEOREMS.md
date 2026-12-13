# Exact quasisymmetric equilibria, known results through 12 December 2026 (round 21)

**One surface is possible.** Smooth equilibria with no continuous symmetry of the field can be exactly quasisymmetric
on one interior torus, even with a pressure gradient. The examples have zero shear. **In vacuum, a shell forces
axisymmetry** when its interior is a nonvanishing vacuum solid. The full problem with current remains open.

A *proved* result has a written proof. *Exact* includes computations over Q and certified bounds. The referee grade is
*ACCEPTED* for a full check and *in outline* for an argument with routine details omitted. Bracketed identifiers locate
the facts and their evidence.

## Conventions

- B denotes the magnetic field, F = |B|^2, G = B.grad F, H = B.grad G, W = B.(grad F x grad G) and T = det(grad F,grad
  G,grad H). In vacuum B = grad chi locally, with chi harmonic.
- A filled equilibrium is smooth on a solid torus in Euclidean space, with nonvanishing B, one closed magnetic axis and
  nested regular flux tori filling its complement. Pressure is a flux function. Non-axisymmetry here requires the field
  itself to break rotational symmetry about every line.
- Angular QS on a torus means nonconstant |B| = b(M theta_B - N phi_B) in Boozer angles, with coprime M,N. Use the
  positively linking meridian and zero-linking longitude. QA, QH and QP denote quasi-axisymmetry, quasi-helical and
  quasi-poloidal symmetry. A region has one helicity throughout. A transverse phase has M iota - N != 0, where iota is
  rotational transform. At resonance strength can differ between closed lines.
- Weak QS (W) uses a nonzero field u with B x u = grad psi, div u = 0 and u.grad F = 0. In vacuum a normalized witness
  has div u = 0, [u,B] = 0 and u.B = 1. Then locally B x u = grad psi, u.grad F = 0, and W u = grad F x grad G. A weak
  witness can be normalized by dividing by u.B when that pairing is a nonzero flux function.

## 1. Exact examples with one QS surface

Each example below is a filled equilibrium with no continuous Euclidean field symmetry. The selected torus is interior.
All lines close and iota is constant. The results in this section are proved, ACCEPTED.

- **Active pressure.** For every sufficiently large integer m > 0 there are separate examples with (M,N) = (1,0) and
  (1,2m), both with iota = m. The phase rates are m and -m. Pressure has a nondegenerate transverse maximum on the axis
  and grad p != 0 on every regular torus. Cutting just outside the selected level leaves exactly one angular QS torus,
  even allowing other helicities [d4dd018b].
- **Dimension.** Each of these two pressure examples at fixed m lies in smooth families of arbitrarily large finite
  rank at that helicity, through the same equilibrium, modulo rigid motions and pressure shifts. The boundary may move.
  Ratios of waveform coefficients give independent physical parameters [d4dd018b].
- **Force-free with nonzero current.** There is transverse QH at (1,2m) for every sufficiently large positive integer m
  and at (4,5m) for every sufficiently large odd m. Both have iota = m, phase rate -m and closed-line action 2 pi. If I
  is the meridional period of B^flat divided by 2 pi, the finite two-term coefficients for normalized toroidal flux are
  -(1+mI)/m and -(4+mI)/m respectively [a808ac75, 987793c5].
- **Resonance.** Near every round torus of major radius 1 and minor radius 0 < a < 1 there are analytic vacuum examples
  with (1,0), iota = 0 and identity return. For sufficiently small fixed a, suitable examples have only one QS torus
  across all choices of nested labels and helicities [99f4cd15, 78db043f]. A separate force-free two-strand cable has
  (1,3), iota = 3 and action 4 pi [8f47a28f]. Both resonant traces fail the finite two-term condition.

## 2. Tests and exclusions on selected surfaces

- **One surface** (proved, ACCEPTED) [caa0259d]. On a regular flux torus S, angular QS implies d_S F wedge d_S G = 0. A
  transverse phase gives (B x grad s).grad F = C G for a constant C on S, with s the regular label. A resonant phase
  gives G = 0, so finite C would force F constant. On a regular pressure torus with grad p != 0, G = 0 alone forces F
  constant. No normal derivative of QS is required.
- **Published pressure families** (proved, ACCEPTED) [a8cbc327]. The surface rank test fails somewhere on every regular
  embedded pressure torus of these branches, even at rational levels. For the arbitrary-period Issan families 1, 2, 3
  take N >= 1, 2, 3 respectively, either sign, positive rho_0,rho_a,rho, finite real C_2 and nonzero D_+, D_- and
  Jacobian. For stretched Landreman and Issan solutions take 0 < epsilon < 1, |tau_0| < 1 and 0 < sqrt(psi) <
  (1-(1-tau_0^2)epsilon)/2. For their sheared solutions take epsilon,S,lambda > 0, real tau_1, 0 < k = sqrt(2 psi) < 1
  and arcsin k < S on the branch from sigma = S, z = 0.
- **Annular vacuum fields** (proved, ACCEPTED) [c88d7cfc]. Let N(z) = (1-z^2,i(1+z^2),2z), g holomorphic on a circular
  annulus and d a positive integer. Take a single-valued nonzero simple root of N(z^d).X = g(z) there near a compact
  connected smooth embedded invariant torus of B = grad arg z. The surface rank condition forces d = 1, g = c_0 + c_1 z
  - conj(c_0) z^2 with c_1 real and a translated azimuthal vacuum.
- **Jacobi fields** (proved, ACCEPTED) [a712a9f3, b640a3af, 3019087f, 0c055d3d]. Neither undeformed Jacobi vacuum
  family of Sengupta et al. has an angular QS torus regular for any smooth local first integral wholly within its
  geometric chart and |kappa(u-u_0)|, |kappa(v-v_0)| < K. Reflection phases can give identity return. For their real
  separated ellipsoidal Beltrami family with real lambda != 0 and positive amplitudes, every compact embedded invariant
  torus within 0 < R < K(m), |S| < K(m), 0 < m < 1 fails angular QS, even at a unit safety factor crossing (exact,
  ACCEPTED) [69402b6b].
- **Quasi-poloidal vacuum traces** (proved, ACCEPTED) [35a48f9c, 633ea5bd, 14ac0715]. On the smooth invariant boundary
  of a nonvanishing vacuum solid with a collar, normalize circulation to 2 pi. Nonconstant F = f(chi) is impossible for
  finitely many exterior circular current loops. In R > 0 this also holds for chi = phi + U(R,z) sin(n phi)/n, integer
  n >= 1, with U smooth and U_RR + U_R/R + U_zz - n^2 U/R^2 = 0 near the projected solid, or for chi = c phi + H with c
  != 0 and H locally analytic algebraic in Cartesian position near the boundary.
- **Two surfaces near grad(phi)** (proved, ACCEPTED) [a182afb1, 2edd558b, fa467271]. Consider a jointly analytic MHD
  branch from grad(phi) on a common neighbourhood of the reference closed outer solid. Assume equilibrium throughout
  the moving solid and two angular QS tori converging in C^1 to smooth strictly nested tori of revolution in R > 0
  along parameters tending to zero from above. Their helicities may vary independently. If every n >= 2 has zero kernel
  for h_RR+h_R/R+h_zz-n^2 h/R^2 = 0 on the filled outer disk, smooth to its boundary with R h_R+n^2 h = 0 on both
  boundaries, field and pressure are axisymmetric for small parameters after fitting the line. This holds for any two
  circular sections, or for a residual set of smooth inner embeddings at fixed smooth outer disk.
- **Linear exceptions** (proved, ACCEPTED) [513b380a, 57c85466]. Every n >= 2 admits analytic nested sections and a
  nonzero simultaneous kernel direction. The corresponding harmonic perturbations give filled nonsymmetric vacuum
  fields with resonant QS through first order on both swept tori. For some such pairs with smoothly moving tori the
  forced trace at twice the frequency excludes the one-dimensional direction and every other n >= 2 has zero kernel.
- **A pressure axis** (proved, ACCEPTED) [c34a9df4]. Use analytic magnetic-time coordinates X with X_t = B(X),
  det(X_y1,X_t,X_y2) = 1, unit circular axis and first jet (a_1,-a_2,a_2) in the rotating frame, a_1+i a_2 =
  exp(2it)(y_1+i y_2). With negative definite quadratic pressure, QS levels accumulating at the axis or at a regular
  level on the connected analytic pressure branch force axial symmetry, even with varying helicity.

## 3. Vacuum rigidity and closed axes

- **A shell suffices** (exact, ACCEPTED) [ff4c5d30, f9b10ec8]. Let a smooth nonvanishing vacuum field on a connected
  open region admit a compact invariant solid torus with smooth boundary and a smooth regular invariant torus collar.
  In one joint Boozer coframe, QS on an interval or on distinct leaves accumulating at a regular collar torus forces B
  = c grad(phi) about a line throughout the region, even with varying or resonant helicities. This includes one-sided
  boundary accumulation with vacuum extension. No interior foliation is needed.
- **Accumulation at the axis** (exact, ACCEPTED) [ff4c5d30]. In a smooth nested vacuum filling, distinct QS leaves
  shrinking to the axis force B = c grad(phi) about a line if any smooth defining first integral for the same leaves
  has a nonzero finite jet there or if irrational levels are dense. For a definite label a separate short proof uses
  (N) and the integer theorem below. Every invariant compact torus of the azimuthal field consists of full rotation
  orbits.
- **One resonant torus** (exact, ACCEPTED) [a03ad950]. In a connected nonvanishing vacuum neighbourhood of a compact
  smooth embedded invariant torus with G = 0 and F nonconstant, vanishing of G through normal degree two or T through
  degree three forces the azimuthal field. This requires no filling.
- **Return** (exact, ACCEPTED) [85f1eafb]. In a compact smooth invariant vacuum solid torus with nonvanishing field on
  a connected open neighbourhood, T = 0 on any nonempty open subset forces the return after one potential period to
  have order at most three. A single irrational torus therefore precludes a nonzero commuting strength symmetry on an
  open set.
- **Selecting several tori** (proved, ACCEPTED) [3bb84886]. In such a nonazimuthal solid of finite return, consider
  invariant tori each cutting the potential disk in one smooth circle. Require a smooth angle theta on each circle
  making return a rotation by 2 pi iota with F a nonconstant profile of M theta + (M iota-N)t in potential time t of
  period 2 pi. With an outer margin, one analytic invariant label can select any finite nested collection
  simultaneously, with definite transverse Hessian at the core.

For the next results take a closed embedded magnetic orbit Gamma, a smooth real vacuum field B and a C^1 normalized
witness u parallel to B on Gamma, with grad psi = B x u. There is no initial assumption of nesting.

- **Integer theorem** (proved, ACCEPTED) [c6388bb6]. If psi = Lambda(s) for a smooth first integral s critical and zero
  on Gamma with definite normal Hessian and Lambda'(0) = 0, then locally B = c grad(phi), u = partial_phi/c and psi is
  constant. This proof is independent of (N).
- **All extrema** (exact, ACCEPTED) [53423269, b43e3abd]. A strict transverse extremum of psi is impossible, including
  when W vanishes along Gamma. Allowing equality gives precisely a round orbit R = R_0, z = 0 with B = c grad(phi), u =
  partial_phi/c + L(R) partial_z, L of class C^1, L(R_0) = 0 and the integral of c L(s)/s from R_0 to R of one weak
  sign.
- **Without an extremum** (exact, ACCEPTED) [d75bea5b, d9be3f7b]. A planar orbit is circular and the pair rotational. A
  prescribed oriented noncircular axis at unit strength admits at most 32 pair germs, at most 11 at constant curvature.
  For nonazimuthal B there is a compact tube in which Gamma is the only complete confined trajectory.
- **(N)** (exact, ACCEPTED) [2f15dd88, aaa52484]. Even definiteness of the normal Hessian at one point is impossible.
  The C^1 formulation uses interior harmonic regularity. For smooth B and C^1 u the one-point theorem is also
  kernel-checked in Lean with standard axioms [a221f893]. If W != 0 at any axis point the orbit is a circle, u a
  rotation and the Hessian indefinite (exact, ACCEPTED) [f27f23fa, 568b700f].
- **Near-axis proof.** On Gamma, W = -Hess psi(grad F x B, grad F x B) and grad F = 2 F kappa N with curvature kappa >
  0 and principal normal N (proved, ACCEPTED) [c6388bb6, d062b43e]. For W != 0 write H = h(F,G), W = w(F,G) locally.
  Level n imposes these identities through transverse orders n-1 and n-2. An elliptic orbit gives h_F < 0. Every real
  solution through level five with h_F != 0 is Killing, while Killing data on a closed curve have h_F > 0 (exact,
  ACCEPTED) [9229f3d5, 38754102, aaa52484].
- **Flat metrics** (exact, ACCEPTED) [59382f99, d1f7594a]. Take a real analytic normalized vacuum pair (B,u) on an
  oriented flat analytic manifold. Then u is Killing near a compact field-line arc where u is parallel to B and W h_F
  != 0. In a tube with B,u tangent to an embedded closed elliptic axis Gamma, W != 0 and definite transverse Hessian
  of psi along Gamma, and every u orbit closed, u is Killing and holonomy around Gamma is nontrivial.

## 4. Magnetic shear at a selected torus

- **Compatibility** (proved, ACCEPTED) [07660800]. With normalized toroidal flux psi, alpha = theta_B - m phi_B and phi
  = phi_B, let J be volume density in (psi,alpha,phi). On a transverse QS leaf of integer iota = m with iota' != 0,
  mean_phi(J (curl B)^phi) + (p'/iota') mean_phi(partial_psi J) is constant. For each fixed large m the force-free
  (1,2m) example excludes nearby QS tori with nonzero shear of any helicity under C^1 convergence of tori up to
  reparametrization and convergence of ambient first field jets along them.
- **Formal and approximate solutions** (proved at the stated orders, ACCEPTED) [7b714b57, 0abde6c6]. Both pressure
  examples admit formal deformations to all orders with a nonzero first variation of shear on the chosen torus. For the
  force-free (4,5m) example there are smooth filled solenoidal approximations with exact trace and small negative p'
  and iota' there. All force jets vanish on the torus and the residual throughout is smaller than every power of |p'|
  in every fixed smooth norm. Exact balance off the torus remains open.
- **Bending a cylinder** (proved as jets, ACCEPTED) [7e159a37]. In axial cells of period pi with bend delta and pitch
  b, for every finite L >= 2 one can choose profiles with decreasing pressure, b = 1 at the design radius and either
  sign of b' there. At small bends with 2/delta integral there are filled, solenoidal, nonsymmetric jets satisfying
  force and a transverse (1,2/delta) Boozer trace through order L in cell variables, including every forced design
  crossing at that order. The allowed leading shear depends on L.
- **Five second-order fits** (exact, ACCEPTED) [3a609811]. At radius r take pitch b = 1+e(r^2-a^2), axial field f =
  1/(1+r^2 b^2) and choose a on the branch of positive zeros of the integral from 0 to a of r f^2(r^2 b^2-2) dr through
  e = 0. For -1/40 <= e < 0 the bend (1,0) and nonzero wave (1,-2) with conjugates admit full second-order fits at
  isolated values, at least one in each interval (40,65), (65,160), (160,400), (950,1024), (1296,1444) of -1/e. These
  are matches from the regular axis through the crossing.

## 5. Further rigidity with pressure

- **Regular axes.** Nested regular tori s = const collapsing to a closed curve with B != 0 and the finite two-term
  condition (B x grad s).grad F = C(s) G for any C(s) force constant strength on the axis [950a3d5f]. With grad p = 0
  on the axis, a C^1 field u near it, nonzero and tangent on it with u.grad F = 0, forces constant strength and
  nowhere-zero curvature there [d062b43e]. Identically vanishing J.B for J = curl B is impossible with nested regular
  pressure tori about a closed curve with B != 0 [de2cb6c8]. All proved, ACCEPTED.
- **Area test** (proved, ACCEPTED) [256043c4]. On a flat analytic tube about a nondegenerate elliptic pressure axis
  suppose B, K and Psi analytic through the axis, [K,B] = 0, div K = 0, L_K B^flat = 0, B x K = grad Psi, Psi critical
  there with definite normal Hessian and curl B = -P'(Psi) K - A'(Psi) B. Require A = B.K nonzero on the axis and an
  arc with kappa > 0. Then K is Killing iff K preserves the area of every torus, iff kappa and Hess Psi(N,L) are
  constant on the arc, N the principal normal and L the binormal.
- **Near Solov'ev equilibria** (exact, ACCEPTED) [b7775a90]. For psi = a(R^2 - R_0^2)^2 + c R^2 z^2, a,c,R_0 > 0 and I
  != 0 constant, there are points arbitrarily close to the axis where an analytic QS equilibrium with a sufficiently
  close jet and a compact regular pressure surface must be axisymmetric.

## 6. Main open questions

1. Does a filled equilibrium with current and no continuous Euclidean symmetry have angular QS on every torus at one
   helicity [8ecf4f4c]? Can it have a QS shell [3899a3d5]?
2. Can two distinct nested tori in one filled, non-axisymmetric equilibrium be angularly QS, first allowing different
   helicities, then requiring the same helicity [9e00924f]? Can one transverse QH leaf have nonzero magnetic shear
   [6b43c62c]? Can the first different rational slope be matched at fixed shear in the bent-cylinder problem
   [dce0af4c]?
3. Can a non-axisymmetric vacuum filling have a transverse QS leaf [3c2a0e8c], including the separate QP case
   [7903ea55]? Can transverse QS leaves accumulate at a periodic axis if all smooth defining labels are flat there
   [719ec79c]?
4. In vacuum, can a normalized pair have a noncircular closed orbit without a confinement assumption [158c4c56]? Does
   weak QS near c grad(phi) force symmetry without control of the tori [7dffb663]?
5. At fixed outer torus, can smooth pressure equilibria have arbitrary finite rank through one example, with or without
   a movable QS torus [5d304aae]?
6. On an analytic flat tube about an elliptic pressure axis, must kappa and Hess Psi(N,L) be constant [5c4e1065]? The
   stellarator-symmetric finite input (AX_p) remains open [5120c321]. In the particular Garren–Boozer expansion with
   B_0 = 1 and nu != 0, level five admits varying-curvature non-Killing data (exact, in outline) [1c5c866f]. Does level
   six force rigidity [c94dfb8a], and does this branch cover all relevant tubes [00ab7b15]?
