# Exact quasisymmetric equilibria, known results through 18 December 2026 (round 24)

**One angular torus can occur in a nonsymmetric real-analytic filling.** Isolated examples exist with active
pressure, with nonzero force-free current and in vacuum [7a6b145b, 2c218e3f, 78db043f]. Two angular tori remain
open for independent or equal helicities, even without isolation [43164507]. An open angular interval forces
rotation for analytic B [da88e81d]. A smooth filling can lose it farther out [5a842a33].

**Angular QS throughout a smooth filling forces axisymmetry even with arbitrary isodynamic tori** [fc0f10e6].

The theorems below have referee grade *ACCEPTED*. *Proved* denotes a written proof, *exact* includes computations
over Q and certified bounds. Bracketed identifiers locate the facts and evidence. Formal checks are separate.

## Conventions

- B is the magnetic field, J = curl B, div B = 0 and J x B = grad p. Write F = |B|^2, G = B.grad F and
  W = B.(grad F x grad G). In vacuum B = grad chi locally with chi harmonic.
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
  at that helicity modulo rigid motions and pressure shifts, with moving boundary. After restricting parameters,
  B and p are spatially analytic near a closed filled tube for each member.
- **Analytic force-free with nonzero current** [a808ac75, 987793c5, c9eb1d1c, 2c218e3f]. Fix the smooth cutoff.
  Transverse QH occurs at (1,2m) for every sufficiently large positive integer m. At (4,5m) fix a sufficiently small
  nonzero phase parameter first and take every sufficiently large odd positive integer m. Both have iota = m
  throughout, phase rate -m and closed-line action 2 pi. A short exterior collar can be retained with no other
  angular torus, even allowing changes of foliation.
- **Resonance** [99f4cd15, 78db043f, 8f47a28f]. Near every round torus of major radius 1 and minor radius 0 < a < 1
  there are analytic vacuum examples with (1,0), iota = 0 and identity return. For small fixed a the selected torus
  can be unique across all nested labels and helicities. A smooth force-free two-strand cable realizes (1,3) with
  iota = 3 and action 4 pi, isolated in its given filling.
- **A smooth sheared QA shell** [5a842a33, ea11d2b1, 9e00924f]. There are examples with a circular axis, a vacuum
  core and either strict sign of the outward pressure derivative in the active region. On an open QA interval
  both field components are present, grad p != 0, iota is finite and positive and shear is nonzero. Rotation is lost
  with infinite-order contact at a farther pressure torus, through a closed-line band of any sufficiently large
  positive rational transform. The join is nonanalytic.

## 2. Restrictions on selected tori

- **One torus** (proved) [caa0259d]. On a regular flux torus S angular QS implies d_S F wedge d_S G = 0. A transverse
  phase gives (B x grad s).grad F = C G for a constant C on S and regular label s. A resonant phase gives G = 0,
  so finite C would force F constant. On a regular pressure torus with grad p != 0, G = 0 alone forces F constant.
- **A torus of revolution** (proved) [8115bb9a, 5b9fce30]. Resonant angular QS forces B = c grad(phi) on the torus
  about its rotation axis. The rotation defect is flat there, so analytic B commutes with the rotation throughout.
  In an analytic filling transverse QA with finite transform gives a rotational trace. It forces ambient rotation
  at irrational transform, and also at nonzero shear if dp = 0 there.
- **A rotational field** (proved) [a6b9ce39]. Let nonvanishing analytic B commute with a rotation on a connected open
  set with dF wedge dG nonzero somewhere. Every smooth compact embedded angular magnetic torus of constant pressure
  is invariant under that rotation, even if ambient independence fails everywhere on the torus.
- **Planar lines** (proved) [f8a0624e, 9d82e1fc]. In an analytic filling let det(B,D_B B,D_B^2 B) vanish on some
  open set, D_B = B.grad. Every line is then a plane Jordan curve. A resonant angular torus forces B = c grad(phi)
  throughout. A transverse angular torus requires QA, iota = ±1, current nonzero somewhere on it and distinct
  enclosed orbits in nonparallel planes. Its lines cannot all be circles. In vacuum one angular torus suffices
  for azimuthality.
- **Finite spectra** (proved) [dbb32847]. In a nonsymmetric analytic filling an angular torus of irrational transform
  cannot have all primitive phase-generator orbits trigonometric in action time, even with separate finite cutoffs.
- **Resonance with shear** (exact) [63f3e5d1]. In a nonsymmetric analytic filling with nonconstant pressure take
  a resonant angular torus of nonzero shear. In joint Boozer angles write Z = exp(i x) for its primitive phase x
  and V = exp(i t) for a unimodular complement. Suppose P = |B|^(2/k), k a positive integer, has Laurent support
  in one finite box in Z,V on a collar. Let d and D be the central and maximum absolute Z degrees. If r counts
  distinct points of C* where dZ/(Z P_0^k) has nonzero residue for the central trace P_0, then D >= d+r and r >= 2.
  For k = 1 with all central zeros simple, D >= 3d.
- **Vacuum** (proved) [d01b8151, d67c0230]. A reversing plane reflection preserving a compact invariant solid torus
  of a nonvanishing vacuum field forces identity return and excludes angular leaves with M(M iota - N) != 0.
  With or without a mirror, on a transverse angular boundary with one potential section circle and vacuum extension
  across it, B.D_B nu < 0 at every strength maximum for outward unit normal nu. This includes QP.
- **Integer transform with shear** (proved) [07660800]. Use normalized toroidal flux psi, alpha = theta_B - m phi_B
  and phi = phi_B, with volume density L in (psi,alpha,phi). On a transverse angular torus of integer iota = m with
  iota' != 0, mean_phi(L J^phi) + (p'/iota') mean_phi(partial_psi L) is constant. At fixed large m the force-free
  (1,2m) example excludes nearby angular tori with shear under C^1 convergence of tori up to reparametrization and
  convergence of ambient first field jets along them.
- **Deformations** (proved at the stated orders) [7b714b57, 0abde6c6]. Both pressure examples admit all-order formal
  deformations with nonzero first variation of shear at the selected level. For force-free (4,5m) there are smooth
  filled solenoidal approximations with exact trace, small negative p' and iota' there and force residual smaller
  than every power of |p'|. Exact balance off the torus remains open.

## 3. Two-surface tests

**Near grad(phi)** (proved) [a182afb1, 2edd558b, fa467271, 513b380a]. Take a jointly analytic MHD branch from grad(phi)
near a closed solid of revolution. Let two angular tori converge in C^1 to strictly nested tori of revolution
along positive parameters tending to zero, with equilibrium through the moving outer solid. The branch is
axisymmetric for small parameters if for every n >= 2 the kernel of h_RR+h_R/R+h_zz-n^2 h/R^2 = 0 on the outer
disk with R h_R+n^2 h = 0 on both boundaries is zero. This holds for two circular sections and for a residual
set of smooth inner embeddings at each fixed smooth outer disk. Every n >= 2 also admits sections with nonzero
kernel and filled vacuum fields QS to first order on both.

For the next two tests use an embedded one-turn product on the closed unit disk y with cylindrical frame at tau.
Let t = m tau for a positive integer m, U,Z have period 2 pi in t and R(t) be planar rotation. Set V = X_tau,
h = |V|^2, X = e_R + epsilon (e_R,-e_z) U + m epsilon^2 e_phi Z, epsilon = sigma kappa, m^2 epsilon^2 = kappa.

- **Pressure** (exact) [6d354fd3, 0964d8c5]. Put f = (h-1)/(2 kappa), S = mean_t f and B = a(S)V/h. Use S spacing
  even on pressure plateaus. Select the outer boundary and any interior regular S level.
  Require det(V,X_1,X_2)/h and V.X_i/(m epsilon^2 h) + c P S_i independent of t, with i a Cartesian label index,
  P the centered time primitive of f-S and c = (log a^2)'(S)/(1+2 kappa S). Write U = d + R(t)(y+Y) with d small
  and constant, mean_t Z = 0, mean_t Y equal to y times a harmonic scalar and the (1,1) coefficient of y.Y in
  (arg y,t) zero at the boundary. As sigma,kappa decrease to zero take smooth convergence U -> R(t)y, Z -> 0
  and a -> a_0 > 0 near the profile interval. Let d log(a_0(r^2/2)^2)/d log r be nondecreasing with values in
  [0,0.63]. Angular QS at both levels with common helicity forces vertical rotation of B and the S levels for
  small parameters. Arbitrary helicities suffice at C^2000 size O(sigma^(1/3) log^598(1/sigma)) of (U-R(t)y,Z).
- **Force-free** (proved) [175b00be]. Take B = V/h with det(V,X_1,X_2)/h and V.X_i/h independent of t. Assume
  mean_t R(-t)U = y, mean_t Z = 0, sigma/u -> b > 0, kappa = O(u), U = R(t)y + O(u), Z = O(u) and joint
  analyticity in scaled variables and parameters through u = 0. Two angular tori with nested smooth Jordan sections
  in a compact interior subdisk force vertical rotation of B and both selections, both transverse QA, for small u > 0.

## 4. Rotation on intervals and fillings

- **Smooth filling** (exact) [9bf982ee, fc0f10e6, 8ecf4f4c]. Suppose every regular torus is angular or isodynamic.
  Even with separately supplied phases, the axis is a circle. Rotations about its normal through its center preserve
  B and every given torus. The helicity on varying leaves is ±(1,0). Constant profiles admit the same choice.
  Pressure may be nonmonotone or constant throughout. For J = lambda B the multiplier is a smooth flux profile on
  the regular interval.
- **Isodynamic leaves** (proved) [df0ad718, cb833b77, 0eb11dc3]. In any filling, even without QS, strength varies
  on every sufficiently small torus. Analytic isodynamic collars do exist. On a connected smooth regular collar
  with leafwise pressure and all tori angular or isodynamic, one rotation preserving B and each given torus on an
  open subinterval preserves both throughout, even if the starting interval is wholly isodynamic.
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
  No interior foliation is required. In a filling, accumulation at the axis suffices if some smooth defining first
  integral has a nonzero finite jet there or irrational levels are dense.

## 5. Vacuum axes and formal checks

Take a smooth vacuum field B with a closed embedded orbit and a normalized C^1 witness u parallel to B on it.

- **(N)** (exact) [2f15dd88, a221f893]. For grad psi = B x u, the normal Hessian of psi is nowhere definite on the orbit.
  If W != 0 at one point, the orbit is round, u a rotation and the Hessian indefinite [e3a277c0, f27f23fa, 568b700f].
- **Resonant axis** (proved) [c6388bb6]. Let s be a smooth first integral critical and zero on the orbit with definite
  normal Hessian. For psi = Lambda(s) with Lambda'(0) = 0, locally B = c grad(phi), u = partial_phi/c and psi is constant.
- **All extrema** (exact) [53423269, b43e3abd]. Strict transverse extrema are impossible even for W zero along the
  orbit. Allowing equality gives exactly a round orbit R = R_0, z = 0 with B = c grad(phi), c != 0,
  u = partial_phi/c + L(R) partial_z, L in C^1, L(R_0) = 0 and int_{R_0}^R c L(s)/s ds of one weak sign.

The one-point theorem (N) passed the ordinary Lean kernel and axiom checks. The optional comparator matched the
statement and axiom whitelist but failed independent replay [a221f893]. For the smooth filling theorem with
varying strength on every regular leaf, the last merged Lean audit verified 32 of 44 proofs and 34 of 44 witnesses.
The public theorem still has 25 named open dependencies. The combined build, final integrated check and pressure
comparator remain pending [9bf982ee]. The smooth isodynamic extension is separate.

## 6. Near-axis pressure equations

Use toroidal flux psi = r^2/2, theta = theta_B - N phi_B, arclength l = g phi_B, D = d/dl, n = (iota(0)-N)/g != 0,
curvature k > 0, torsion tau and tilt sigma. Take |B| = 1 + r cos theta + O(r^2) with zero pure (r sin theta)^3
coefficient, I = I_2 r^2 + O(r^4), mean-zero radial covariant beta, fixed real profile jets and mean force balance.
At level L test through physical order L-1. Transport in beta of degree j <= L-2 requires constant rational iota-N
of denominator q and angular frequency m <= j of the same parity, m positive and divisible by q [b29712d1].

- **Level six** (exact) [497c0ed0, e775be49, dca0c785, b2332274]. Riccati and ten compatibility rows on a smooth
  connected arc force constant k,tau,sigma and zero transport through degree four. An embedded closed axis is circular.
- **Level five** (exact) [3a5e47e5]. With beta independent of l, moving smooth solutions of the six rows have
  k^2 = A + sqrt(A^2-1) cos(2 omega(l-l_0)), sigma = (D log k)/omega and tau = I_2 + (1-a)A omega - omega/k^2,
  where A > 1 and a = n/omega equals 1 or 2. The second family never closes.
- **Level four** (exact) [c85d154f, f7336e11]. Set x = -n sigma, P = D log k + x, Y = tau-I_2+n/k^2, xi = exp(i n l).
  On a real Taylor germ with k and xi algebraically independent, Riccati and Q_2 = C_32 = Q_3 = 0 with an active first
  or second pair bound the transcendence degree of the differential field generated by k,xi,x,P,Y over C by three.
  P^2+Y^2 = 0 would put k^2 in C(xi^2). Adding C_43 = 0 excludes both early pairs.

## 7. Main open questions

1. Can a nonsymmetric analytic filling have two angular tori with independent or equal helicities [43164507], or one
   angular torus of nonzero shear [2baabc0b]? In smooth nonsymmetric fillings can two be isolated [f0b0d07a],
   or can transverse QH coexist with shear [6b43c62c]?
2. Can a nonsymmetric collar inside a rotational QA shell be filled to a regular axis [366eb6f1]? Can the QA interval
   avoid a vacuum core [32ab7bf8]? Does a Killing field continue across a pressure torus where local shear changes
   sign [ae364b1c]?
3. On a smooth collar of angular or isodynamic tori, can one isodynamic torus of revolution force rotation [d38432cd]?
   Does global angular rigidity hold for C^1 fields [e328d187], or with six derivatives across all ranks and pairing
   zeros [52f24d5f]?
4. Can a nonsymmetric vacuum filling have an angular leaf with M(M iota-N) != 0 [3c2a0e8c], or a QP leaf
   [7903ea55]? Can transverse selections accumulate only at the axis with every smooth defining label flat there,
   in vacuum [719ec79c] or for analytic fields at constant pressure with all lines closed [d26e56f8]?
5. In vacuum, can a normalized pair have a noncircular closed orbit without a confinement assumption [158c4c56]? Does
   weak QS near c grad(phi) force symmetry without control of the tori [7dffb663]?
6. Can moving level-five data at nonzero pressure slope give a closed immersed or embedded axis [b99627ae]? With
   independent k,xi and x,P,Y algebraic over C(k,xi), can the three level-four rows allow early transport [fec04cd5]?
