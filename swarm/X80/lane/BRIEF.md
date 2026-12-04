# X80: the area condition for quasisymmetric vacuum fields on flat tubes

The problem below is open. Work on it as described in RULES.md.

## The problem

### Quasisymmetric vacuum fields on flat tubes: the area condition

*Motivation (one sentence, not part of the statement):* question A asks whether flatness forces the symmetry field
of a quasisymmetric vacuum field around an elliptic axis to preserve the area of every flux torus, one scalar
condition that for flat metrics is equivalent to the symmetry field being a Killing field.

Everything is real-analytic. $(M,g)$ is an oriented Riemannian 3-manifold ($g$ positive definite) with volume form
$\mu$, gradient $\operatorname{grad}$, divergence $\operatorname{div}$, Lie derivative $\mathcal L$, and
$v^\flat=g(v,\cdot)$, $|v|^2=g(v,v)$.

**Flat QS vacuum tubes.** A *flat QS vacuum tube* is $(M,g,B,u,\Gamma)$ with:

1. *Vacuum field.* $B$ is a vector field on $M$ with $dB^\flat=0$ and $\operatorname{div}B=0$ (locally
   $B=\operatorname{grad}\chi$ with $\chi$ harmonic).
2. *Normalised symmetry field.* $u$ is a vector field on $M$ with $\operatorname{div}u=0$, $[u,B]=0$ and $g(u,B)=1$.
   (Then $(\mathcal L_u g)(B,\cdot)=0$ and $u(|B|^2)=0$.)
3. *Axis.* $\Gamma\subset M$ is an embedded circle; $B\neq0$ on $\Gamma$, and $B$ and $u$ are tangent to $\Gamma$.
4. *Rank two on the axis.* With $F=|B|^2$, $G=B(F)$ and $W=\mu(\operatorname{grad}F,\operatorname{grad}G,B)$:
   $W\neq0$ on $\Gamma$.
5. *Closed fibres.* Every orbit of $u$ is a closed curve.
6. *Elliptic axis.* By 1-3 the 1-form $\mu(B,u,\cdot)$ is closed and vanishes at the points of $\Gamma$, so on a
   neighbourhood of $\Gamma$ it equals $d\psi$ for a function $\psi$, unique up to a constant. At every point of
   $\Gamma$ the Hessian of $\psi$, restricted to a plane transverse to $\Gamma$, is definite.
7. *Flat.* The Riemann curvature tensor of $g$ vanishes. ($g$ need not be the metric of a domain in $\mathbb R^3$:
   its holonomy around $\Gamma$ may be nontrivial. For instance, a helically symmetric harmonic field in
   $\mathbb R^3$ can have an elliptic helical field line with $W\neq0$; a tubular neighbourhood of that line, divided
   by the translation that maps the helix to itself after one turn, is a flat QS vacuum tube on which $u$ is a
   Killing field.)

Near $\Gamma$ the level sets of $\psi$ other than $\Gamma$ are compact tori, invariant under the flows of $B$ and $u$:
the flux tori. On them $u$ and $B$ are tangent and independent, and the parallelogram they span has area
$(|u|^2|B|^2-1)^{1/2}$ in the metric that $g$ induces on the torus.

**Question A (the area condition).** Does every flat QS vacuum tube satisfy $u(|u|^2)=0$ on a neighbourhood of
$\Gamma$? Equivalently (since $u(|B|^2)=0$ and $[u,B]=0$): does the flow of $u$ preserve the area form that $g$
induces on every flux torus near $\Gamma$?

**Question B (the off-diagonal strain).** Does every flat QS vacuum tube with
$(\mathcal L_u g)(u,\operatorname{grad}\psi)=0$ on a neighbourhood of $\Gamma$ have $\mathcal L_u g=0$ ($u$ a Killing
field of $g$) on a neighbourhood of $\Gamma$?

**Answers.** For each question: a proof, or a flat QS vacuum tube for which the conclusion fails (explicit, or with
a rigorous existence proof), saying whether its metric is that of a domain in $\mathbb R^3$.

## Known results

Known results and open questions on the larger problem this question belongs to, verbatim (as of 3 December
2026). Terms such as "levels" and "stages" there are the project's; the statement above is self-contained.

### Known results and open questions on exact quasisymmetric equilibria

State of 3 December 2026, after round 15. What is marked proved or exact below is known: use it and cite it, do not
re-prove it. The main open questions are in Section 6. Ids in brackets are for the referee; you need not use them.

**Evidence.** *proved*: a written proof; *exact*: an exact computation (over Q, or a certificate). Then a referee's
grade: *ACCEPTED* (checked in full) or *in outline* (argument checked, routine parts not written); no grade means
unrefereed. *CLAIM*: not checked independently (includes computer algebra modulo primes and results on parameter
slices). *numerical*, *heuristic*. "Given X": the implication is proved; X is open.

#### Conventions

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

#### 1. What exists

- Exact non-symmetric toroidal equilibria (Landreman; Issan et al.; vacuum: López, Sengupta et al.) (published)
  [8c2d990e]. None tested is QS: López's field, Landreman's iota = 2 family and its asymmetric extension, and the
  field-period families of Issan et al. are not even (W); Landreman's sheared family, the complex-phase family of Issan
  et al. and Sengupta et al.'s fields have |B| varying along the axis, which QS excludes (Sec. 2), and the first two
  have no (W) generator C^1 up to the axis (proved and exact, ACCEPTED, for these families) [2e5d241d, 796115d9].
  Gómez-Serrano, Liehr and Taylor: the straight seed is (W) with a non-Killing generator, QS only if its twist is
  uniform (exact, ACCEPTED); the bent branch is not QS for large N (in outline) [2e5d241d].
- Exact QS fields that are no answer: helical equilibria; the sheared theta-pinch (isodynamic, open lines) (exact)
  [fd225ecb].
- Non-Killing u locally. Without force balance: fields with a non-Killing u, div u = 0, [u, B] = 0, S_u B = 0 and |B|
  varying on the surfaces (proved, ACCEPTED) [20072a76]. In vacuum and with pressure: exact analytic QS germs with
  non-Killing u and translation-invariant B, all in dF ^ dG = 0 (exact, ACCEPTED) [93d5fe31]. So a proof must use force
  balance and exclude the rank-one set.
- Other metrics. In R^{2,1} (or complex-valued on a real tube) a Killing pair has an elliptic closed axis [1120cdc4].
  For every closed curve and elliptic near-axis data on it (Sec. 3), a positive-definite curved metric on a tube,
  matching the curve along its core, carries a non-Killing normalised QS harmonic field with Ric(B, B) = 0 [3ce08a68].
  Both proved, ACCEPTED: a proof near an axis must use that the metric is Euclidean, beyond the scalar Bochner identity.
  Ric(B, B) = 0 and scalar curvature 0 together are not enough either, also with magnetic shear and with pressure
  (proved, in outline) [3533ee53].
- Truncations have spurious solutions: non-symmetric stage-10 vacuum jets arbitrarily close to symmetric ones,
  non-symmetric only in their top orders (exact, ACCEPTED) [226f63e0]; a real, elliptic, stellarator-symmetric,
  non-Killing solution of the near-axis levels <= 4 (Sec. 3) that fails level 5 (exact, ACCEPTED) [42a45e8c].

#### 2. Unconditional nonexistence and rigidity

- Degenerate branches. (a) QS with grad p != 0 and |B| constant along closed lines is isodynamic; none exists around a
  regular axis (proved, unrefereed) [bde114cd]. (b) A vacuum field with B.grad|B| = 0 on a connected open set is
  symmetric [edee85c6]; so is an analytic equilibrium with B.grad|B| = 0 and closed curved lines [c8f41894]. (c) A
  non-degenerate elliptic zero-field axis (|B| not constant on the surfaces) is a round circle, and the field is
  axisymmetric if analytic [fc1ac294]. (d) J.B = 0 is impossible with nested regular pressure tori around a closed curve
  with B != 0; no QS assumed [de2cb6c8]. (e) In a C^1 equilibrium on nested tori, symmetric shells of different symmetry
  are separated by an open set with B = 0 [88a3983a]. (b)-(e) proved, ACCEPTED.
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
- Orbits of u. An analytic QS equilibrium with u.B != 0, |B| not constant along lines and compact tori is axisymmetric
  if the u-orbits lie in parallel planes [56696956]; with a dense set of tori carrying dense lines, also if they lie on
  concentric spheres [56696956] or are trigonometric curves of degree <= 2 [68ab61b5]. Solutions equivariant under a
  homothety or a spiral similarity have no compact flux surface [a2f1e8ff]. All proved, ACCEPTED.
- The circle action and the bundle form (pressure). On a shell of pressure tori with |B| nonconstant on a dense set, a
  (W) generator u has closed orbits of one period T(p) on each torus; K = T u/(2 pi) is a free circle action with
  annulus quotient. Under the full system curl B = -u - D(p) B, B.u = C(p): L_K B^flat = 0 and D = C' + C (log T)'
  [cd3e43ce]. Such an equilibrium is planar data on the quotient plus a fibre-periodic metric g with vol_g = dt ^ omega
  and g(B, .) = a + F dt; every positive such g solves the equations for g, and K is Killing iff g does not depend on
  the fibre angle [bfb4fc4c]. For a Euclidean one with F = B.K != 0 and |B| nonconstant on dense tori: K is Killing iff
  K preserves the area of every torus, iff K(|K|^2) = 0, iff (P' != 0) |J| is constant along K-orbits [6628b8e7]. All
  proved, ACCEPTED. On an analytic filled tube with F != 0 on its curved core, area preservation and the one meridional
  Codazzi equation force K Killing (proved, in outline) [6bac4c5a].
- Finite type. Vacuum QS germs on U with S_u != 0, off an umbilic locus, are determined by their 5-jet (proved, in
  outline) [b3921fdc]; with pressure and free profiles this fails (proved, in outline) [b43c8219].
- Near symmetric solutions. A QS germ (vacuum or MHS) whose jet at a point of U is close to that of a symmetric solution
  meeting an explicit rank condition is symmetric [795c032a]. An analytic equilibrium whose jet at one point is close to
  that of Solov'ev's equilibrium (c = 2) or of a generic analytic tokamak-like one is symmetric, about a rotation axis
  if it has a compact regular pressure surface [bc834f11, 2abeef12]. All proved, ACCEPTED. Every positive Solov'ev
  equilibrium psi = a(R^2 - R0^2)^2 + c R^2 z^2 (a, c, R0 > 0, I != 0 constant) meets the rank condition arbitrarily
  close to its axis, so the same holds near it (exact, ACCEPTED) [b7775a90]. Formal QS families through any Solov'ev
  equilibrium stay axisymmetric (proved, in outline) [95164b5b]. Class T: axisymmetric analytic Grad-Shafranov
  equilibria with a circular magnetic axis, I(0) != 0, P'(0) != 0 and definite axis Hessian. A member meets the rank
  condition at some stage iff it does at stage 15 next to its axis, iff it carries no analytic non-Killing germ of V(B)
  = {v : div v = 0, (sym Dv) B = 0} (proved, in outline) [54ffed61].
- Near the toroidal vacuum c grad(phi). For each solid torus of revolution there is a C^80-neighbourhood of embeddings
  in which a nonzero vacuum field tangent to the boundary and QS ((W) suffices) on a boundary collar is c grad(phi) on a
  solid of revolution; no axis or analyticity assumed (proved, in outline) [3a5d9eb7]. No analytic family of vacuum QS
  fields with elliptic closed axes starts at an axisymmetric field (exact, ACCEPTED) [eb26a91d]. With pressure: analytic
  QS branches from c grad(phi) are axisymmetric, and a nearby QS equilibrium deviates mainly by an axisymmetric poloidal
  field (proved, in outline) [fff33442, 89b7aa3e].

#### 3. Vacuum fields with a closed elliptic axis

(N): no vacuum field with a normalised witness u near a closed embedded curve Gamma, B != 0 tangent to Gamma, u || B on
Gamma, Gamma elliptic. (N_sigma): the same with stellarator symmetry. A Killing u would be a rotation and psi would have
no strict extremum, so (N) says: u must be Killing. Proved on the classes below, open in general [2f15dd88].

W is constant on Gamma; below W != 0 there. Then H = h(F, G), W = w(F, G) near Gamma for analytic h, w; with |B| = 1 on
Gamma, Gamma is elliptic iff h_F < 0. Level n: these identities to order n - 1 and n - 2 in the distance from Gamma, a
system of ODEs for the axis data (curvature, torsion, normal Hessian of chi) with the Taylor constants of h, w. Killing
solutions have helical axes. An elliptic axis with W != 0 is not:
- planar; and it has -h_F <= <tau/kappa^2>^2/<kappa^-4>, <.> the mean over Gamma (proved, ACCEPTED) [4e61c220];
- of constant curvature on an arc (exact, ACCEPTED) [9a2c8571]; with zero normal Hessian of chi on an arc (proved,
  ACCEPTED) [5c076437];
- in bound-free H^4-neighbourhoods (nothing assumed on the field or the constants) of noncircular analytic closed curves
  on a sphere (exact, ACCEPTED) [545314ce], of noncircular curves with kappa > 0 and tau = (Phi(kappa))' under a
  nondegeneracy condition (exact, in outline) [9379e94a], of noncircular planar curves passing an explicit
  closure-moment test (exact, ACCEPTED) [a136e2f9]; with a sextupole bound, near every noncircular planar curve of
  positive curvature (exact, in outline) [ec46046f];
- near a circle, for fields bounded on a tube of fixed radius or in finite-dimensional analytic families with bounded
  sextupole and octupole (proved, in outline) [bebcf961, 58c23834]; near nondegenerate Killing axis jets, and with
  stellarator symmetry near the helical Killing jets (exact, ACCEPTED) [07a01a20, fca6d7dc].

Levels <= 4 are the integral curves of an explicit vector field on 9 dimensions with one conserved function (exact,
ACCEPTED) [7f4c1a9f], and are not rigid (Sec. 1, [42a45e8c]). Solutions of levels <= 5 with constant curvature on an arc
are Killing at all constants [90f798f4]; real solutions of levels <= 4 with zero normal Hessian of chi on an arc are
Killing [8af2d63b]; solutions of levels <= 5 whose orbit in the frame quotient is algebraic are Killing at all constants
(real; complex with k = K Kb not identically 0) [c398917b] (all exact, ACCEPTED). So a non-Killing level-5 solution lies
on a transcendental orbit or, over C, on the stratum k = 0 [4033d044].

#### 4. Reductions to finite statements

The jets of an analytic solution at a crossing x0 of the axis with the symmetry line (without symmetry: at an axis
point) solve the stage-L system for every L. Each theorem: if a finite statement on the real solutions holds (a
parameter must vanish, or more coefficients must), then u is Killing near x0. The implications are proved, ACCEPTED; the
finite statements are the open inputs.
- Theorem 1 [c288533e]: vacuum, stellarator symmetry, nested tori around an elliptic axis, C^1 normalised witness: no QS
  field, given (AX) [71997388]. Of (AX), every part but (i) is exact, ACCEPTED, at stage 17 or below on its whole real
  domain [7be14893, 97361f4f]. Hence, unconditionally, every crossing of a field as in Theorem 1 has s0 != 0 and data
  (h0, g0, s0) in an explicit real set pi(E_T(R)) cap D_ell of dimension <= 2 [30948700, 4fdfb117]; (AX)(i) is needed
  only there [f785685f]. (AX)(i) is CLAIM on its whole real domain (modulo primes), exact generically and on many lines
  and planes. So (N_sigma) holds at CLAIM level, and exactly for every field whose crossing data avoid that set
  [7f470209].
- Theorem A_p [190c9e49]: analytic, pressure, stellarator symmetry, u.B != 0 near the axis, a closed symmetric axis with
  definite transverse Hessian of p: axisymmetric, given (AX_p) [5120c321]; (AX_p) is CLAIM on parameter slices.
- Theorems A0, B [881d8f5d, 0aaac2d6]: vacuum, stellarator symmetry, W = 0 at the crossing (A0: a simple zero along the
  symmetry line) or a degenerate axis allowed (B): no QS field, given other finite statements (CLAIM; exact on parts).
- Theorems G, G* [6493f896, d9e8e3c6]: vacuum, no symmetry: a closed axis with W != 0 is a round circle with indefinite
  Hessian, given (AXG'_L) or (A*_L) for some L [1da07e86, 2a32ce71]; both open, both false at L = 9.

#### 5. Near-axis expansion, numerics, literature

- Garren-Boozer expansion about a closed axis. Vacuum: third order is a flow on 7 numbers; generic helices are isolated
  solutions; zero-quadrupole axes fail unless helical (proved, in outline) [5b666e97, b353ee87, 999338b7]. Pressure:
  closed non-planar axes pass third order (exact, ACCEPTED) [e9ddaa30]; both explicit families of them fail fifth order
  (exact, in outline) [1c5c866f].
- About 370000 least-squares runs found no real stage-10 vacuum jet with S_u != 0 at a point of U; isolated zeros with
  small basins are not excluded (numerical) [b4e9106f].
- Published and known to the project (not in the record): the circle action of u on non-isodynamic surfaces (for (W) in
  Sec. 2) and the QS Grad-Shafranov equation (Burby, Kallinikos, MacKay); minimal conditions on u (Rodríguez, Helander,
  Bhattacharjee); overdetermination at third order (Garren, Boozer); no global quasi-axisymmetric vacuum perturbation of
  the toroidal field at first order beyond shifts and tilts (Plunk, Helander).

#### 6. Main open questions

1. The problem itself: no theorem covers the general case, in vacuum or with pressure [8ecf4f4c].
2. (N), (N_sigma) in general [2f15dd88, 7f470209]. In particular: is every solution of the near-axis levels <= 5
   Killing, equivalently of constant curvature? [4033d044]. Left: the closure of a transcendental orbit (dimension >= 2,
   the level-5 first integrals constant on it); sampled sections at random constants show none (CLAIM) [a6f912ca]; over
   C also k = 0, and one-sided Q = 0 on transcendental orbits. With stellarator symmetry and K g Q != 0 at a symmetry
   point: a finite set where the slope a = g/K has D a = 0 != D^2 a, and sets of codimension >= 3 in the constants
   (CLAIM) [e4580e3d, 7e390078]. Near the circle without a tube bound [9ff16166]; near planar curves where the moment
   test fails (rotational symmetry of order >= 2, constant width) [b8ef555f]; the case W = 0 on the axis.
3. The finite inputs of Sec. 4, exactly: (AX)(i) on pi(E_T(R)) cap D_ell [f785685f], (AX_p) [5120c321], (AX0)
   [67940337], (AXG'_L), (A*_L) [1da07e86, 2a32ce71].
4. Pressure. The stellarator-symmetric elliptic case waits on (AX_p) [4b61b244]. In general, on the full-profile branch:
   does flatness force K(|K|^2) = 0? On shells with F != 0 and |B| nonconstant on a dense set of tori this is K Killing
   (Sec. 2) [5c4e1065]. Near an axisymmetric equilibrium with poloidal field (Solov'ev, tokamaks): is every QS
   equilibrium bounded by a nearby regular flux torus axisymmetric? Resonant surfaces n + m iota = 0 are the obstacle
   [0b1d2410]. Near c grad(phi): must the non-axisymmetric part vanish? [89b7aa3e]
5. Vacuum near c grad(phi) on a fixed solid torus, the flux tori not assumed close to tori of revolution [f9b10ec8].
6. Far from symmetry: a real stage-10 vacuum jet with S_u != 0 at a point of U? [b4e9106f]. Exceptional symmetric data:
   symmetric solutions with a non-symmetric linearised deformation to all orders exist (translation-invariant vacuum,
   hyperboloidal pressure surfaces; obstructed at second order where tested: proved and exact, ACCEPTED [906451f7,
   b5a948c8]); open with nested tori: does a tokamak of class T carry an analytic non-Killing germ of V(B) (Sec. 2)
   [cb872ec6]? Isodynamic seeds [f67de93b]. u-orbits trigonometric of degree >= 3 [7d3c277d].
7. Outside every theorem [06d4c149]: degenerate or zero-field axes (B = O(r^m), m >= 2), u.B = 0 on a degenerate axis,
   smooth non-analytic fields, shells without an axis, J.B = 0 with a null axis or constant p.
8. Side question (no answer, but of interest): an exact field that is (W) and not QS, such as closed lines around a
   regular axis along which |B| varies (finite jets exist, no periodic axis known) [60a25b24, aab386a4]; does the bent
   branch of Gómez-Serrano, Liehr and Taylor stay (W)? [2e5d241d]

## Setup

- Time limit: 4 hours from the start. The start and the end are in "Setup at the start" at the end of this file.
- Cores: 4 (4-7). Memory: 2 GB for all your processes together. No cluster. Web search is allowed.
- Your result is read by a referee. Grade your own claims plainly (proved, exact computation, numerical, heuristic).

## Setup at the start

- Started: 2026-12-04 08:43 (workstation time; the command date shows it). Time limit: 4 hours, until 2026-12-04 12:43.
- Cores: 4 (4-7). Memory: 2048 MB for all your processes together.
- Resumed 2026-12-04 12:54: the time limit now ends at 2026-12-04 13:54.
