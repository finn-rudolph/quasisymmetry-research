# X81 review (referee, 5 Dec 2026)

Lane: Q6 for tokamaks, the exceptional-direction-field (ED) system [cb872ec6], with the straight-isotropic subfamily
[5362666b] and Q6's other seeds [f67de93b]. Astra xhigh, four sessions without a review: `result_1.md` (4 Dec 09:34),
`result_2.md` (12:46), `result_3.md` (15:47), `result.md` (5 Dec 11:51). Cluster: RSH1/2, ESN1/2, HSH1/2, HXL1
(`rounds/R16/JOBS.md`, rows X81/*). One review for all four sessions.

**In one paragraph.** The main question stays open, as the lane says: no member of class T is shown exceptional, and
unrestricted T is not decided. Three results are firm and change the graph. (i) The straight-isotropic subfamily
[5362666b] exists and is large (one member for each axis radius and each analytic profile pair, by Goursat), the
continuation of V(B) germs across its two straight isotropic separatrices (X79 continuation.md Sections 2-4) is now
re-derived, and every member of the subfamily is regular. This removes the only CLAIM-level exception from X79's
round-axis results [0f918f54, 8e514852]. (ii) At X19's spherical seed k^2 = 1/11, exactly one of the brief's four
profile directions integrates: an explicit force-free (constant-pressure, current-carrying) spherical family, defined
by a radial pitch ODE, every member of which carries an invariant non-Killing V(B) mode; it reaches X17's P2 mode at
k^2 = 1. No member has an elliptic axis, so it gives no class-T witness. (iii) Every symmetric isodynamic field (in
particular every screw pinch) has infinite-dimensional V(B). For class T itself the lane narrowed the question:
generic exclusions in characteristic zero, closure of the axis data at flux degree 6, a two-coordinate finite fibre for
strict invariant shear, and, on up-down symmetric members, a two-prime screen of every sector except strict invariant
shear at a non-round Hessian. That last sector defeated msolve three times (X79's 348 GB, HSH1/2 at 344 GB, HXL1 at
1.28 TB). I checked the straight-isotropic part, the ED order system and the isodynamic seeds myself; three check
agents (forks of this referee) did the spherical/P2/X26 part, the unrestricted class-T part, and the reflected screens
with the cluster checks. Their scripts and logs are in `review/spherical/`, `review/unrestricted/`,
`review/reflected/`, mine in `review/straight/`. All runs on cores 12-15, at most 1 GB each, seconds to minutes.

## Verdicts

### 1. The straight-isotropic subfamily exists (`straight_continuation.md`, first section)

*Statement.* For every rho > 0 and every pair of analytic normalized profiles (U, V) there is exactly one analytic germ
s at (rho, 0) with s = 0 on u = 0 and on v = 0 (u, v = R - rho +- iz) solving the normalized GS equation. It is real
and even in z, with axis Hessian -(U(0) + rho^2 V(0))/2 times the identity. It is in class T iff V(0) != 0 and
U(0) + rho^2 V(0) != 0 (I0 and the orientation of psi are then free). Divisibility of s by (R - rho)^2 + z^2 is exactly
the zero Goursat data.

*Grade: ACCEPTED.* Re-derived: 4 s_uv = (p + q)/R - U(s)(1 + 4pq) - R^2 V(s) (d_RR + d_zz = 4 d_u d_v,
|grad s|^2 = 4pq); the contraction of the triple (s, p, q) (factors delta, delta^2 on a bidisk of radius delta); u <-> v
symmetry (evenness), reality, the quadratic term. My own Goursat recurrence for the physical flux
(`review/straight/goursat_query.py`) gives round Hessians at eight random rational members.

### 2. Continuation across the straight isotropic separatrices (`straight_continuation.md`; X79 `modes/continuation.md` Sections 2-4)

*Statement.* On every member of T whose normalized flux is divisible by (R - rho)^2 + z^2, every finite-angular-orbit
V(B) germ at an ordinary centre continues analytically to the magnetic axis; a non-Killing germ stays non-Killing;
formal axis germs converge.

*Grade: accepted in outline. Equations (2), (3) and the exclusion of irregular factors (Sections 2-3): ACCEPTED.
Section 4 (generic regular singularity to holomorphy at the crossing): accepted in outline.* This is what X79's
referee left as CLAIM ("equations (2)-(3), the balance (4) and Section 4 were not re-derived").
- (2), (3): re-derived from my own cylindrical strain formulas (angular derivative a symbol L), solving
  div v = 0, (sym Dv)B = 0 for (M_u, M_v, b_u, b_v) and changing to (s, u) coordinates
  (`review/straight/derive_iso.py`, sympy, 2.6 s): X79's (2), all four lines of the lane's (3), and the lane's
  identity E = -2q^2 M_u + 2pq(P_u + M_v) - 2p^2 P_v hold identically.
- Balance, by hand: ord X >= k + 1 - l and ord Y >= k + 1, so P has order 0 and M, b positive order; the b_u equation
  forces l = 1 exactly (any other l, including a fractional one from ramification, leaves an unmatched order 0) and
  4R f'g' = 1; for k > 1 the equation for M_u - hP_u gives -1/2 against -1/4; for k = 1, X = (g'/(fg)) sP, then
  f(g')^2/g - 2f'g' = -1/(4R), so g'/g = f'/f and R (f')^2 is constant. On v = 0, f = C0 sqrt(R) - U(0)R -
  V(0)R^3/5 (re-solved), and sqrt(R) f' constant forces U(0) = V(0) = 0, impossible in T.
- Citation checked: Kedlaya, Good formal structures I (arXiv 0811.0190), Hypothesis 2.1.1 (complete DVR with several
  commuting derivations), Proposition 2.2.12 (exponents of a regulating lattice are joint constants), Lemma 2.2.13,
  Theorem 2.3.3 (HLT decomposition with twists E(r)). They say what the lane uses.
- Section 4, read line by line: moderate growth at generic divisor points (truncated meromorphic gauge to a simple
  pole), monodromy-adjusted rows meromorphic (Laurent coefficients below the pole bound vanish on an open tangential
  set, hence everywhere), and the polynomial induction. I re-derived its three identities from the strain equations:
  b_R, b_z at degree d - 1 come from S_Rphi, S_zphi = -(S m) with m = (s_z, -s_R) of order one, hence only see degrees
  <= d - 1; then a = R m^T S m - Lb; then c_z from the divergence; the y-free remainder is x^d with d a nonnegative
  integer. The growth lemma is standard but sketched.

### 3. Every straight-isotropic member is regular (`axis_compatibility.md`, `straight_sectors.py`, `straight_unit.py`)

*Statement.* No member of T with normalized flux divisible by (R - rho)^2 + z^2 carries a non-Killing V(B) germ, for
every rho and all analytic profiles.

*Grade: accepted in outline (footing: [54ffed61] and [8e514852](a) are in outline); the computer-assisted part
ACCEPTED (exact, computer-assisted; single implementation of the chart recursions).*
- Reduction: a non-Killing axis germ gives a pure eigenstrain e^{lambda phi}S (a first Jordan representative has a
  Killing source). The six curl-curl rows are necessary; `strain_check.py` (rerun 0.9 s) verifies them on the strain of
  an arbitrary displacement. I checked that its strain formulas are the standard cylindrical ones, that the normalized
  rows in `axis_strain.strain_rows` are the physical rows under L = d l, X_phys = d X, Z_phys = d Z, g = d^2, and
  re-derived the amplitudes (v, X, Z, Y from SB = 0 and zero trace) and the reconstruction (fresh parts -d_x u_j,
  d_y u_j, -d_x u_j - 2 d_y w_j in rows 1-3, -j h in the x^(j-1) slot of row 4): the eigenstrain is fixed by
  (u(0), w(0)).
- Charts (u(0) != 0, l != 0), (u(0) != 0, l = 0), (u(0) = 0, w(0) = 1, l != 0), (u(0) = l = 0) are exhaustive. The
  raw first residuals (`review/straight/first_rows.txt`) are -(l^2 - l t0(v0 - 1/2) + v0 + 1/2) and l(v0 - 1/2): the
  lane's substitutions are implied, not branch choices. Reruns (`review/straight/rerun_sectors.txt`): u+ basis 1
  (3.9 s), u0 basis 1 (0.5 s), w+ basis contains l (0.6 s).
- Fourth chart: re-derived alpha = -u(0) from a + alpha R = R m^T S m, the constant term 2 beta of the curl of
  (d_R(b/R), d_z(b/R)) at a round axis, and a = O(2) for strict shear (so c_x = 1 is the only first-order datum).
  `straight_unit.py` (rerun 1.1 s) reproduces the degree-12 Macaulay identity over Q, sha256 43f6d7b7..., checked
  coefficient by coefficient against 1.
- Independent engine: eight random rational straight-isotropic members (rho in {1, 2, 3/2, 5/3, 1/2, 7/4}; I, P with up
  to four nonzero coefficients), built by my own Goursat recurrence and fed to X79's exact two-row test `query.py`
  (the full meridional matrix, not X81's compatibility rows): delta = 0 at L = 9, 10, 11 for all eight
  (`review/straight/goursat_query.txt`, 5-32 s each). This checks samples, consistent with the symbolic result.
- Missing for ACCEPTED: a second generator of the chart residuals (or of the strict-shear displacement recursion), and
  full grade of the footing facts.

### 4. Spherical deformation at k^2 = 1/11 (`spherical_family.md`, `spherical_rigidity.md`, `sphere_*.py`)

*(a) The pitch family. Grade: ACCEPTED (exact; own derivation and an independent engine).* A spherical normalized flux
with s'(r) = -k(r), V = 0 (constant pressure, force-free) and U = k'/(1 + k^2) solves GS; if
r k' = k(k^2 - 1)(11k^2 - 1)/(1 + k^2) the field carries the invariant non-Killing mode given in closed form in
`spherical_family.md`. Check agent: own Lie-derivative equations (`review/spherical/pitch_symbolic.py`, 2 s; inside the
ansatz the ODEs are forced); X79's referee engine `vjet.py` (Cartesian, mod p) gives germ dimension 7 = 6 + 1 on pitch
members (k0 = 1/2, 1/5, 2; three centres; both primes) and 6 on three controls (perturbed ODE, constant and linear k)
(`pitch_vjet.txt`, 9 s each). No member has an elliptic axis (a critical point of a spherical s at R > 0 has Hessian
rank <= 1; the orbits do not reach k = 0).

*(b) First-order tangent at X19's pair: 9 = 5 gauge + 4 profile directions, weights -5/3 and the roots of
11w^3 - 22w^2 - 7w + 2. Grade: ACCEPTED (exact).* Reruns identical; the brief's cylindrical engine gives 9 as well.

*(c) Second-order obstruction ideal (u + 3u'/5, v, v')^2, both Jordan sources and a varying exponent included. Grade:
ACCEPTED (exact, computer-assisted).* The lane's log-spherical rows equal the check agent's own Lie-derivative rows up
to nonzero factors (`logsph_equations.py`, 3 s); reruns of `sphere_exact.py 13` (5 s), `--jordan` (6 s),
`sphere_obstruction.py 40031 14` (10 s) identical.

*(d) All orders: every formal or jointly analytic one-parameter arc of (axisymmetric equilibrium with both profiles,
mode with exponent near 0 and first Killing sources) through the pair is the pitch family up to five gauge freedoms;
pressure never switches on. Local at the centre. Grade: accepted in outline.* Read line by line by the check agent
(injection of the tangent into nine coordinates by noncharacteristic Cauchy uniqueness; dilation weights; induction on
generalized eigenfunctions; Galois classes of the irreducible cubic, pair sums distinct mod Q). One step is implicit in
the lane (upper semicontinuity of the germ dimension rules out longer Jordan chains near the seed).

### 5. The k^2 = 1 endpoint and P2 (`spherical_family.md`, last section; `p2_exact.txt`)

*(a) The regularized family passes through k = 1 and carries X17's P2 mode there; the pitch variation is
proportional to r^10 with nonzero dU; (1/sqrt(11), 1) is one ODE orbit. Grade: ACCEPTED.* Own symbolic check.

*(b) The brief writer's "rigid at k^2 = 1" first test chose one mode from a three-dimensional quotient. Grade:
ACCEPTED.* The brief's own engine with the P2 mode prescribed gives tangent 14 (8 without profiles) at K = 12, 14, 16,
both primes; with its kernel-selected mode, 7 (`review/spherical/p2_brief_engine.py`). This concerns only the brief's
unrefereed test.

*(c) At P2 the tangent is at most 14 with six profile coordinates; the conjugate weights (19 +- sqrt(697))/2 are
obstructed at second order; weights -4, -2 survive this cutoff. Grade: accepted in outline* (quadratic terms from one
implementation; the -1 generalized eigenspace untested, as the lane says).

### 6. Order-eight determinantal ED system (`sectors.md`, first part)

*Statement.* For a fixed non-isodynamic direction field, on a constant-rank open set with G(q^2 + t^2) != 0, an extra
mode of exponent lambda exists iff all 134 x 134 minors of the 144 x 135 matrix M_8 vanish (generic lambda), of the
144 x 137 matrix with the two Killing-source columns (lambda = 0, +-i), or, for a strict mode at a Killing exponent, all
81 x 81 minors of the 84 x 84 matrix M_6.

*Grade: accepted in outline.* Counts checked (3 C(10,2) = 135, 4 C(9,2) = 144; W_3 <= 5, <= 7 with sources;
dim ker M_n = 1 + dim W_n for n >= 3 by the one-dimensional top symbol; five strict drops reach 0 by n = 8, 7 -> 2 by
n = 8, 5 -> 2 by n = 6). Sufficiency is X79's plateau lemma in two variables (read, not re-derived). It is an order
bound for a fixed field on a moving open set, not a test at the axis and not a bound for the coupled inverse problem;
the lane says so.

### 7. X26's shaped polynomial family (`cylinder_screen.md`, `polynomial_screen.md`)

The family is X26 `examples.md` Section 1, psi = (q - 1)^2 + (cq + d)z^2 + eH6, I^2 = A - 4d psi.

*(a) On d Delta != 0 (Delta = A - 4d(1 + 2e)) every angular sector is excluded, at every parameter. Grade: accepted in
outline.* The check agent re-derived the rows at the geometric axis R = 0 and the indicial exponent -lambda/h (varying
in z), the obstruction (*) from its own rows (`x26_star.py`, 28 s: basis [7b^2 + 120E, bE, E^2, 4a + b + 2E, E + 2j],
the unit with j invertible, as the lane), and the lambda = +-i step (`x26_lambda_i.py`). The Jordan monodromy argument
was read only; continuation to R = 0 rests on X79 continuation Section 1 (in outline).

*(b) d = 0 and Delta = 0, circular axis, eight subcharts.* Reruns match the lane's table (both primes 8 PASS, 13 s
each; over Q five subcharts pass, Delta = 0 / u0 = 0 / lambda = 0 times out at 30 s as recorded). *Five rational
subcharts: accepted in outline (they use the compatibility rows of item 3). Three subcharts (d = 0 / u != 0 /
lambda != 0, Delta = 0 / u != 0 / lambda != 0, Delta = 0 / u = 0 / lambda = 0): two-prime CLAIM.* Cross-check: X79's
`vjet.py` on two members per chart, both primes: germ dimension 6 (Killing only) (`x26_vjet.txt`).

### 8. Isodynamic and other seeds (`sectors.md`, last section; result_1 item 6)

*(a) If K is a Killing symmetry, B and K independent, B x K = grad s on a regular flux patch and F = |B|^2 a flux
function, then v = f(s)K + g(s)B lies in V(B) whenever F g' + (p + F)' g + I f' = 0 (I = B.K a flux function); f is
arbitrary, so V(B) is infinite-dimensional. Grade: ACCEPTED.* Re-derived: div v = 0; 2S(fK)B = f' I grad s;
2S(gB)B = g[(B.grad)B + grad F/2] + g'F grad s = [g(p + F)' + g'F] grad s by force balance. Checked in sympy on a screw
pinch (K = d_z) with arbitrary B_theta, B_z, f: (sym Dv)B is exactly half the lane's expression times e_r, div v = 0
(`review/straight/isodynamic_check.py`, `.txt`). Independent engine: X79's referee `vjet.py` on the screw pinch
B = (-y, x, 1 + c(x^2 + y^2)) at (1, 0, 0), c = 0 and 2: dim V_n - (n + 9) grows by one per degree (13, 14, ..., 18 at
n = 6..12) with 3-jet image 11, while a non-symmetric polynomial perturbation drops to the Killing 6
(`review/straight/screwpinch_vjet.py`, `.txt`, 15 s). So every symmetric isodynamic field, in particular every screw
pinch, is exceptional in the strongest sense. Consistency with [936d52e4]: such a field has no ordinary centre (at an
ordinary centre germs are fixed by 3-jets); the engine's growing dim V_n - (n + 9) shows the same.

*(b) Fixed Cartesian direction (every rotational exponent occurs locally) and purely toroidal direction (strict
exponents only +-i, arbitrary invariant vertical shear, Jordan sources as stated). Grade: CLAIM, spot-checked* (the
toroidal contraction rows a = -b_phi, R b_R = b + b_phiphi, R b_z = -c_phi, a_R + c_z = 0 and R^2 B0'' =
-lambda^2(1 + lambda^2)B0 re-derived).

*(c) Class T excludes isodynamicity at its axis (grad F at the axis is radial and nonzero). Accepted.* X20's
hyperboloid spectrum is cited correctly (germ dimension 7 at (2, 0, -3/2), both primes, `hyperboloid_vjet.txt`).

### 9. Generic exclusion for nonzero angular and rotational Jordan sectors (`generic_ed.md`)

*Statement.* In the chart u = A_x(0) != 0 (u = 1), for (ell, b, g, L, w) off a proper Zariski-closed set, the ED
equations through flux degree 10 have no complex solution, all Cauchy and profile coefficients free. The same at L = 0
(tilted rotational Jordan, alpha = -u != 0, beta forced) for generic (ell, b, g, w); hence at a generic Hessian and
exponent only finitely many strain ratios remain (plus the direction u = 0).

*Grade: accepted in outline (exact, computer-assisted).* Equations re-derived independently from own cylindrical strain
formulas (`review/unrestricted/ed_equations_check.py`, 94 s). The logic is valid: the pure-pressure point at weighted
infinity and its tangent give two functionals that kill every Macaulay row and the target, so the augmented rank is
<= 123; a modular rank-123 minor gives rank >= 123 over the function field; hence 1 is in the row span. The point and
tangent were checked by hand. Reruns identical (4.8 s, about 1 s per point); six random points mod 40009 (including
w = 0, b = 0, L = 0) and one over Q pass (`generic_random.txt`). Scope: the u = 0 chart and the special loci (pure
shear rank 110, round 120, untilted rotational 122) are not covered; lambda = +-i is excluded by genericity. Missing
for ACCEPTED: a symbolic check of the weight bound and of the functionals with symbolic parameters.

### 10. Closure of the axis data (`resonance.md`)

*Statement.* In every sector (strict, axial and horizontal Jordan), flux and mode data through flux degree 6 determine
every consistent higher coefficient; degree 4 suffices off the m = 5 locus 3Eu + j = 2cT; the degree-7 symbol is
injective on the definite domain; the non-round rotational Jordan family has dimension <= 7.

*Grade: accepted in outline* (column determinants m = 4..7 and the m >= 8 argument checked by hand; rerun 0.7 s; rests
on X79 `inverse/axis.md` (2)-(4), in outline). It sharpens [8e514852](c) ("above flux degree 7").

### 11. Strict invariant shear: finite fibres (`two_inputs.md`, `shear_conics.md`, result.md "Structural implication")

*(a) At every ell and g != 0, X79's nine necessary equations through degree 13 have finite fibres over
(f3, s2/g - v0^3), over (v0, s2/g - f3^3) at ell = 7/96; the candidate set has dimension <= 2 at every Hessian (X79:
three coordinates). Grade: ACCEPTED (exact, computer-assisted) for the computation; in outline by footing on X79's
universal system.* The valuation-at-p argument over all ell (residues 0, infinity, generic unit via minor gcd
ell^66(ell - 7085), residue 7085 = 7/96 by normalization at ell - 7/96, exactly 7/96 by the second section) was
verified; reruns 15 s and 0.8 s identical. Its input `swarm/X79/scratch/shear_universal_q.in` (sha256 33298b22...) is
untracked but regenerable by the command in `two_inputs.md`.

*(b) With (b1, V0, b2, S1) fixed, at most four pairs (V1, C2/g) satisfy the conditions through degree 12; result.md's
reduction (H - dR has a unit X^3 coefficient on the physical domain, so 1, X, X^2, Y span the quotient also at
beta = 0). Grade: algebra ACCEPTED; result accepted in outline* (coefficients from the hodograph rows, item 12).
Reruns 3.2 s and 40 s identical.

### 12. Formulations behind the cluster jobs (`hodograph.md`, `round_shear.py`, `toric_shear.py`)

*Hodograph recurrence: accepted in outline.* The Jacobi identity IR[d_z(T/(IR)) - d_R(U/(IR))] = Delta_* m +
[(II')' + R^2 P'']m re-derived symbolically (`review/unrestricted/hodograph_check.py`, 0.7 s); the toroidal equation,
divergence, GS in (x, t) and the remaining relations re-derived by hand or symbolically; `hodograph.py 13 --prime 0
--ell sym` passes all asserts (63 s); `hodo_verify.py` rerun identical. The comparison in `hodo_verify.txt` is with the
lane's own `physical_shear.py` (built on X79's `design`/`columns`), not an independent generator (see Errors). Missing
for ACCEPTED: comparison with X79's `axis/higher.py` at fixed rational Hessians.

*RSH formulation (round_shear.py): accepted.* X79's `higher.polys` at a = d = 1 with S2 = g c; each row divided by g
(division asserted exact); guard g V0 physical (V0 = P'/I != 0 in T).

*HSH/HXL1 formulation (toric_shear.py): no solutions lost.* Hodograph rows with powers of the unit ell removed, the
graph equation E = ell^4, guard ell g V0, all physical. "Every Hessian compatible with invariant shear is diagonal" is
X26 `axis_conditions.md` Section 3, Theorem A (accepted in outline), which needs the mode to extend to the axis: that
is [8e514852](b), now including the straight-isotropic subfamily (item 2).

### 13. Scalar reductions (`invariant_scalar.md`, `angular_scalar.md`)

*(a) Zero sector in (F, G) = (|B|^2, B.grad|B|^2): a[u] psi_F + b[u] psi_G = u with L_psi u = 2 alpha R^2 P' +
2 beta I/R^2, analytic at the axis, both Killing sources. Grade: ACCEPTED* (independent symbolic check
`invariant_source_check.py`; converse and the Cartan bracket by hand; rerun PASS). The remark "at most 4 jet
coordinates" is accepted in outline.

*(b) Every angular sector, on patches with d psi ^ dF != 0, has at most 5 connection coordinates (u, Nu, Pu, eta, Na),
plus up to 2 source amplitudes. Grade: accepted in outline* (identity checked independently,
`angular_theta_check.py`; tableau by hand). It agrees with the brief writer's mod-p rank 5.

### 14. Up-down symmetric (reflected) members of class T (`symmetric_modes.md`, `reflected_jordan.md`, `even_rotation.md`, `horizontal_jordan.md`)

Checked by the third check agent (`review/reflected/README.txt`). Its engine `indep_modes.py` is written from scratch
(v = e^{lambda phi}(a, b, c), div v = 0, (sym Dv)B = 0, standard cylindrical strain, normalized GS with arbitrary
profiles; no parity assumed on the mode; flux and profile coefficients unknown; options for rotational and horizontal
Jordan sources and for real flux not assumed even). At fixed rational geometries it reproduces the lane's one-variable
eliminants exactly, and both systems become [1] at the same order: mixed chart (ESN) at three geometries including
imaginary lambda and w, pure diagonal, pure shear, zero-angular Jordan (alpha = -1, beta = d(ell - 1) reproduced) and
horizontal Jordan at two each (`compare_mixed2.py`, `compare_charts.py`). Every rational certificate reran identically:
`even_rotation.py` (degrees 1602 and 1551, 778 s; the four special ratios < 1 s each), `pure_resultant.py --count 6`,
`aligned_pure.py axis`, `reflect_project.py` generic and resonant, `odd_exact.py`, `polar_exact.py` shear (210 s) and
diag, `odd_project.py --generic`; the local two-prime runs (reflect_solve, the full diagonal chart and its three special
ratios, pure shear, odd_spec) give UNIT at 40009 and 40031 with the lane's input hashes. `diagonal_exact.py` crashes at
HEAD (see Errors); its five logs reproduce with the version of commit a5303ca.

*Completeness of the split.* No gap found: on a reflected member a non-Killing axis germ has an eigenvector modulo
Killing in one of: lambda != 0, +-i with mixed, pure-shear or pure-diagonal axis strain; lambda = +-i strict or with a
horizontal Jordan source; lambda = 0 with a rotational or translational Jordan source; strict invariant shear. The
reflection sigma(phi, z) = (-phi, -z) sends B to -B and fixes a source alpha d_phi + beta d_z; with complex
conjugation it keeps the i sector and maps (u, w) to (conj u, -conj w). In the non-Killing and horizontal mixed charts
the even/odd split is a decomposition (complex k, h, s allowed), so conjugation is not even needed there.

| Result (reflected members unless stated; all profiles and even Cauchy data free) | Grade |
|---|---|
| Strict lambda = +-i: no non-Killing mode, on every member of T (u = rho A(0) = 0 at rho = 0, then (L + 2b)w = 0; `horizontal_jordan.md` line 30) | accepted in outline (rests on X79's first-jet uniqueness) |
| Horizontal Jordan at +-i with u = 0 or w = 0, every member of T, every tilted Hessian; hence the first Jordan representatives modulo Killing have dimension <= 1 at each of +-i (result_2 item 5) | accepted in outline (exact; nested rational resultants; the independent engine is inconsistent at step 5 on a tilted Hessian for both pure charts) |
| Horizontal Jordan, reflected, every diagonal Hessian (result_2 item 6) | two-prime CLAIM; ACCEPTED (exact) at a generic diagonal Hessian and at (ell, g) = (2, 3) |
| Imaginary strain ratio forces reflection on a diagonal Hessian; the gk = 1 asymmetric cubic excluded | accepted in outline (exact for the cubic) |
| Zero-angular Jordan source alpha d_phi + beta d_z != 0 excluded for all ell > 0, g > 0 (result_2 item 8) | ACCEPTED (exact, computer-assisted) |
| Non-Killing lambda, mixed strain (ESN chart, result_2 item 9) | two-prime CLAIM (ESN1/2) |
| Non-Killing lambda, pure shear, every reflected Hessian | ACCEPTED (exact) |
| Non-Killing lambda, pure diagonal strain | two-prime CLAIM; ACCEPTED (exact) at a generic Hessian and at (2, 3) |
| Forced parity for imaginary lambda with pure strain; the w = L asymmetric cubic (result_2 item 11) | accepted in outline; the cubic two-prime CLAIM at every diagonal Hessian, exact at a generic one |

Mod-p steps inside the exact claims: only the fibre check in `polar_exact.py`, sound because one row keeps its full
degree mod p. The generic statements were checked at the witness (2, 3), where full degree is reached and asserted.

*Summary statement (two-prime CLAIM as a whole):* on every up-down symmetric member of T, every angular sector except
strict invariant shear is excluded; for the zero-angular Jordan sources and pure shear this is exact. With RSH1/2 the
strict invariant shear is excluded at round Hessians (two-prime). Strict invariant shear at a non-round diagonal Hessian
is undecided. The statement reaches every reflected member only through [8e514852](a), (b) (first-jet uniqueness and
continuation on round axes, the latter now including the straight-isotropic subfamily, item 2).

### 15. Cluster results (rows X81/* of `rounds/R16/JOBS.md`)

All seven inputs regenerated from their pinned commits (git archive, generator without `--run`; 35-175 s each,
< 0.3 GB) reproduce bit for bit (`review/reflected/regen_hashes.txt`): RSH1/2 3ddacbc6.../2cbc0982... (fe0706f),
ESN1/2 5ebef4f4.../8a45d9ca... (84c1432), HSH1/2 9a13797e.../d625125f... (dba10ad), HXL1 9a13797e... (dc3fe2a, the
HSH1 input). Each slurm log's checkout line matches its pin. All used msolve -g 1 -l 44 with the guard as a
Rabinowitsch inverse z^4 G - 1 written by `qslib.msolve.write_input`: RSH G = v0 g; HSH/HXL1 G = v0 ell g plus the
graph equation ell^4 - E; ESN G = V0 ell g nu X(X - 1) after a unimodular torus map (X = 1/(1 + gL^2); X != 1 is
lambda != 0, and lambda = +-i is X at infinity). All guards are nonzero on physical class-T data. Answers read
correctly: RSH1/2 and ESN1/2 UNIT at both primes (two-prime CLAIM each); HSH1 (344.05 GB), HSH2 (344.33 GB), HXL1
(1280.07 GB) killed at the resident cap: no answer, no mathematical implication. Logs contain only home-relative paths
and node names. The RSH and HSH/HXL1 formulations are graded in item 12.

## Errors and overstatements

- `result_1.md` line 21: "This screens the polynomial family, a subset of the possible members of E113=0." The family is
  not a subset of E113 = 0 (X26 certified three members regular). Correct: "This screens X26's shaped polynomial family
  (examples.md Section 1, all parameters c, d, e, A), including any of its members with E113 = 0."
- `cluster/README.md` line 21 (and `result_2.md` item 4, "a separate physical-space generator"): `hodo_verify.txt`
  compares the hodograph rows with the lane's own `physical_shear.py`, built on X79's `design` and `columns`. Internally
  checked, not independent.
- `result_2.md` item 1: "allowing an arbitrary vertical component of its Killing source". beta is not free but forced,
  beta/d = M(ell, b, u, w); since it is forced for every beta, the exclusion is unaffected. Wording only.
- `result_2.md` line 9 and `NOTES.md`: "spherical current family with zero pressure". V = P'/I = 0 means constant
  pressure (zero pressure gradient), a force-free field. Wording only.
- `diagonal_exact.py` does not run at HEAD: commit fdfe005 replaced `fs[i].resultant(...)` by `necessary_res(...)`
  (line 101, never imported) and `prev.resultant(H,1)` by `prenecessary_res(v,H,1)` (line 108, corrupted). The
  reproduction instructions in `horizontal_jordan.md` (line 39) fail. The committed logs `diag_*_q.txt` are valid: they
  reproduce exactly with the a5303ca version (`review/reflected/rerun_a5_*.txt`). The w = 0 horizontal exclusion rests
  on this script; it needs repair.
- `symmetric_modes.md` line 41 and `result_2.md` item 9: "every Hessian" should read "every diagonal (reflected)
  Hessian"; forced parity extends it to other diagonal Hessians only for imaginary exponents.
- `result.md`, row "Every up-down symmetric class-T field": it should say that reaching every reflected member uses
  [8e514852](a), (b) (first-jet uniqueness; continuation on round axes).
- `horizontal_jordan.md`: "gcd one in t on the open interval 0 < t < 1" understates it; the gcd is exactly 1.

## Relation to the graph

Proposed text for the graph merge. Grades as in Verdicts.

- **[5362666b] (open) -> answered, proved.** "Yes, and all are regular. For every rho > 0 and analytic normalized
  profiles (U, V) with V(0) != 0 and U(0) + rho^2 V(0) != 0 there is exactly one member of T whose normalized flux is
  divisible by (R - rho)^2 + z^2 (Goursat problem with zero data on R - rho +- iz = 0); it is real, up-down symmetric,
  with round axis Hessian -(U(0) + rho^2 V(0))/2 Id. [proved | ACCEPTED] (X81 REVIEW 1). Every member is regular
  [exact | accepted in outline]: continuation across the two straight isotropic separatrices (X81 REVIEW 2) and an
  exact exclusion of every angular sector at the axis (Saint-Venant compatibility in four charts, Singular bases over
  Q, a degree-12 Macaulay identity over Q for strict shear) (X81 REVIEW 3). Footing: [54ffed61], [8e514852](a).
  Files: `swarm/X81/straight_continuation.md`, `swarm/X81/axis_compatibility.md`, `swarm/X81/straight_sectors.py`,
  `swarm/X81/straight_unit.py`, `swarm/X81/straight_unit.txt`, `swarm/X81/review/straight/derive_iso.py`,
  `swarm/X81/review/straight/goursat_query.txt`."
- **[8e514852] (b), (c):** the CLAIM entry "Sections 2-4 ... CLAIM" becomes accepted in outline (equations (2)-(3) and
  the irregular-factor exclusion ACCEPTED, Section 4 in outline; X81 REVIEW 2, `swarm/X81/straight_continuation.md`).
  (b) then holds for every exceptional member of T, round axes included, with no divisibility exception; (c) applies
  to every member. Add to (c): "Flux and mode data through flux degree 6 (degree 4 off the m = 5 locus) determine every
  consistent higher coefficient, in every sector [accepted in outline] (X81 `resonance.md`, REVIEW 10)." Drop the note
  that the CLAIM-level exception must stay in round-axis statements.
- **[0f918f54]:** delete the [CLAIM] entry for round members divisible by (R - rho)^2 + z^2; the round-axis grade is
  accepted in outline for every member of T. The note on [5362666b] becomes "answered: they exist and are regular".
- **[6d396765] (angular sectors), add:**
  Every member of T: "(vi) Non-Killing lambda with nonzero diagonal axis strain (u != 0), tilted Hessians: no solution
  through flux degree 10 for (ell, b, g, L, w) off a proper Zariski-closed set, all Cauchy and profile data free, over
  C [exact | accepted in outline] (X81 `generic_ed.md`, REVIEW 9). (vii) Tilted rotational Jordan (lambda = 0,
  alpha != 0, beta forced): the same for generic (ell, b, g, w); finitely many strain ratios at a generic Hessian
  [accepted in outline]. No strict non-Killing mode at +-i [accepted in outline]; horizontal Jordan representatives
  with u = 0 or w = 0 are excluded over Q at every axis, so the first Jordan representatives modulo Killing have
  dimension <= 1 at each of +-i [accepted in outline] (`horizontal_jordan.md`, REVIEW 14). Invariant shear: at every
  ell and g > 0 the degree-13 candidate set is finite over (f3, s2/g - v0^3), over (v0, s2/g - f3^3) at ell = 7/96,
  so of dimension <= 2 [exact | ACCEPTED, computer-assisted; in outline by footing] (`two_inputs.md`); with
  (b1, V0, b2, S1) fixed at most four (V1, C2/g) survive through degree 12 [accepted in outline] (`shear_conics.md`).
  Round Hessian, strict invariant shear with all six lower inputs free: unit at 40009 and 40031 through flux degree 15
  [CLAIM] (RSH1/2, `rounds/R16/cluster_out/X81_RSH1`, `X81_RSH2`). Non-round strict invariant shear (HSH1/2, HXL1): no
  answer at 344 GB and 1.28 TB."
  Up-down symmetric members (flux even in z, diagonal Hessian), all profiles and even Cauchy data free: "(viii) every
  non-Killing exponent lambda != 0, +-i, complex or non-periodic, is excluded: mixed axis strain [CLAIM] (ESN1/2,
  degree 9, `rounds/R16/cluster_out/X81_ESN1`, `X81_ESN2`); pure meridional shear [exact | ACCEPTED] at every reflected
  Hessian; pure diagonal strain [CLAIM], [exact | ACCEPTED] at generic Hessians and at (ell, g) = (2, 3). (ix) The
  horizontal Jordan sector at +-i is excluded [CLAIM], exact at generic diagonal Hessians and at (2, 3). (x) Every
  zero-angular Jordan source alpha d_phi + beta d_z != 0 is excluded [exact | ACCEPTED] for all ell, g > 0. So on
  reflected members only strict invariant shear at a non-round Hessian remains (X81 `symmetric_modes.md`,
  `reflected_jordan.md`, `even_rotation.md`; REVIEW 14). On a diagonal Hessian an imaginary lambda with imaginary strain
  ratio forces reflection; the asymmetric cubic at w = L or gk = 1 is excluded [CLAIM; exact at generic Hessians and,
  for gk = 1, at all]."
  Item (v) (round +-i generalized eigenspaces, X79 CLAIM): the strict part, the u = 0 and w = 0 Jordan charts and the
  reflected round members are now covered; non-reflected round members with a complex non-imaginary strain ratio stay
  CLAIM. Missing overall: the u = 0 chart and the exceptional loci of (vi), (vii); characteristic-zero certificates for
  the two-prime parts; non-round strict invariant shear.
- **[cb872ec6], notes:** what remains open after X81 (see What it answers); the ED system per sector as explicit
  determinantal equations of order 8 (6 for a strict Killing exponent) on constant-rank open sets
  [accepted in outline] (X81 `sectors.md`, REVIEW 6); the zero sector as two scalar PDEs analytic at the axis in
  (F, G) = (|B|^2, B.grad|B|^2) [ACCEPTED] (`invariant_scalar.md`); every angular sector a connection with at most 5
  coordinates where d psi ^ dF != 0 [accepted in outline] (`angular_scalar.md`).
- **New fact (Q6 seeds; link [f67de93b]; notes on [4aa51ce0], [05e4f39e], [906451f7]): "Spherical force-free
  exceptional family (X81)."** "Let k(r) solve r k' = k(k^2 - 1)(11k^2 - 1)/(1 + k^2), k not in {0, 1/sqrt(11), 1}.
  The axisymmetric equilibrium with spherical normalized flux s'(r) = -k, U = I'(psi) = k'/(1 + k^2) and constant
  pressure carries an invariant non-Killing V(B) mode in closed form [proved | ACCEPTED] (X81 `spherical_family.md`;
  REVIEW 4(a): own derivation and X79's referee engine). The family contains X19's k^2 = 1/11 field and, regularized,
  X17's P2 mode at k = 1. Its flux surfaces are spheres; no member has an elliptic axis. At X19's k^2 = 1/11 pair the
  linearized ED tangent is 9 (five gauge directions, profile weights -5/3 and the roots of 11w^3 - 22w^2 - 7w + 2)
  [ACCEPTED]; only the -5/3 line survives second order [exact | ACCEPTED, computer-assisted]; every formal or analytic
  arc through the pair is this family, so pressure cannot appear [accepted in outline] (`spherical_rigidity.md`,
  local at the centre). At k = 1 with the P2 mode the tangent is <= 14 with six profile directions; the conjugate
  weights (19 +- sqrt(697))/2 are obstructed at second order; weights -4, -2 and the -1 eigenspace are open
  [accepted in outline] (`p2_exact.txt`). These are V(B) (linear strain) statements; no nonsymmetric equilibrium.
  Files: `swarm/X81/spherical_family.md`, `swarm/X81/spherical_rigidity.md`, `swarm/X81/sphere_exact.txt`,
  `swarm/X81/sphere_jordan.txt`, `swarm/X81/p2_exact.txt`, `swarm/X81/review/spherical/pitch_vjet.txt`."
- **New fact (link [f67de93b], open item "isodynamic seeds"): "Symmetric isodynamic fields have infinite-dimensional
  V(B) (X81)."** "If K is a Killing symmetry of an equilibrium, B and K are independent, B x K = grad s on a regular
  flux patch and |B|^2 is a flux function, then v = f(s)K + g(s)B lies in V(B) whenever
  |B|^2 g' + (p + |B|^2)' g + (B.K) f' = 0; f is arbitrary. Rotations, translations and screw symmetries; every screw
  pinch. [proved | ACCEPTED] (X81 `sectors.md`, last section; REVIEW 8). A circular magnetic axis of class T is not
  isodynamic." So the linear V(B) test cannot exclude near-symmetry branching at such seeds; their nonlinear status is
  open.
- **[f67de93b] (Q6), "Open" list:** X26's shaped polynomial family is screened: d Delta != 0 excluded in every
  sector [accepted in outline]; on d = 0 and Delta = 0 five subcharts excluded over Q [accepted in outline], three
  two-prime [CLAIM] (X81 `cylinder_screen.md`, `polynomial_screen.md`, REVIEW 7). Isodynamic seeds: see the new fact.
  X20's hyperboloid at higher contact and the zero-base-strain direction at k^2 = 1 remain open (X81 adds the P2
  profile tangent at k^2 = 1, a V(B) statement).

## Open questions

1. **Strict invariant shear at a non-round Hessian.** By X26 Theorem A such a mode forces an up-down symmetric flux and
   a diagonal Hessian; non-round means ell != 1. Do the necessary equations (sixteen hodograph rows through flux degree 15, six lower
   inputs, ell, g) have a solution with ell > 0, ell != 1, g > 0, V0 != 0? It is the only sector left on reflected
   members, and it is the same question on all of T. Three msolve runs gave no answer (X79 SHU1/2 at 348 GB, HSH1/2
   at 344 GB, HXL1 at 1.28 TB).
2. **The exceptional loci of the generic exclusion** (X81 `generic_ed.md`): the chart u = A_x(0) = 0 (pure off-diagonal
   axis strain with general lambda on an asymmetric member) and the Zariski-closed set where the augmented rank drops
   below 123 (it contains the round Hessians, rank 120, and untilted rotational Jordan, rank 122). Which of them carry
   candidates? On non-reflected members also open: non-Killing lambda with a non-imaginary mixed strain ratio off the
   generic set, and horizontal Jordan fields at +-i with a complex non-imaginary ratio (at most one dimension per
   equilibrium).
3. Characteristic-zero certificates for the two-prime charts: ESN (six variables, degree 9), pure diagonal and
   reflected horizontal Jordan on their exceptional (ell, g) sets, X26's three subcharts.
4. **Generator consistency:** do the hodograph rows (X81) and X79's universal invariant-shear system define the same
   candidate set after the change (b1, b2) -> (f3, f4) and the profile conversion?
5. At k^2 = 1 (P2 mode): do the profile weights -4, -2 and the -1 generalized eigenspace integrate to further ED
   families?
6. Is there an isodynamic symmetric equilibrium with nested toroidal flux surfaces (necessarily outside class T)? Its
   V(B) would be infinite-dimensional, so the linear test says nothing there.

## What it answers

**Brief part 2 (the subfamily): answered.** The straight-isotropic members exist (one per (rho, U, V)), the continuation
across their separatrices holds, and all of them are regular (items 1-3). X79's referee's instruction to keep the
CLAIM-level exception in every round-axis statement can be lifted.

**Brief part 1 (ED system and the decision for T): the system is written and its structure found; the decision is not
reached.** Structure: per angular sector, a connection with at most five coordinates where d psi ^ dF != 0 (item 13),
an order-8 determinantal test for a fixed field (item 6), and at the axis the data close at flux degree 6 (item 10).
The k^2 = 1/11 question is answered completely: exactly one of the four profile directions integrates, to a force-free
spherical family without an elliptic axis (items 4, 5). For a member of T, a non-Killing axis germ must now lie in one
of these places:
- strict invariant shear at a non-round diagonal Hessian on a reflected member (X26 forces reflection; round Hessians
  are excluded at two primes; candidates are finite over two lower coordinates);
- on a non-reflected member: non-Killing lambda on the exceptional locus of item 9 (the u = 0 chart, the rank-drop set
  containing round Hessians) or with a non-imaginary mixed ratio; tilted rotational Jordan on its exceptional locus;
  horizontal Jordan at +-i with a complex non-imaginary ratio (at most one dimension); X79's remaining partial sectors
  (tilted translational Jordan, two-prime off its generic exclusion).
On reflected members everything except the first item is excluded (two-prime as a whole, exact in several charts).

**Brief part 3 (seeds): partly.** X26's shaped polynomial family is screened (item 7; three subcharts two-prime);
isodynamic symmetric seeds have infinite-dimensional V(B), so the linear test cannot exclude them (item 8); X20's
hyperboloid at higher contact was not screened beyond citing X20.

**Premise.** The brief asked exactly the graph's open question [cb872ec6] and X79's referee's Next steps 1-3, and the
brief notes state the limit honestly: a complete answer closes branching from analytic class-T tokamaks only, and
leaves (AX), (AX0), (AX_p) untouched. One piece of the brief's evidence was wrong in substance: its first test called
X19's k^2 = 1 field infinitesimally rigid, but that depended on the kernel-selected mode; with X17's P2 mode the tangent
has six profile directions (item 5(b)). The lane caught this. The concrete target "do the four profile directions at
k^2 = 1/11 integrate?" was the right one and is now settled.

**If the results hold.** (1) X79's round-axis results hold on all of T: the two-row test [0f918f54] decides
regularity for every member, and the finite-data bound [8e514852](c) applies everywhere, with closure at flux degree 6.
(2) No nonsymmetric QS branch can start at a straight-isotropic tokamak, nor (up to the three two-prime subcharts) at
X26's shaped polynomial tokamaks. (3) Every exceptional direction field known so far (X17, X19, X20, the spherical
family, symmetric isodynamic fields) lies outside class T; none has an elliptic magnetic axis with nested tori. An
exceptional tokamak, if one exists, sits on the thin loci listed above.

## Tools and techniques

- **Goursat parametrization of equilibria with prescribed complex characteristics** (`straight_continuation.md`): in
  u, v = x +- iz the normalized GS equation is s_uv = F(u, v, s, s_u, s_v); zero data on both lines gives a unique
  analytic member per profile pair. Any condition "s vanishes on a given pair of complex curves" can be handled the
  same way.
- **Two-scalar Saint-Venant recursion at the axis** (`axis_compatibility.md`, `axis_strain.py`): the eigenstrain of
  every angular sector, Jordan included, is fixed by the two axis amplitudes (u(0), w(0)), with no division by lambda.
  Small, exact, and it reaches flux degree 12 in seconds on a subfamily. Reusable for any symmetric family.
- **Projective-boundary rank bound** (`generic_ed.md`): an explicit solution of the weighted leading system at
  infinity and its tangent give functionals that cap the augmented Macaulay rank; one modular full-rank minor then
  gives a generic unit in characteristic zero. Applies to any weighted inverse problem with free lower data.
- **Valuation-at-p for every value of one parameter** (`two_inputs.md`): a modular minor gcd plus rational column
  normalization at 0, infinity and the bad residues turns modular minors into characteristic-zero statements for all
  values of a parameter. This is a cheap route to char-0 versions of other two-prime results with one free parameter.
- **Dilation weights and Galois classes** (`spherical_rigidity.md`): an all-orders classification of parameter arcs at
  a seed homogeneous in log radius from first- and second-order data only.
- **Geometric-axis indicial test** (`cylinder_screen.md`): for algebraic families that continue to R = 0, an exponent
  -lambda/h that varies along the axis rules out every nonzero lambda.
- **Referee pipeline** `review/straight/goursat_query.py`: build a straight-isotropic member from (rho, I, P) and run
  X79's exact two-row test; `review/spherical/pitch_vjet.py`, `x26_vjet.py`: explicit members into X79's referee engine
  `vjet.py` in seconds (positive control: the pitch family).

## Important

1. **Graph:** close [5362666b] (the subfamily exists and is regular) and remove the straight-isotropic CLAIM exception
   from [0f918f54] and [8e514852](b), as written in Relation to the graph. The CLAIM caveat that X79's review asked to
   keep in every round-axis statement is no longer needed.
2. **`swarm/X81/diagonal_exact.py` is broken at HEAD** (NameError; corrupted line 108 since commit fdfe005). The
   committed logs are valid (they reproduce with commit a5303ca), but the w = 0 horizontal exclusion cites this script;
   it should be repaired before the merge cites it, or the merge should cite the a5303ca version.
3. **No more runs of the all-Hessian strict invariant shear input** (failed at 348 GB, 344 GB twice, 1.28 TB). Only a
   reformulated system, calibrated on the workstation first (Next steps 1).
4. **New, for Q6:** every symmetric isodynamic field, every screw pinch included, has infinite-dimensional V(B); and a
   force-free spherical family carries a non-Killing mode at every member. Both are new exceptional symmetric data
   (outside class T).
5. The brief writer's first test ("X19 at k^2 = 1 is infinitesimally rigid") must not be cited: it depends on the
   selected mode. It is not in the graph.

## Next steps

1. **Do not rerun the all-Hessian strict invariant shear system as it is.** It has failed at 348 GB, 344 GB (twice) and
   1.28 TB. If the project keeps Q6 alive, the next step is the lane's own proposal, done on the workstation first:
   reduce the higher hodograph obstructions in the four-generator module 1, X, X^2, Y over (b1, V0, b2, S1, ell, g)
   (result.md, `shear_conics.md`), keep the relations, measure the reduced matrices, and only then size a cluster
   job. A few hours of workstation time. In parallel, cheaply: the generator-consistency check of open question 4 (an hour).
2. **Characteristic-zero certificates for the two-prime screens** that carry the reflected result (ESN1/2, RSH1/2 and the
   reflected charts) and X26's three subcharts: sparse Nullstellensatz lifting, or the valuation-at-p device of
   `two_inputs.md` where one parameter is free. Short lanes; only worth it if the strict-shear question gets settled,
   since the reflected statement is not complete without it.
3. **Asymmetric class T:** the u = 0 chart and the rank-drop locus of `generic_ed.md` (open question 2), and the tilted
   rotational Jordan strain pencil at its pivot roots (result_2's estimate: one to two days, 16-64 GB).
4. **Strategy (my view).** Q6 for tokamaks is now a large elimination on thin exceptional loci, with no candidate in
   sight; every exceptional direction field found so far (X19, X20, X81's spherical family, isodynamic fields) lives
   off class T. Closing it would complete the near-tokamak statement but would not touch (AX), (AX0) or (AX_p). I would
   give it at most item 1 (a workstation day) and spend lanes on the main questions. The straight-isotropic and
   spherical results should go into the graph now.
