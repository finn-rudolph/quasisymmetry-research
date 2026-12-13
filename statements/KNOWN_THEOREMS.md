# Exact quasisymmetric equilibria, known results through 13 December 2026 (round 22)

**Angular quasisymmetry throughout a filled solid forces axisymmetry** [9bf982ee, 8ecf4f4c]. One rotation group
preserves the magnetic field and each given torus, even at constant pressure. A nonsymmetric equilibrium can
have one such torus. Whether it can have a whole interior shell remains open outside vacuum [3899a3d5].

A *proved* result has a written proof. *Exact* includes computations over Q and certified bounds. The referee grade is
*ACCEPTED* for a full check and *in outline* for an argument with routine details omitted. Bracketed identifiers locate
the facts and their evidence.

## Conventions

- B is the magnetic field, J = curl B, div B = 0 and J x B = grad p. Write F = |B|^2, G = B.grad F, H = B.grad G,
  W = B.(grad F x grad G) and T = det(grad F,grad G,grad H). In vacuum B = grad chi locally, with chi harmonic.
- A filled equilibrium is smooth on a Euclidean solid torus. B never vanishes. Compact nested regular magnetic tori
  of a smooth first integral fill the complement of one embedded closed magnetic axis. Pressure is constant on each
  torus. In nonsymmetric examples B itself breaks rotational symmetry about every line.
- Angular QS means nonconstant |B| = b(M theta_B - N phi_B) in joint covariant and contravariant Boozer angles,
  with coprime M,N. Use a positively linking meridian and zero-linking longitude. QA, QH and QP mean quasi-axisymmetry,
  quasi-helical and quasi-poloidal symmetry. A transverse phase has M iota - N != 0, where iota is rotational transform.
  At resonance strength can differ between closed lines.
- Weak QS (W) uses a nonzero field u with B x u = grad psi, div u = 0 and u.grad F = 0. In vacuum a normalized witness
  has div u = 0, [u,B] = 0 and u.B = 1. Then locally B x u = grad psi, u.grad F = 0, and W u = grad F x grad G. A weak
  witness can be normalized by dividing by u.B when that pairing is a nonzero flux function.

## Rigidity throughout a filled solid

- **Global rotation** (exact, ACCEPTED) [9bf982ee]. In a filled equilibrium with angular QS on each regular torus,
  the primitive helicities agree up to sign even if supplied separately. The axis is a circle. Rotations about its
  normal through its center preserve B and every specified torus. The helicity is ±(1,0). Pressure may be nonmonotone,
  have plateaus or be constant throughout. In the force-free case J = lambda B, lambda is then a smooth flux function
  on the regular interval. No current profile on rational tori is assumed. Weak QS alone is outside this conclusion.
- **Action at the axis** (proved, ACCEPTED) [5a3f3149, a2d18233]. For such a filling the generator K of primitive
  phase-preserving translations extends as a free smooth circle action. A = B.K is nonzero on the core, axial
  strength is constant and curvature positive. There is a smooth Psi with grad Psi = B x K. Even at a flat primitive,
  B^flat minus its action average is r dPsi for a smooth mean-zero scalar r with B.grad r = 0.
- **Singular primitive** [fbde3d73, 59416ee3]. Zero transverse Hessian of Psi forces a circular axis and zero axial
  parallel current. Any nonzero quartic term is q(a^2+b^2)^2 in orthonormal normal coordinates a,b (proved, ACCEPTED).
  Rank one forces a circle in both kernel orientations, even with a flat residual minimum (exact, ACCEPTED).
- **Smooth continuation** (proved, ACCEPTED) [809fb40f, 776ed0e6, 22ddbfcd, adc439ff, b018fce0]. A circular axis
  forces actual rotation near the core in every rank. On a connected regular angular interval, one torus of
  revolution with rotationally invariant strength suffices for that same rotation throughout the interval. This
  includes arbitrary zeros of B.K. On any open resonant band B = c grad(phi) about a fixed line and J = 0.
  Continuation here requires angular QS on the intervening tori.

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
- **Two further proofs of (N)** (exact, ACCEPTED) [2f15dd88]. Definiteness would give a smooth angular filling,
  since B^flat,dF,dG determine u smoothly near a curved point and transport extends it. Global rotation followed
  by Neumann uniqueness gives B = c grad(phi), contradicting definiteness. Alternatively, the particular level-five
  equations exclude variable curvature at zero meridional current and closure contradicts the tilt equation. Neither proof
  needs the vacuum shell theorem. The angular filling theorem itself uses no version of (N).
- **Flat metrics** (exact, ACCEPTED) [59382f99, d1f7594a]. Take a real analytic normalized vacuum pair (B,u) on an
  oriented flat analytic manifold. Then u is Killing near a compact field-line arc where u is parallel to B, W != 0
  and psi has nondegenerate normal Hessian. In a tube with B,u tangent to an embedded closed elliptic axis Gamma,
  W != 0 and definite transverse Hessian of psi along Gamma, and every u orbit closed, u is Killing and holonomy
  around Gamma is nontrivial.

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

## 5. Real near-axis equations with pressure and current

Use normalized toroidal flux psi = r^2/2, theta = theta_B - N phi_B, arclength l = g phi_B and n = (iota(0)-N)/g
!= 0. Write k > 0 for curvature, tau for torsion and sigma for tilt. On the Cartesian disk (x,y) = r(cos theta,
sin theta), take |B| = 1 + x + O(r^2) with zero pure y^3 coefficient. In B^flat the coefficients of dtheta and dpsi
are I = I_2 r^2 + O(r^4) and mean-zero beta. Keep real profile coefficients fixed along the axis and impose
the mean force equation. Level L tests physical order L-1. The particular beta is independent of l. A transported
addition in degree j requires constant rational iota-N near the axis of denominator q, zero transform derivatives
and angular index m with 1 <= m <= j, m = j mod 2, q dividing m. Allow both phases. Without these additions keep
the transform jets [75fd8d98, b29712d1]. The following results are exact, ACCEPTED.

- **Level six.** On a connected smooth arc the Riccati equation and ten compatibility rows force constant k,tau,sigma.
  All transported additions through degree four vanish. Degrees one and two are excluded even with simultaneous
  later pairs. Degree three permits both indices one and three in the test. The particular lower degrees suffice
  with both quartic modes free. An embedded closed axis is therefore circular [497c0ed0, e775be49, dca0c785, b2332274].
- **Level five.** Four particular identities Q_2 = C_32 = Q_3 = C_43 = 0 and the base equations force the lower
  state algebraic over C(k) for real analytic moving germs [158f9204]. With all six particular rows, every smooth
  moving solution has k^2 = A + sqrt(A^2-1) cos(2 omega(l-l_0)), sigma = (d log k/dl)/omega and
  tau = I_2 + (1-a)A omega - omega/k^2 for A > 1 and a = n/omega equal to 1 or 2. The second family never closes.
  Neither family occurs at I_2 = 0 [3a5e47e5].
- **Transport at level five.** Degree one is impossible. An active quadratic pair requires the a = 1 geometry
  above, pair n(1-2A I_2^2)(k^2 sigma,k^2-A)/4 and both cubic pairs zero. With cubic first, only one geometry
  survives up to phase and reflection, at index one. It never closes [cba99382, ad58b373].
- **Pressure derivatives.** With p_psi(0)=0, level five admits exactly four moving geometries up to reflection
  and phase, two particular and two quadratic. After m >= 1 intrinsic periods each has displacement > 0.425m
  in normalized length. Each requires p_psipsi(0) != 0. If both derivatives vanish, even locally k,tau,sigma
  are constant and all tested transport vanishes [4211353a].
- **Curved analytic tubes** [5c4e1065, 256043c4, 75fd8d98]. On an oriented flat analytic filled tube about a
  closed elliptic axis suppose B,K,Psi analytic through the axis, [K,B]=0, div K=0, L_K B^flat=0, K generates
  a free circle action, grad Psi=B x K and curl B=-P'(Psi)K-A'(Psi)B with A=B.K nonzero on the axis.
  If the normal Hessian of Psi is definite there and curvature positive on an arc, the particular hierarchy
  applies and K is Killing. Hence the action preserves torus area. Geodesic cores require a separate argument.

## 6. Main open questions

1. Can a nonsymmetric nonvacuum filling have angular QS of one helicity on an interior shell, even in the
   force-free case [3899a3d5]? Can rotation continue across an isolated isodynamic torus [19da6db2]?
2. Can two distinct nested tori in one filled, non-axisymmetric equilibrium be angularly QS, first allowing different
   helicities, then requiring the same helicity [9e00924f]? Can one transverse QH leaf have nonzero magnetic shear
   [6b43c62c]?
3. Can a non-axisymmetric vacuum filling have a transverse QS leaf [3c2a0e8c], including the separate QP case
   [7903ea55]? Can transverse QS leaves accumulate at a periodic axis if all smooth defining labels are flat there
   [719ec79c]?
4. In vacuum, can a normalized pair have a noncircular closed orbit without a confinement assumption [158c4c56]? Does
   weak QS near c grad(phi) force symmetry without control of the tori [7dffb663]?
5. At fixed outer torus, can smooth pressure equilibria have arbitrary finite rank through one example, with or without
   a movable QS torus [5d304aae]?
6. Can the moving level-five data at nonzero pressure slope give a closed immersed or embedded axis [b99627ae]?
   Can a first transported pair occur at level four [41f4b452]? The unrestricted complex level-six problem
   [c94dfb8a] and the distinct stellarator-symmetric finite crossing test [5120c321] remain open.
