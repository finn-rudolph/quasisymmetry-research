# Exact quasisymmetric equilibria, known results through 13 December 2026 (round 23)

**Angular quasisymmetry throughout a filled solid forces axisymmetry** [9bf982ee, 8ecf4f4c]. One rotation group
preserves the magnetic field and each given torus, even at constant pressure and with isolated isodynamic tori
[347df7d1]. A finite number of derivatives suffices [606ceaad]. QS on an interior shell alone does not suffice: a
smooth nonsymmetric filling can be QA on a whole sheared interval and lose the rotation farther out [5a842a33]. A
real-analytic field with such a shell is rotational [da88e81d].

A *proved* result has a written proof. *Exact* includes computations over Q and certified bounds. The referee grade is
*ACCEPTED* for a full check and *in outline* for an argument with routine details omitted. Bracketed identifiers locate
the facts and their evidence.

## Conventions

- B is the magnetic field, J = curl B, div B = 0 and J x B = grad p. Write F = |B|^2, G = B.grad F, H = B.grad G,
  W = B.(grad F x grad G) and T = det(grad F,grad G,grad H). In vacuum B = grad chi locally, with chi harmonic.
- A filled equilibrium is smooth on a Euclidean solid torus with B != 0. Compact nested regular magnetic tori of a
  smooth first integral fill the complement of one embedded closed magnetic axis. Pressure is constant on each torus.
- Angular QS means nonconstant |B| = b(M theta_B - N phi_B) in joint covariant and contravariant Boozer angles,
  with coprime M,N. Use a positively linking meridian and zero-linking longitude. QA, QH and QP mean quasi-axisymmetry,
  quasi-helical and quasi-poloidal symmetry. A transverse phase has M iota - N != 0, where iota is rotational transform.
  At resonance strength can differ between closed lines. An isodynamic torus has constant strength.
- Weak QS (W) uses a nonzero field u with B x u = grad psi, div u = 0 and u.grad F = 0. In vacuum a normalized witness
  has div u = 0, [u,B] = 0 and u.B = 1. Then locally B x u = grad psi, u.grad F = 0, and W u = grad F x grad G.

## Rigidity throughout a filled solid

- **Global rotation** (exact, ACCEPTED) [9bf982ee]. In a filled equilibrium with angular QS on each regular torus,
  the primitive helicities agree up to sign even if supplied separately. The axis is a circle. Rotations about its
  normal through its center preserve B and every specified torus. The helicity is ±(1,0). Pressure may be nonmonotone,
  have plateaus or be constant throughout. In the force-free case J = lambda B, lambda is then a smooth flux function
  on the regular interval. No current profile on rational tori is assumed. Weak QS alone is outside this conclusion.
- **Isodynamic tori** (proved, ACCEPTED) [f78b2eda, 19da6db2]. On a smooth collar of regular magnetic tori with
  leafwise pressure, let one torus be isodynamic and both adjoining punctured intervals angular. If the primitive
  generator on one side is a fixed rotation of period 2 pi, the primitive line persists and the same rotation continues
  across that torus and through the next angular interval. No condition on transverse order, shear, pairing or pressure
  gradient is needed. Hence the global rotation theorem holds with isolated isodynamic tori of any order (exact,
  ACCEPTED) [347df7d1]. The premise occurs: analytic rotational isodynamic collars exist, and smooth flat perturbations
  give varying strength on either side of a chosen isodynamic torus [0eb11dc3, 314b5ac2].
- **Action at the axis** (proved, ACCEPTED) [5a3f3149, a2d18233]. For such a filling the generator K of primitive
  phase-preserving translations extends as a free smooth circle action. A = B.K is nonzero on the core, axial
  strength is constant and curvature positive. There is a smooth Psi with grad Psi = B x K. Even at a flat primitive,
  B^flat minus its action average is r dPsi for a smooth mean-zero scalar r with B.grad r = 0.
- **Smooth continuation** (proved, ACCEPTED) [809fb40f, 776ed0e6, 22ddbfcd, adc439ff, b018fce0]. A circular axis
  forces actual rotation near the core in every Hessian rank of Psi. On a connected regular angular interval, one
  torus of revolution with rotationally invariant strength suffices for that same rotation throughout the interval.
  This includes arbitrary zeros of B.K. On any open resonant band B = c grad(phi) about a fixed line and J = 0.
  Without QS on the far side, a Killing field commuting with B on one side of a regular torus continues across it if
  Omega(N,B,[N,B]) never vanishes there, N = grad s/|grad s|^2 for a regular label s [ff24018c].
- **Analytic fields** (exact, ACCEPTED) [da88e81d, 90812a34, c3193767]. Let B be real analytic in a filling as above,
  with angular QS only on an interior open interval of tori. Then one rotation commutes with B everywhere and equals
  the primitive generator up to sign on the shell; analyticity inside a torus of the shell suffices up to the shell's
  outer end. Infinitely many angular tori in a compact subsolid force the same if some line is nonclosed or pressure
  varies. At constant pressure with all lines closed this holds for infinitely many resonant tori or for accumulation
  at a regular torus outside an explicit degenerate set. An analytic angular collar in a compact invariant solid torus
  suffices without interior foliation if pressure varies or all enclosed lines close. Hence a compact part of a vacuum
  filling has only finitely many angular tori unless B = c grad(phi), except possibly when all lines close and the tori
  accumulate only at the axis with every defining label flat there [d26e56f8, 719ec79c].
- **Finite differentiability** (exact, ACCEPTED) [606ceaad, b8cd0d0d, d466bd3d, bdd533f4]. For B and the label in C^r
  with the strength condition on every torus, r = 520 suffices for the global rotation conclusion. With r = 64, or
  r = 6 at Hessian rank zero or two of Psi, the axis is a circle and K is the unit rotation about its normal through
  its center near the axis and on the adjoining component of B.K != 0. These counts are sufficient, not sharp.
  Rotational C^(1,delta) fillings can lack a quadratic Taylor polynomial at the axis [7e3500e3].

## 1. Exact nonsymmetric examples

Each example below is a filled equilibrium with no continuous Euclidean field symmetry, with interior selected tori.
The results in this section are proved, ACCEPTED.

- **A sheared QA shell** [5a842a33, ea11d2b1]. There is a filling with circular axis and a vacuum core. Pressure is a
  smooth flux profile with either chosen strict sign of p' in the active region. On an open interval of tori the
  strength is angular QA at (1,0) with both field components, grad p != 0, finite positive transform and nonzero shear.
  The field is rotational up to a farther pressure torus and loses the rotation outward there with infinite-order
  contact, through a band of closed lines with any sufficiently large rational transform. A suitable member, cut
  outside the join, has exactly the inner interval through the joining torus as its set of angular QS tori. The field
  is not analytic across the join. Any two tori of the interval give two distinct QA tori of one helicity [9e00924f].
- **Rank with a fixed boundary** [5d304aae]. Through one such field with nonconstant pressure there are smooth
  families of every finite rank modulo rigid motions and pressure shifts. They fix the outer torus, the axis, all
  geometric tori, the QA interval and the nonsymmetric exterior. The changes are supported in an interior annulus.
- **Active pressure.** For every sufficiently large integer m > 0 there are separate examples with (M,N) = (1,0) and
  (1,2m), both with iota = m and all lines closed. Pressure has a nondegenerate transverse maximum on the axis and
  grad p != 0 on every regular torus. Cutting just outside the selected level leaves exactly one angular QS torus,
  even allowing other helicities. Each lies in smooth families of every finite rank at that helicity, modulo rigid
  motions and pressure shifts, with moving boundary [d4dd018b].
- **Force-free with nonzero current.** There is transverse QH at (1,2m) for every sufficiently large positive integer m
  and at (4,5m) for every sufficiently large odd m. Both have iota = m, phase rate -m and closed-line action 2 pi
  [a808ac75, 987793c5]. In each, a positive exterior collar can be chosen on which the selected torus is the only
  angular QS torus over all regular fillings and helicities [c9eb1d1c].
- **Resonance.** Near every round torus of major radius 1 and minor radius 0 < a < 1 there are analytic vacuum
  examples with (1,0), iota = 0 and identity return. For sufficiently small fixed a, suitable examples have only one
  QS torus across all choices of nested labels and helicities [99f4cd15, 78db043f].

## 2. Tests and exclusions on selected surfaces

- **One surface** (proved, ACCEPTED) [caa0259d]. On a regular flux torus S, angular QS implies d_S F wedge d_S G = 0. A
  transverse phase gives (B x grad s).grad F = C G for a constant C on S, with s the regular label. A resonant phase
  gives G = 0, so finite C would force F constant. On a regular pressure torus with grad p != 0, G = 0 alone forces F
  constant. No normal derivative of QS is required.
- **Two vacuum tori in a root chart** (proved, ACCEPTED) [2229f7c4, fed719ab]. Let B = grad Im F(zeta) be a
  nonvanishing vacuum field in a single-valued simple root chart N(zeta).x = g(zeta), g and F' holomorphic, with two
  nested invariant tori inside the chart. Linewise constant strength on both forces B = b grad(phi). Two angular QS
  tori of one filling in a nonazimuthal field are transverse with M_1 M_2 != 0 and identical infinite frequency support
  of |B|^-2 in potential time. Profiles |B|^2 rational in their phase exponentials, or field data rational in exp(2 pi
  F/T_0), force azimuthality. For the annular root N(h(z)).X = g(z), h,g rational, one torus with the rank condition
  already does.
- **Two surfaces near grad(phi)** (proved, ACCEPTED) [a182afb1, 513b380a, 57c85466]. For a jointly analytic MHD branch
  from grad(phi), two angular QS tori converging to strictly nested tori of revolution force axisymmetry for small
  parameters if every n >= 2 has zero kernel for h_RR+h_R/R+h_zz-n^2 h/R^2 = 0 on the outer disk with R h_R+n^2 h = 0
  on both boundaries. This holds for any two circular sections and for a residual set of inner embeddings. Every
  n >= 2 also admits sections with a nonzero simultaneous kernel and filled vacuum fields QS to first order on both.
- **A pressure axis** (proved, ACCEPTED) [c34a9df4]. With analytic magnetic-time coordinates, a unit circular axis and
  negative definite quadratic pressure, QS levels accumulating at the axis or at a regular level on the connected
  analytic pressure branch force axial symmetry, even with varying helicity.

## 3. Vacuum rigidity and closed axes

- **A shell suffices** (exact, ACCEPTED) [ff4c5d30, f9b10ec8]. Let a smooth nonvanishing vacuum field on a connected
  open region admit a compact invariant solid torus with smooth boundary and a smooth regular invariant torus collar.
  In one joint Boozer coframe, QS on an interval or on distinct leaves accumulating at a regular collar torus forces B
  = c grad(phi) about a line throughout the region, even with varying or resonant helicities. This includes one-sided
  boundary accumulation with vacuum extension. No interior foliation is needed. In a smooth nested vacuum filling the
  same holds for distinct QS leaves shrinking to the axis if some smooth defining first integral for them has a
  nonzero finite jet there or if irrational levels are dense.

For the next results take a closed embedded magnetic orbit Gamma, a smooth real vacuum field B and a C^1 normalized
witness u parallel to B on Gamma, with grad psi = B x u. There is no initial assumption of nesting.

- **All extrema** (exact, ACCEPTED) [53423269, b43e3abd]. A strict transverse extremum of psi is impossible, including
  when W vanishes along Gamma. Allowing equality gives precisely a round orbit R = R_0, z = 0 with B = c grad(phi), u
  = partial_phi/c + L(R) partial_z, L in C^1, L(R_0) = 0 and int_{R_0}^R c L(s)/s ds of one weak sign.
- **Without an extremum** (exact, ACCEPTED) [d75bea5b, d9be3f7b]. A planar orbit is circular and the pair rotational. A
  prescribed oriented noncircular axis at unit strength admits at most 32 pair germs, at most 11 at constant curvature.
  For nonazimuthal B there is a compact tube in which Gamma is the only complete confined trajectory.
- **(N)** (exact, ACCEPTED) [2f15dd88, aaa52484]. Even definiteness of the normal Hessian at one point is impossible.
  For smooth B and C^1 u the one-point theorem is also kernel-checked in Lean with standard axioms [a221f893]. If
  W != 0 at any axis point the orbit is a circle, u a rotation and the Hessian indefinite [f27f23fa, 568b700f]. The
  global rotation theorem with Neumann uniqueness gives a second proof; it uses no version of (N).

## 4. Magnetic shear and resonant first variations

- **Compatibility** (proved, ACCEPTED) [07660800]. With normalized toroidal flux psi, alpha = theta_B - m phi_B and phi
  = phi_B, let J be volume density in (psi,alpha,phi). On a transverse QS leaf of integer iota = m with iota' != 0,
  mean_phi(J (curl B)^phi) + (p'/iota') mean_phi(partial_psi J) is constant. For each fixed large m the force-free
  (1,2m) example excludes nearby QS tori with nonzero shear of any helicity under C^1 convergence of tori up to
  reparametrization and convergence of ambient first field jets along them.
- **Formal and approximate solutions** (proved at the stated orders, ACCEPTED) [7b714b57, 0abde6c6]. Both pressure
  examples admit formal deformations to all orders with a nonzero first variation of shear on the chosen torus. For the
  force-free (4,5m) example there are smooth filled solenoidal approximations with exact trace and small negative p'
  and iota' there, with residual smaller than every power of |p'|. Exact balance off the torus remains open.
- **Flat resonant variations** (proved, ACCEPTED) [9a2eb965, a50197fe]. In a periodic cylinder with nonzero axial
  field a nonsymmetric first variation vanishing outside stays zero through simple resonances. At a zero of order n of
  m B_theta/r + k B_z, k != 0, one-sided flat branches exist for n >= 2 exactly when p_0' > 0 if p_0' != 0, and at
  constant pressure for n >= 3 exactly on the side k(m mu + k) > 0. Analytic rotational toroidal bases admit smooth
  nonaxisymmetric first variations flat at an isolated rational resonance and zero on its inner side.

## 5. Real near-axis equations with pressure and current

Use normalized toroidal flux psi = r^2/2, theta = theta_B - N phi_B, arclength l = g phi_B and n = (iota(0)-N)/g
!= 0. Write k > 0 for curvature, tau for torsion and sigma for tilt. On the Cartesian disk (x,y) = r(cos theta,
sin theta), take |B| = 1 + x + O(r^2) with zero pure y^3 coefficient. In B^flat the coefficients of dtheta and dpsi
are I = I_2 r^2 + O(r^4) and mean-zero beta. Keep real profile coefficients fixed along the axis and impose
the mean force equation. Level L tests physical order L-1. A transported addition in degree j requires constant
rational iota-N near the axis of denominator q, zero transform derivatives and angular index m with 1 <= m <= j,
m = j mod 2, q dividing m. Allow both phases [75fd8d98, b29712d1]. The following results are exact, ACCEPTED.

- **Level six.** On a connected smooth arc the Riccati equation and ten compatibility rows force constant k,tau,sigma.
  All transported additions through degree four vanish. An embedded closed axis is therefore circular [497c0ed0,
  e775be49, dca0c785, b2332274]. A definite primitive at C^6 supplies these rows [d466bd3d].
- **Level five.** Four particular identities Q_2 = C_32 = Q_3 = C_43 = 0 force the lower state algebraic over C(k)
  for real analytic moving germs [158f9204]. With all six particular rows, every smooth moving solution has
  k^2 = A + sqrt(A^2-1) cos(2 omega(l-l_0)), sigma = (d log k/dl)/omega and tau = I_2 + (1-a)A omega - omega/k^2 for
  A > 1 and a = n/omega equal to 1 or 2. The second family never closes [3a5e47e5]. Degree-one transport is
  impossible. An active quadratic pair requires the a = 1 geometry. With cubic first, the one surviving geometry never
  closes [cba99382, ad58b373]. With p_psi(0) = 0 there are exactly four moving geometries, none closing [4211353a].
- **Level four.** Let k and the clock xi be algebraically independent, with an early transported pair active. Then
  Q_2 = C_32 = Q_3 = 0 bound the transcendence degree of the differential field by three if p^2+Y^2 != 0, and on
  every real Taylor germ [c85d154f]. Adding C_43 = 0 forces both early pairs to vanish on every real Taylor germ, so
  an active pair puts k on a clock curve [f7336e11, dd58d814]. On dependent clock curves early pairs pass level four
  [2d1e44ec]. For every large m there are closed embedded nonplanar axes of m repeats solving level four with an
  active second pair at zero pressure, or an active first pair at nonzero pressure slope [bec5ac7b].

## 6. Main open questions

1. Can a nonsymmetric filled equilibrium have two angular QS tori each isolated among its angular tori, in particular
   with different helicities [f0b0d07a]? Can a transverse QH torus have nonzero magnetic shear [6b43c62c]?
2. Can a nonsymmetric collar inside a rotational QA shell be filled to a regular axis [366eb6f1]? Can the QA interval
   avoid a vacuum core [32ab7bf8]? Does a Killing field continue across a pressure torus where the local shear changes
   sign [ae364b1c]?
3. Does rotation continue across accumulating isodynamic tori [cb833b77]? Does the global rotation theorem hold for
   C^1 fields [e328d187], and with six derivatives in every rank and across pairing zeros [52f24d5f]? Is there a filled
   isodynamic equilibrium with a magnetic axis [5057053f]?
4. Can a non-axisymmetric vacuum filling have a transverse QS leaf [3c2a0e8c], including the separate QP case
   [7903ea55]? Can transverse QS leaves accumulate at a periodic axis if all smooth defining labels are flat there, in
   vacuum [719ec79c] or for analytic fields [d26e56f8]? Do two angular tori force azimuthality in the root-chart vacuum
   class with arbitrary holomorphic data [ce40b8f3]?
5. In vacuum, can a normalized pair have a noncircular closed orbit without a confinement assumption [158c4c56]? Does
   weak QS near c grad(phi) force symmetry without control of the tori [7dffb663]?
6. Can the moving level-five data at nonzero pressure slope give a closed immersed or embedded axis [b99627ae]? With k
   and the clock independent, can an early pair be active under three level-four rows [fec04cd5]?
