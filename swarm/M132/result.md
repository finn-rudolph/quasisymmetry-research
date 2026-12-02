Last updated 2026-12-02 14:10 by M132 (Claude Opus 5.5)

# M132 result: the stellarator-symmetric (R4) at all constants and all W

## The main finding (put first)

**(R4) has a real non-Killing solution with h_F < 0, and it is the stellarator-symmetric candidate of the brief.**
The p = 13 candidate is an exact point of V over the real quadratic field Q(sqrt D), D = 42749544067441 =
71 * 593 * 1015356247. X^j Xi_4 = 0 holds for all j >= 1 (exact proof, below). In one real embedding every datum is
real and h_F = -0.2805 < 0: an elliptic, stellarator-symmetric, non-Killing integral curve of X along which Xi_4 is
constant, with W = 4 k gam != 0 and Q != 0. So (R4) [da2ce361] as posed ("none with h_F < 0") is **false**, over R
and over C, at special constants: Job S's "ALL KILLING" was the generic picture only, as the critic warned.

**But its axis is a helix, and its data blow up at finite s.** Along the orbit |K| = 1 and K' = i tau K with tau
constant: curvature 1, torsion tau = (51/14) gam = 0.03172 (k = 1 chart). With u = g/K = x + i gam, the level-2
equations reduce to the Riccati equation x' = C - x^2, C = KC1 = h_F + gam^2 - 4 bet gam = -0.2801 < 0, so
x = -sqrt(-C) tan(sqrt(-C) s): g/K has a pole at s = 2.968. Killing is exactly C = 0 (then u is constant). A helix
with tau != 0 is not closed, so this solution cannot be the germ of a closed-axis counterexample, for the same
reason as the Killing ones (M126 Cor. 3.1). **The route (R4) -> (N_sigma) survives with "Killing" replaced by
"Killing or helical axis".**

**The helical-axis solutions are classified at all constants (exact):** in the general (R4) (all seven constants,
W != 0, Q != 0) every non-Killing integral curve with a helical axis and Xi_4 constant is the orbit of one of 4
points in the k = 1 chart: the candidate's two Galois conjugates and their sign images; omega_G = l_FG = 0 for all of them.
Singular-certified char-0 Groebner bases.

**Census (no exceptional set in constants or W, F_p-points only):** at p = 13 the non-Killing F_13-rational orbits
of V are exactly the two helical ones (both charts); at p = 17 there is none (17 is inert in Q(sqrt D)); at p = 29
(k = 1 chart, cluster) none. Further cluster censuses (p = 29 twisted, 37, 41, 53, 61, both charts) are running or
requested.

**Pitfall (affects the brief's census):** the dilation chart k = 1 sees only the F_p-orbits that have an F_p-point
with k = 1, about half of the F_p-rational orbits. The second conjugate of the candidate at p = 13 is such a missed
orbit. A twisted chart (gam = sqrt(nu) g, bet = sqrt(nu) b) closes the gap (`lane/twist_test.py`,
`census_slice.py --twist`).

The restated question, which carries the (N_sigma) route:

> **(R4_sigma^hel)** Is every point of V Killing or one of the 4 helical points? Equivalently: does every
> stellarator-symmetric level-<=4 germ with W != 0 and Q != 0 at a symmetry point have a helical axis?

All data agree with yes (census p = 13 both charts, p = 17 both charts; Job S at one constant point). Not decided
over C at all constants (the top rung is out of reach; below).

## Results, evidence levels, files (all in `swarm/M132/lane/` unless noted)

1. **Fast evaluator.** `hz.py`: online Hurwitz series of X^j Xi_4 at any modulus and any start state (O(N^2) per
   node). Agrees with `brief/hurwitz.py` at 20 random F_13-points to order 14. Exact mod p, internally checked.
2. **13-adic lift.** `newton.py`: quadratic Newton on N_2..N_16 (Jacobian rank 8 mod 13). At 13^4096:
   X^j Xi_4 = 0 mod 13^4096 for all j = 1..40, though only j <= 16 entered the lift. `lift_p13_64.json`,
   `lift_p13_512.json`. Exact 13-adic, internally checked.
3. **Algebraic recognition.** `algdep.py`, `exact_point.py` -> `exact_point.json`: each of gam^2, bet^2, gam*bet,
   rho, h_F, h_FF, omega_F, l_FF, l_GG (k = 1) satisfies a quadratic over Z, all with the same squarefree
   discriminant D (LLL at 13^512; stable between 13^40 and 13^64 where tested). Exact once checked (item 4).
4. **Exact check over the number field.** `exact_check.py` (`exact_check_N30.txt`): fmpq_poly arithmetic in
   Q(sqrt D, i)(gam), no prime, no rounding: X^j Xi_4 = 0 for j = 1..30 in both conjugates; Xi_4 != 0. **Exact.**
5. **Structure: the orbit ideal.** `orbit_ideal.py` (orbit to order 80, mod p = 10^15 + 37): 15 independent
   polynomials of degree <= 2 vanish on the orbit; K Kb and K gb - Kb g are constant; Q = K(g - i tau K)/2.
   This is where the helical axis was read off. Exact mod one large prime (CLAIM-level read-out; superseded by 6-7).
6. **The helical ansatz and the all-orders proof.** `helical_flint.py` -> `helical_system.json`. Ansatz (k = 1,
   U(1)-covariant): K = e^{i w s}, g = K u, u = x + i y, Q = K^2 (u - i w)/2, Q' = K^2 q1(x),
   q1 = i w u + w^2 + (C - x^2)/2, J = j(x); then the level-2 equations hold identically with x' = C - x^2,
   C = h_F - y^2 + 2 w y, and y is constant; the level-3 equation for Q'' is solved for J (Q2 = i J/Qb + R).
   What remains are identities in x: L3b (conjugate level 3), L4 (J'), XI (d Xi_4/dx = 0): 4 + 8 + 11 coefficient
   equations in (w, y, h_F, h_FF, omega_F, l_FF, l_GG). `helical_check_candidate.py`: at the candidate
   (w = gam - 2 bet, y = gam) all 23 vanish **exactly** over Q(sqrt D, i, gam), both conjugates; and rho = q1(0),
   J(0) = j(0) = 0 exactly. Hence the Fix point lies on the ansatz curve, the curve is invariant, Xi_4 is constant on
   it: **X^j Xi_4 = 0 for all j >= 1 (exact proof, given the derivation).** The derivation is short and written in
   the docstring of `helical_flint.py`; I checked the level-2 part by hand (in `NOTES.md`) and the whole against the
   independent orbit relations of item 5 and the direct exact values of item 4. Not refereed.
7. **Helical classification at all constants.** `helical_solve.py` (msolve), `certify_helical.py` (Singular,
   `qslib.singular.check_basis`, both inclusions), inputs and bases in `runs/`:
   - symmetric system, guards C (non-Killing), y = gam, y - w = 2 bet: vdim 4 at p = 65521, 1073741789 and in char 0;
     char-0 basis `runs/helical_0_sym.ms.out`: 14 w = 51 y (so bet = -37 gam/28), h_F, h_FF, omega_F, l_FF linear in
     l_GG, 296551187647568 l_GG^2 - 5637080828074962 l_GG + 23792348353223299 = 0,
     20595391 y^2 + 68600 l_GG - 435512 = 0: exactly the candidate (both conjugates, both signs). Certified.
   - Every x-coefficient of the symmetric identities is purely real or purely imaginary, so the real/imaginary
     split is valid over C; the complex form (re + ii im, ii^2 = -1) gives vdim 8 = 4 x 2. Certified.
   - general (R4): `helical_flint_general.py` -> `helical_system_general.json` (omega_G, l_FG symbolic; complex form
     required, since mixed coefficients occur): vdim 8, omega_G = l_FG = 0, the same 4 points. Certified
     (`runs/helical_gen_cx_0.ms`).
   - C = 0 with x non-constant (general, complex form): unit ideal, certified. x constant gives Killing; y = w gives
     Q = 0 at x = 0 (the excluded stratum).
   **Exact** (char-0 bases checked by Singular), conditional on the derivation of the system (item 6). The
   derivation is tested against the full field (`helical_family_test.py`, p = 101): 8 random points of the
   {L3b, L4} family all give orbits that are helical to order 20 under hz.py (which knows nothing of the ansatz),
   and Xi_4, X Xi_4, X^2 Xi_4 agree with the XI rational function at all 8 (exact mod p, internally checked).
8. **The real solution** (`solution_data.py`, `solution_data.txt`). Embedding sigma+ (k = 1, gam > 0):
   gam = 0.0087071, bet = -0.0115058, rho = -0.139305, h_F = -0.280547, h_FF = -0.808435, omega_F = 3.961015,
   l_FF = -2.878916, l_GG = 6.325810; W = 0.0348285; tau = 0.0317188; C = -0.280070; first pole of g/K at
   s = 2.96815; J = -x (0.0202129 x^2 + 0.0056610). In sigma- gam^2 < 0: not real. h_F < 0 in both.
   Solution along s: K = e^{i tau s}, g = K (x + i gam), x = -sqrt(-C) tan(sqrt(-C) s), Q = K^2 (x + i gam -
   i tau)/2, Q' = K^2 q1(x), J = j(x). Numerical to 1e-12 (from the exact values).
9. **Census, both charts.** `census_slice.py` (the brief's census, sliced, int16 storage, `--twist`),
   `../cluster/census.sh`, `census_merge.py`.
   - p = 13, k = 1 chart, 4 slices (`scratch/c13/`): identical to the brief's full run (24,336 Killing points all
     survive; 130 non-Killing after N_12; 116/10/2 fail at orders 14/16/18; 2 survive to 30, both helical).
   - p = 13, twisted (`scratch/c13t/`): 24,336 Killing points all survive; 128 non-Killing after N_12; 102 fail at
     14, 24 at 16; **2 survive to order 30, both helical**: the sigma- conjugate, (g, b, rho) = (1, 1, 5),
     c = (8, 0, 10, 4, 10).
   - p = 17, k = 1: the brief (`brief/census_p17_K12_H30.txt`): none. Twisted (`census_out/census_p17_twisted.txt`,
     8 slices, nu = 3): 73,984 Killing points all survive; 256 non-Killing after N_12 (model 256); 246 fail at
     order 14, 10 at 16: **none** survives. So at p = 17 V has no non-Killing F_17-rational orbit (both charts).
   - p = 29, k = 1 chart (cluster C29, 64 slices, 26 min; `rounds/R14/cluster_out/M132_C29/`): 659,344 Killing
     points (= 28^2 29^2) all survive N_2..N_12; 850 non-Killing after N_12 (model 784); 816 fail at order 14, 30 at
     16, 4 at 18: **none** survives (D is a non-residue mod 29: expected).
   Exact mod p (each condition), internally checked; the census statement "no non-Killing non-helical F_p-orbit"
   is a CLAIM per prime.
10. **Ladder rung 1** (k = 1 chart, constants on a random line; `gen_rung.py`). Inputs at p = 65537 (seed 7): N_2..N_12
    in (gam, bet, rho, t), at most 6,732 terms, degree <= 32 (Job S: degree up to 47 in four unknowns). Controls
    `kill` and `ctl`: the same basis, vdim 56 weighted (positive control OK). On the workstation the decisive `rab`
    was killed at the 2.6 GB cap. **Cluster R1: `rab` = [1] at 65537 (84 s, 3.7 GB, 32 cores) and 65521 (120 s);
    controls equal at both** (`rounds/R14/cluster_out/M132_R1/`). CLAIM (two primes): every point of V over a random
    line of constants is Killing, so no non-Killing component of V has an image of codimension <= 1 in the constant
    space (k = 1 chart). Rungs 2, 3, 4 requested (`cluster/rung.sh`, README "R2, R3, R4"); rung 1 being this cheap,
    rung 4 (7 unknowns, K = 18) may be in reach; the helical points (codimension 5) stay invisible up to rung 4.

11. **Positive control of the decisive read-out** (`gen_rung.py --d 0 --consts`, p = 65537): at the helical constants
    (one conjugate reduced mod p; k = 1 chart; unknowns gam, bet, rho; N_2..N_12) the main system has vdim 2 (the
    helical pair: rho = 18167, gam = -21256 bet, bet^2 = -45901; `fixed_helical_p65537_main.txt`), there is no
    Killing point, and the Rabinowitsch run with target sum c_i KC_i is NOT unit. So the rung pipeline does detect
    such points when they lie on its plane. Exact mod p.

## Proof that the candidate lies in V (all orders)

**Theorem A.** Let P* be the candidate (k = 1; gam with gam^2, bet = (gam*bet)/gam, rho and the five constants as in
`lane/exact_point.json`, in either embedding of Q(sqrt D)). Then X^j Xi_4(P*) = 0 for every j >= 1, and P* is not
Killing.

*Setting.* X is M126's field (Prop. 7.1) as exported by X64 (`swarm/X64/lane/r4_exact.json`): K' = g - 2 Kb Q,
Kb' = gb - 2 K Qb, g' = h_F K - 2 gb Q, gb' = h_F Kb - 2 g Qb, Q' = Q1, Qb' = Qb1, Q1' = Q2, Qb1' = Qb2,
J' = (Q2 Qb1 - Qb2 Q1)/(2i) + ImQQ3, all in the complexified sense (barred variables independent), with
omega_G = l_FG = 0. For mu in C^* let R_mu multiply K, g by mu, Kb, gb by 1/mu, Q, Q1 by mu^2, Qb, Qb1 by mu^-2 and fix
J. Every monomial of Q2, Qb2, ImQQ3, Xi_4 has U(1)-weight 2, -2, 0, 0 (`lane/u1_weights.py`, exact), so R_mu maps
integral curves to integral curves and Xi_4 o R_mu = Xi_4.

*The curve.* Put C = h_F - y^2 + 2 w y and, for x in C, u = x + i y, ub = x - i y, q = (u - i w)/2,
qb = (ub + i w)/2, q1 = i w u + w^2 + (C - x^2)/2, qb1 = -i w ub + w^2 + (C - x^2)/2. Q2 is affine in J with
J-coefficient i/Qb, so there is a unique rational j(x) with Q2(1, 1, u, ub, q, qb, q1, qb1, j) =
2 i w q1 + (i w - x)(C - x^2) (identity L3). Let Phi(x) = (1, 1, u, ub, q, qb, q1, qb1, j(x)).

*Lemma.* If the identities in x
  L3b: Qb2(Phi(x)) = -2 i w qb1 + (-i w - x)(C - x^2),
  L4 : J'(Phi(x)) = j'(x)(C - x^2)
hold, then for every solution x(s) of x' = C - x^2 with q, qb != 0 the curve gamma(s) = R_{e^{iws}} Phi(x(s)) is an
integral curve of X.
*Proof.* Componentwise, using the equivariance (the right-hand sides at gamma(s) are R-images of those at Phi(x)):
K = e^{iws}: K' = i w K and g - 2 Kb Q = e^{iws}(u - 2q) = i w K. Kb likewise. g = e^{iws} u:
g' = e^{iws}(i w u + x') and h_F K - 2 gb Q = e^{iws}(h_F - 2 ub q), with 2 ub q = (x - i y)(x + i y - i w) =
x^2 + y^2 - i w x - w y, so h_F - 2 ub q = C - x^2 + i w u: equal since x' = C - x^2. gb likewise (ub' = x').
Q = e^{2iws} q: Q' = e^{2iws}(2 i w q + x'/2) = e^{2iws} q1.
Q1 = e^{2iws} q1: Q1' = e^{2iws}(2 i w q1 + (i w - x) x') = e^{2iws} Q2(Phi(x)) = Q2(gamma) by L3; Qb1 by L3b;
J = j(x): J' = j'(x) x' = J'(Phi(x)) = J'(gamma) by L4 and weight 0. QED.

*Proof of Theorem A.* `lane/helical_check_candidate.py` verifies exactly, in Q(sqrt D, i)(gam) and for both
conjugates, with w = gam - 2 bet and y = gam: all x-coefficients of L3b (4), L4 (8) and of the numerator of
d/dx Xi_4(Phi(x)) (11) vanish; rho = q1(0); j(0) = 0. So Phi(0) is P* (g = i gam, Q = q(0) = i bet, Q1 = rho, J = 0),
and by the Lemma and uniqueness of integral curves the curve of X through P* is gamma, with x(s) the solution of
x' = C - x^2, x(0) = 0. Along it Xi_4(gamma(s)) = Xi_4(Phi(x(s))) is constant (XI). Hence X^j Xi_4(P*) = 0 for
j >= 1. P* is not Killing: KC1 = C != 0 (exact). QED.

Independent confirmations of the conclusion: X^j Xi_4(P*) = 0 exactly for j = 1..30 by direct Hurwitz series over
the number field (`exact_check.py`); mod 13^4096 for j <= 40 (`newton.py`); M126's pre-reduction residuals C3, w11,
e12, e03 vanish along the orbit (`m126_check.py`); float64 integration (`real_orbit.py`). All of these use M126's
derivation of the level-<=4 equations; a re-derivation from the QS and vacuum equations is the referee's.

## What this says about the structure (graded)

- **Exact:** level 4 is not rigid in the stellarator-symmetric class: there is an isolated (rigid: Jacobian rank 8)
  real elliptic non-Killing solution at special constants. It is not near any Killing solution (C = -0.28).
- **Exact:** its mechanism is a one-parameter reduction: helical axis + Riccati equation for Re(g/K), with the level-3
  and level-4 equations and Xi_4 becoming polynomial identities in x. That system has exactly these solutions.
- **Exact mod p (`helical_layers.py`):** how the layers cut the helical family (symmetric, 7 unknowns w, y, h_F, h_FF,
  omega_F, l_FF, l_GG): the conjugate level-3 identity L3b gives 2 equations (omega_F = 2 - 7 h_F - 2 w^2 - 4 w y +
  4 y^2 and one fixing h_FF): a 5-dimensional family. With L4 (J') it is 2-dimensional (h_FF, l_FF free; h_F, w fixed;
  finitely many omega_F, y, l_GG): helical-axis integral curves of X exist on a 2-parameter family of constants. The
  constancy of Xi_4 (XI, the E4 equation of M126 (III)) cuts this to the 4 points. So level 4 without (III) is far
  from rigid on helical axes; (III) is what makes the solution isolated.
- **Heuristic, strong:** the obstruction to closure at level 4 is the axis, not the field: both known kinds of
  solutions of (R4) (Killing, helical) have helical axes. (R4_sigma^hel) is the natural replacement of (R4_sigma).
  The census is consistent with it at every prime tested.
- **Heuristic:** the candidate's field Q(sqrt D) with large discriminant and heights about 10^13-10^25 looks like a
  "random" quadratic point of an overdetermined system, not a special symmetric object; the structure is in the
  ansatz (a 7-unknown system with 23 equations that happens to have a quadratic solution pair), not in the numbers.
- **Exact, a third closure obstruction:** M126's level-2 loop identity (Thm 9 input, result.md of M126:
  h_F = <(Re g/K)^2> + omega_0^2 <kappa^-4> - 2 omega_0 <tau kappa^-2>, means over any closed axis, omega_0 = W/4)
  is, on a helical axis (kappa = 1, tau = w, omega_0 = gam = y), the mean of the Riccati equation x' = C - x^2:
  C = <x^2> >= 0. The real point has C = KC1 = -0.2801 < 0, so the loop identity excludes it directly (besides the
  helix and the tan pole). Any closed helical-axis germ needs C >= 0, and C > 0 gives x = sqrt(C) tanh(...), not
  periodic: on closed axes the helical family collapses to C = 0, x = 0, i.e. Killing.
- **For X67 (closure at finite W):** a real elliptic level-4 solution with W != 0 exists; any closure identity must
  hold for it or exclude it by the axis (it is a helix with tau = 0.0317, which cannot close, and its data have a
  pole at s = 2.968).

## The critic's test

- **Top rung over C:** not reached. Ladder rung 1 (codimension <= 1): ALL KILLING at two primes (CLAIM); rungs 2-4
  requested. A [1] at rung 4 would leave only non-Killing points over isolated constants, as the helical ones.
- **Census:** p = 13 (both charts), p = 17 (both charts), p = 29 (k = 1 chart): the non-Killing F_p-rational orbits
  of V are exactly the helical ones (none at 17 and 29, where D is a non-residue). What can hide: a non-Killing component with no F_p-rational orbit at every tested prime. A
  component of positive dimension has about p^dim points over F_p when it is defined over Q, so it is excluded at
  these primes with high confidence if it is geometrically irreducible over Q; a component defined only over a number
  field F (conjugate components) has F_p-points only at primes with a degree-1 prime of F. An isolated orbit over a
  field F of degree d is seen at p with probability equal to the Chebotarev density of Galois elements with a fixed
  point: about 0.63 for S_d, 1/2 for d = 2, as low as 1/d for a cyclic field. With both charts and m primes the
  miss probability per orbit is at most (1 - delta)^m: about 0.4^m for S_d-type orbits, 2^-m for quadratic ones,
  (1 - 1/d)^m for cyclic ones of degree d (not excludable by a census). Before this lane the k = 1 chart alone
  roughly doubled these miss rates.
- **A non-Killing candidate:** yes, and it is real and elliptic. Level 4 is not rigid in the symmetric class. But the
  candidate fails at closure through its axis (helix) and its blow-up, so the (R4) route to (N_sigma) needs the
  restated (R4_sigma^hel), not level 5. Where a counterexample to (R4_sigma^hel) could live: the hidden orbits of
  the previous item, and the stratum Q = 0 at both symmetry points (W = 0 is not a QS germ, see the scope).

## The scope (brief item 3)

- W = 0 at a symmetry point: W = 4 Im(Kb g) is a first integral of X, so W = 0 at one point means W = 0 on the whole
  germ. M126 defines a QS germ with W != 0 on the axis (result.md line 133; W != 0 is what identifies u with the
  field Z built from the near-axis data, line 540), so this stratum contains no QS germ: nothing to close. (For the
  helical points, W = 0 would also force tau = 51 gam/14 = 0.)
- Q = 0 at a symmetry point (bet = 0): X has 1/Q, 1/Qb. If Q = 0 only at isolated points of the axis, the other
  symmetry point (or a non-symmetric point, where Q != 0) can be used: a symmetric orbit passes two symmetry points per
  period if periodic, but a non-periodic germ need not pass a second one. A chart with Q not inverted is needed
  (M126 Thm 6 covers Q = 0 on an arc only). Not closed here.
- In the helical classification, y = w (Q = 0 at x = 0) is exactly the excluded stratum.

## What failed or was not done, with scope

- **Top rung over C** (8 unknowns, K >= 18): not attempted. Rung 1 took 2 min (Job S: 5 min), so the brief writer's
  estimate (10^3-10^4 x Job S) may be pessimistic; R2-R4 measure the growth per rung.
  The helical points must be guarded (they are non-Killing points of V): add the guard
  378254065877 omega_F^2 - 2889266257719 omega_F + 5509756883844 (their omega_F minimal polynomial) to any decisive
  top-rung input, else the expected answer is non-unit.
- **Ladder:** rung 1 done ([1] at two primes, 2 min). Rungs 2-4 requested; their cost is not yet measured. Heuristic
  growth: fixed constants (3 unknowns, K = 12) 1.3 s on 4 threads; rung 1 (4 unknowns, K = 12) about 100 s on 32
  threads and 4 GB; if each further unknown with K + 2 costs a factor 30-100 again, rung 2 is hours, rung 3 days to
  weeks, and the top out of reach. R2's time decides whether R3 is worth submitting.
- **Structure of V beyond the helical family:** no argument that every point of V has a helical axis.

## Unfinished runs; pending cluster requests

- Cluster (`cluster/README.md`): C29, C41 (2 jobs), C37 submitted 13:18 (k = 1 chart); C29t, C41t, C37t (twisted)
  submitted 13:24. Expected: C29, C29t, C37, C37t: 0 non-Killing survivors to order 30; C41: exactly 4, all
  helical; C41t: 0. Requested: R2 (now), R3, R4 (after R2): rungs 2-4, expected [1]; C53, C53t (fast census,
  expected 2 helical survivors in each chart), C61, C61t (expected 0). Any other survivor is a new candidate: lift it with `newton.py` (change the start point), recognise it
  with `algdep.py`, test it with `orbit_ideal.py`.

## Proposed graph changes (for the merge; after a referee)

- **New fact (exact, pending referee):** "A real elliptic non-Killing stellarator-symmetric solution of levels <= 4
  (M132)": the point P* over Q(sqrt D), D = 71 * 593 * 1015356247, with h_F = -0.2805, W != 0, Q != 0; all orders
  (Theorem A); helical axis (curvature 1, torsion (51/14) gam); Re(g/K) = -sqrt(-C) tan(sqrt(-C) s), C = KC1 = -0.2801,
  so no smooth periodic continuation and no closed axis. Files: `swarm/M132/result.md`, `lane/helical_flint.py`,
  `lane/helical_check_candidate.py`, `lane/exact_point.json`.
- **New fact (exact, pending referee):** "Helical-axis solutions of (R4) at all constants (M132)": every integral
  curve of X (all seven constants, W != 0, Q != 0) with a helical axis along which Xi_4 is constant is Killing or one
  of the 4 points (P* and its images); omega_G = l_FG = 0 for them. Singular-certified char-0 bases.
- **(R4) [da2ce361]:** answered as posed: there IS a real non-Killing integral curve with h_F < 0 (P*). The sentence
  "None with h_F < 0 would make every elliptic QS germ Killing, hence (N)" stays true but its premise is false.
  Replace the open question by (R4^hel): is every integral curve of X along which Xi_4 is constant Killing or of
  helical axis? (and the symmetric (R4_sigma^hel)). Evidence: census p = 13, 17 (both charts), rung 1 [1] (two primes),
  cluster pending; Job S.
- **(N_sigma) [7f470209]:** the (R4) route needs (R4_sigma^hel) plus "a helical axis does not close" (tau != 0 at
  P*; the Killing case as in M126); P* itself is excluded from closed axes twice (helix; tan pole).
- **Pitfall (for COMMON.md, the user's decision):** a census in a chart normalised by a group action (here the
  dilation, k = 1) sees only the orbits with an F_p-point in the chart; about half of the F_p-rational orbits are
  twisted. The brief's p = 13 census missed the second conjugate of P* this way.

## Ideas not pursued; next steps

1. Referee (recommended at once): re-derive the candidate independently from M126's equations (not from the X64
   export r4_exact.json, which every code here reads), and re-derive the helical ansatz system by hand; check
   `exact_check.py` / `helical_check_candidate.py` in an own engine. 1-2 h.
2. Graph: (R4) [da2ce361] is answered (a real non-Killing solution with h_F < 0 exists, exact), and should be
   restated as (R4_sigma^hel) / (R4^hel) ("Killing or helical axis"); the (N_sigma) route then needs
   (R4_sigma^hel) plus "a helical axis does not close" (tau != 0 for all 4 points; tau = 0 forces y = 0, i.e. W = 0).
3. The census beyond p = 61: `--fast` (done: N_2 solved for l_GG, about p/3 faster) costs p^7; solving N_2 and N_4
   for (l_FF, l_GG) by a resultant would cost p^6 (another factor p/8 or so). Half a day.
4. Other one-parameter ansatze: "|K| constant, tau not constant", or "u on a conic": the orbit-ideal probe
   (`orbit_ideal.py`) applied to any new census survivor shows its structure in minutes.
5. The general (non-symmetric) (R4) census at all seven constants (10 unknowns in the k = 1 chart): out of reach by
   enumeration; the helical classification above already covers its helical part.
