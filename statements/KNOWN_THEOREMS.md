# Exact quasisymmetric equilibria, known results through 23 December 2026 (round 25)

**One angular torus can occur in a nonsymmetric real-analytic filling.** Isolated examples exist with active
pressure, with nonzero force-free current and in vacuum [7a6b145b, 2c218e3f, 78db043f]. Two angular tori remain
open for independent or equal helicities, even without isolation [43164507]. An open angular interval forces
rotation for analytic B [da88e81d]. A smooth filling can lose it farther out [5a842a33].

**Angular QS throughout a smooth filling forces axisymmetry even with arbitrary isodynamic tori** [fc0f10e6].

The theorems below have referee grade *ACCEPTED* unless marked *in outline*. *Proved* denotes a written proof, *exact*
includes computations over Q and certified bounds. Bracketed identifiers locate the facts and evidence.

## Conventions

- B is the magnetic field, J = curl B, div B = 0 and J x B = grad p. Write F = |B|^2, G = B.grad F and
  W = B.(grad F x grad G). In vacuum B = grad chi locally with chi harmonic. Force-free means J = lambda B.
- A filling is smooth on a Euclidean solid torus with B != 0. Compact nested regular magnetic tori of a smooth first
  integral fill the complement of an embedded closed magnetic axis. Pressure is constant on each torus. Analyticity
  means B is real analytic in space through the axis. Nonsymmetry excludes continuous Euclidean field symmetry.
- Angular QS means nonconstant |B| = b(M theta_B - N phi_B) in joint covariant and contravariant Boozer angles,
  with coprime M,N in the positive meridian and zero-linking longitude. QA, QH and QP mean quasi-axisymmetry,
  quasi-helical and quasi-poloidal symmetry. The phase is transverse for M iota - N != 0 with iota the rotational
  transform, resonant otherwise. At resonance strength can differ between closed lines. On an isodynamic torus
  strength is constant.
- Weak QS uses a nonzero u with B x u = grad psi, div u = 0 and u.grad F = 0. A normalized vacuum witness satisfies
  div u = 0, [u,B] = 0 and u.B = 1. Then locally B x u = grad psi, u.grad F = 0 and W u = grad F x grad G.

## 1. Nonsymmetric fillings with interior selections (proved)

- **Analytic with active pressure** [d4dd018b, 7a6b145b]. For every sufficiently large positive integer m there are
  separate QA (1,0) and QH (1,2m) examples. All lines close, iota = m throughout and the phase rates are m and -m.
  Pressure has a nondegenerate transverse maximum on the axis and grad p != 0 on every regular torus. Exactly one
  pressure torus is angular in a suitably cut tube. Each example lies in smooth families of arbitrary finite rank
  at that helicity modulo rigid motions and pressure shifts, with moving boundary.
- **Analytic force-free with nonzero current** [a808ac75, 987793c5, c9eb1d1c, 2c218e3f]. Fix the smooth cutoff.
  Transverse QH occurs at (1,2m) for every sufficiently large positive integer m. At (4,5m) fix a sufficiently small
  nonzero phase parameter first and take every sufficiently large odd positive integer m. Both have iota = m
  throughout, phase rate -m and closed-line action 2 pi. A short exterior collar can be retained with no other
  angular torus, even allowing changes of foliation.
- **Resonance** [99f4cd15, 78db043f, 8f47a28f]. Near every round torus of major radius 1 and minor radius 0 < a < 1
  there are analytic vacuum examples with (1,0), iota = 0 and identity return. For small fixed a the selected torus
  can be unique across all nested labels and helicities. A smooth force-free two-strand cable realizes (1,3) with
  iota = 3 and action 4 pi, isolated in its given filling.
- **A smooth sheared QA shell** [5a842a33, ea11d2b1]. There are examples with a circular axis, a vacuum core and
  either strict sign of the outward pressure derivative in the active region. On an open QA interval both field
  components are present, grad p != 0, iota is finite and positive and shear is nonzero. The field is rotational there
  and inside. Rotation is lost with infinite-order contact at a farther pressure torus, through a closed-line band of
  any sufficiently large positive rational transform. The join is nonanalytic.

## 2. Restrictions on selected tori

- **One torus** (proved) [caa0259d]. On a regular flux torus S angular QS implies d_S F wedge d_S G = 0. A transverse
  phase gives (B x grad s).grad F = C G for a constant C on S and regular label s. A resonant phase gives G = 0,
  so finite C would force F constant. On a regular pressure torus with grad p != 0, G = 0 alone forces F constant.
- **A torus of revolution** (proved) [8115bb9a, 5b9fce30, dc78cf33]. Resonant angular QS forces B = c grad(phi) on the
  torus about its rotation axis. The rotation defect is flat there, so analytic B commutes with the rotation
  throughout. In an analytic filling transverse QA with finite transform gives a rotational trace. It forces ambient
  rotation at irrational transform, and also at nonzero shear if dp = 0 there. In smooth fields nonzero shear and
  constant pressure near S on one side give rotation on that side, for resonance and for transverse QA of finite
  transform.
- **What one torus determines** (proved) [58200248, ca589f9d, 0e1b7778]. Two analytic fields share a magnetic torus S,
  |B| on S and the oriented line class or asymptotic cycle, with collars of regular magnetic tori on the same side.
  They agree on the common connected domain if both are force-free with all lines closed, or if both are force-free
  with the same poloidal flux as a function of toroidal flux from S and iota(S) is irrational or iota'(S) != 0. With
  pressure they agree at irrational iota(S) if the pressure is the same function of that flux too. For smooth fields,
  with lambda a flux function, the difference is flat on S.
- **Closed lines and pressure** (proved) [af4b47fc]. An analytic filling with all lines closed and nonconstant pressure
  has no resonant angular torus.
- **Rotational total pressure** (proved) [ec200788, cb4014da]. In an analytic filling let p + F/2 be invariant under
  the rotations about a line on some open set and let one torus S be angular QS. B commutes with these rotations if S
  is irrational, if S is resonant, or if some line is nonclosed and p is constant. *In outline* it does whenever some
  line is nonclosed and S has finite transform, so also for sheared S.
- **A rotational field** (proved) [a6b9ce39]. Let nonvanishing analytic B commute with a rotation on a connected open
  set with dF wedge dG nonzero somewhere. Every smooth compact embedded angular magnetic torus of constant pressure
  is invariant under that rotation, even if ambient independence fails everywhere on the torus.
- **Planar lines** (proved) [f8a0624e, 9d82e1fc]. In an analytic filling let det(B,D_B B,D_B^2 B) vanish on some
  open set, D_B = B.grad. Every line is then a plane Jordan curve. A resonant angular torus forces B = c grad(phi)
  throughout. A transverse angular torus requires QA, iota = ±1, current nonzero somewhere on it and distinct
  enclosed orbits in nonparallel planes. Its lines cannot all be circles. In vacuum one angular torus suffices
  for azimuthality.
- **Finite spectra** (proved) [dbb32847, 65dbcec9]. In a nonsymmetric analytic filling an angular torus of irrational
  transform cannot have all primitive phase-generator orbits trigonometric in action time. An angular torus forces
  rotation if on an open set all lines are periodic in magnetic time with at most two positive Cartesian harmonics, or
  if p + F/2 is a quadratic polynomial there.
- **Resonance with shear** (exact) [63f3e5d1]. In a nonsymmetric analytic filling with nonconstant pressure take
  a resonant angular torus of nonzero shear. In joint Boozer angles write Z = exp(i x) for its primitive phase x
  and V = exp(i t) for a unimodular complement. Suppose P = |B|^(2/k), k a positive integer, has Laurent support
  in one finite box in Z,V on a collar. Let d and D be the central and maximum absolute Z degrees. If r counts
  distinct points of C* where dZ/(Z P_0^k) has nonzero residue for the central trace P_0, then D >= d+r and r >= 2.
- **Vacuum** (proved) [d01b8151, d67c0230]. A reversing plane reflection preserving a compact invariant solid torus
  of a nonvanishing vacuum field forces identity return and excludes angular leaves with M(M iota - N) != 0.
  With or without a mirror, on a transverse angular boundary with one potential section circle and vacuum extension
  across it, B.D_B nu < 0 at every strength maximum for outward unit normal nu. This includes QP.

## 3. Two-surface test and sums

- **Near grad(phi)** (proved) [a182afb1, 2edd558b, fa467271]. Take a jointly analytic MHD branch from grad(phi)
  near a closed solid of revolution. Let two angular tori converge in C^1 to strictly nested tori of revolution
  along positive parameters tending to zero, with equilibrium through the moving outer solid. The branch is
  axisymmetric for small parameters if for every n >= 2 the kernel of h_RR+h_R/R+h_zz-n^2 h/R^2 = 0 on the outer
  disk with R h_R+n^2 h = 0 on both boundaries is zero. This holds for two circular sections and for a residual
  set of smooth inner embeddings at each fixed smooth outer disk.
- **Sums** (proved) [98073751, b25b1859]. If (B_1,u) and (B_2,u) are weakly QS with B_i.u constant on surfaces and
  u.grad|B_1+B_2| = 0, u is Killing wherever B_1,B_2,u are independent. Let L = J_1(kr) e_theta + J_0(kr) e_z and let
  P_1,P_2 solve curl P = k P, k != 0, with different screw symmetries about the axis of L. For b != 0 and small nonzero
  amplitudes b L + e_1 P_1 + e_2 P_2 is not weakly QS, unless one P_i is a combination of d_x L and d_y L.

## 4. Rotation on intervals and fillings

- **Smooth filling** (exact) [9bf982ee, fc0f10e6]. Suppose every regular torus is angular or isodynamic. Even with
  separately supplied phases, the axis is a circle. Rotations about its normal through its center preserve
  B and every given torus. The helicity on varying leaves is ±(1,0). Constant profiles admit the same choice.
  Pressure may be nonmonotone or constant throughout. For J = lambda B the multiplier is a smooth flux profile on
  the regular interval.
- **Lean** [fc0f10e6]. This theorem is proved in Lean 4 with Mathlib from the standard axioms, with Boozer angles, a
  coprime pair and a smooth, possibly constant profile assumed on every torus. Constancy of pressure on each torus is
  derived there. The version with angles on the varying tori only is covered on paper. No external kernel has given a
  verdict yet.
- **Closed-line shells** (proved) [7fddd6ff]. On a smooth force-free shell of closed lines with one common value of the
  integral of |B| dl let every torus be angular QS at one helicity. If the lines on each torus are congruent as curves
  parametrized by that integral, for example circles, B commutes with a rotation, which is the QS generator up to sign.
- **Isodynamic leaves** (proved) [df0ad718, cb833b77, 0eb11dc3, 32de7932]. In any filling, even without QS, strength
  varies on every sufficiently small torus. Analytic isodynamic collars do exist. On a connected smooth regular collar
  with leafwise pressure and all tori angular or isodynamic, one rotation preserving B and each given torus on an open
  subinterval preserves both throughout. On a torus of an axisymmetric field where F and its first two transverse
  derivatives are constant, the azimuthal advance per poloidal turn has nonzero flux derivative.
- **Selections shrinking to the axis** (proved) [678feb40]. In a filling let angular tori S_i with any helicities
  shrink to the axis. Then |B| = B_0 on the axis. If the axis curvature has no zero, the helicity is ±(1,SL) for large
  i, SL the Frenet self-linking number. If it has a zero, the least distance of S_i from the axis is O of the squared
  largest one.
- **Every leaf angular** (proved) [5a3f3149, 41bcef7b]. In a smooth angular filling K = N partial_theta + M partial_phi
  in joint angles extends as a free smooth circle action, with grad Psi = B x K and B.K nonzero on the axis.
  For analytic B, an open resonant interval, resonance everywhere, G identically zero and ambient dF wedge dG
  identically zero are equivalent. Each implies B = c grad(phi) for a nonzero constant c.
- **Finite differentiability** (exact) [606ceaad]. With angular QS on every torus and B and the regular label in C^r,
  r = 520 suffices for global rotation. With r = 64, or r = 6 in transverse Hessian rank zero or two of Psi, the
  axis is a circle and K equals the unit rotation near it and on the adjoining component of B.K != 0.
- **Analytic fillings** (exact) [da88e81d, 90812a34]. An interior angular interval forces one rotation field to
  commute with B throughout and equal the primitive generator up to sign on that interval. Infinitely many angular
  tori in a compact subsolid force a rotation preserving B and all given tori if some line is nonclosed, pressure
  varies or infinitely many selections are resonant.
- **Vacuum collars** (exact) [ff4c5d30]. A nonvanishing vacuum field near a compact invariant solid torus with
  smooth boundary is c grad(phi) throughout the connected region if a smooth regular invariant torus collar has
  angular QS in one joint coframe on an interval or accumulating at a regular collar torus. Helicity may vary.
  No interior foliation is required.

## 5. Vacuum axes

Take a smooth vacuum field B with a closed embedded orbit and a normalized C^1 witness u parallel to B on it.

- **(N)** (exact) [2f15dd88, a221f893]. For grad psi = B x u, the normal Hessian of psi is nowhere definite on the
  orbit. If W != 0 at one point, the orbit is round, u a rotation and the Hessian indefinite [e3a277c0, f27f23fa,
  568b700f]. The one-point form of (N) is proved in Lean. Its optional independent replay failed on resources
  [a221f893].

## 6. Near-axis equations

Use toroidal flux psi = r^2/2, theta = theta_B - N phi_B, arclength l = g phi_B, D = d/dl, n = (iota(0)-N)/g, curvature
k > 0, torsion tau and tilt sigma. Take |B| = 1 + r cos theta + O(r^2) with zero pure (r sin theta)^3 coefficient, I =
I_2 r^2 + O(r^4), mean-zero radial covariant beta, fixed real profile jets and mean force balance. Physical order L-1
is level L. Transport is the part of beta that depends on l [b29712d1]. A conic axis has k^2 = A + sqrt(A^2-1) cos(2
omega(l-l_0)), sigma = (D log k)/omega and tau = J - omega/k^2 with A > 1. Suppose n != 0 until the last entry.

- **Order five** (exact) [497c0ed0, e775be49, dca0c785, b2332274]. With constant transform under transport the rows
  through this order on a smooth connected arc force constant k, tau, sigma. An embedded closed axis is circular.
- **Order four** (exact) [3a5e47e5, cba99382, 95acf1bb]. Without transport moving solutions are conic with a = n/omega
  = 1 or 2, and those with a = 2 never close. A solution of order four need not extend: with nonzero transform
  derivative and transport of degree two there is a two-parameter family of conic solutions. Off two curves in it the
  next radial equation has no periodic solution. It has a closed embedded member there (numerical, to 1e-30).
- **Order three** (exact) [546a5444, 9e35a10e, 83053b3a, c4d6fbbe]. If k^2(1+sigma^2)+1/k^2 is constant and beta
  independent of l, every solution is conic or has constant k, tau, sigma, even on an arc. Closed embedded conic axes
  exist, also force-free. In vacuum there is a periodic conic solution with nonconstant k. It has no deformation, and
  its axis does not close.
- **Closure of conic axes** (exact) [a5603fac, f8a44881, 2210cf4d]. Successive normals at curvature extrema are never
  parallel. The axis closes exactly if they meet at an angle in pi Q. Both quantities are read from one solution of
  U_xx + U_x/x + sinh U = 0. On the order-four conics with a = 1 infinitely many meetings exist. No angle in pi Q is
  known.
- **Zero transform** (exact) [5a853e9a, 93b789fa]. If n = 0, a closed axis with k > 0 is a circle already at order
  three, with constant sigma, and solutions of order four are axisymmetric through that order.

## 7. Main open questions

1. Can a nonsymmetric analytic filling have two angular tori with independent or equal helicities [43164507], or one
   angular torus of nonzero shear [2baabc0b]? In smooth nonsymmetric fillings can two be isolated [f0b0d07a],
   or can transverse QH coexist with shear [6b43c62c]?
2. Can a nonsymmetric collar inside a rotational QA shell be filled to a regular axis [366eb6f1]? Is a force-free
   closed-line QS shell whose lines change shape along each torus possible [118c0c49]? Does a Killing field continue
   across a pressure torus where local shear changes sign [ae364b1c]?
3. On a smooth collar of angular or isodynamic tori, can one isodynamic torus of revolution force rotation [d38432cd]?
   Does global angular rigidity hold for C^1 fields [e328d187]?
4. Can a nonsymmetric vacuum filling have an angular leaf with M(M iota-N) != 0 [3c2a0e8c], or a QP leaf [7903ea55]?
   Let an analytic force-free field with closed lines near a closed line be weakly QS, psi with a strict minimum on
   it, and B.u and dF not zero on levels shrinking to it. Must B.u be a function of psi [094fd9d0]? This decides
   transverse selections accumulating only at the axis [d26e56f8].
5. Does weak QS near c grad(phi) force symmetry without control of the tori [7dffb663]? Is a weakly QS sum of two
   symmetric fields with the same constant lambda, zero included, itself symmetric [ac7eafbe]?
6. Can moving order-four data at nonzero pressure slope for which the next radial equation is solvable give a closed
   axis [b99627ae]? Is every periodic order-three solution with beta independent of l and nonconstant k conic
   [9a4bf626]? Is there one in vacuum besides the known one [6c32f132]?
