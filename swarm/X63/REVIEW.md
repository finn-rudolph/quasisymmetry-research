Last updated 2026-12-01 by the referee of X63 (Claude Opus 5.5)

# X63 review: X59's hyperbolic mechanics does not lift to W != 0

Refereed: `BRIEF.md` (= `lane/BRIEF.md` without its start-time lines), `lane/result.md` (166 lines), `lane/NOTES.md`
(one status line), `lane/INBOX.md` (empty), `lane/check.py`, the attachments (`X60_BRIEF.md`, `X60_result.md`,
`polys/`, `X59_result.md`, `degenerate_axis.md`) and `statements/degenerate_axis.dictionary.md`. Compared with
`swarm/X60/REVIEW.md`, `swarm/M126/REVIEW.md` ((S4.1), (LM), Theorems 5 and 13, Proposition 7.1 and (R4)),
`swarm/X59/REVIEW_2.md` and the graph index. X61's and X62's files were not touched.

All runs pinned to cores 16-19 under a 2 GB cap (`systemd-run --user --scope -p MemoryMax=2G taskset -c 16-19`; not
`swarm/sw run X63`, which would pin to the lane's old block 0-7, now another referee's). My files are in `review/`:
- `rerun.log`: `sha256sum -c lane/SHA256SUMS.txt` all OK; the lane's `check.py`, rerun on a scratch copy: "C3 equals
  the finite-W balance, coefficient by coefficient", 0.5 s.
- `check_balance.py` (3.8 s; log `check_balance.log`): an independent exact check. It does not use the lane's
  evaluation-point frame rotation. Every quantity is written globally in the parallel frame of `polys/README.md` as a
  rational function of K, g, Q_j and conjugates (sigma = 2Q conj(K)/K, p + iq = g/K, c = Im(conj(K) g)) and
  differentiated with the level-2 derivation of `attach/polys/ring.py`. It verifies (1), (2), 2uE' = 2uR' + x, the
  balance (3)-(4) against C3, the identification U = U_0, V = V_0 with X60's (9), b = zeta' - K(zeta) = 2iu sigma,
  the work formula (6), and the derivative identity behind (11).
- `check_sign.py` (2 min; log `check_sign.log`): numerical tests of (10)-(13) and examples (below).
- `compare_level2.py` (41 s; log `compare_level2.log`): (10) against the level-2 identities (LM) and (S4.1).

C3 itself is M126's level-3 polynomial: two independent derivations (M126 review, verdict 4) and X60's tube
operators (X60 review, verdict 1). The lane's identity and mine are rewritings of it.

## Summary

- **Main answer: no, and the proof is complete for level 3.** At W_0 = 4c != 0, level 3 on the curve of metrics
  zeta = m + iu (u = kappa^-2) reads exactly
  Lambda' + 2uq Im(conj(sigma) sigma') = P(zeta, zeta'). Here sigma is the quadrupole in the Frenet frame,
  Lambda = 2uE' + 5upR, and P is an explicit function of position and velocity. The middle term is a work form on
  the velocity planes whose vertical curvature is c dv_m ^ dv_u, that is c u^2 times the hyperbolic area form. No
  change of Lambda by a function of position and velocity removes it. Consequently level 3 has no nonconstant
  finite-order local first integral. No finite-order quantity has a rate fixed by position, even with Killing-moment
  coefficients chosen per solution. Not even a first-order deformation in c of X59's limiting integral exists.
  **ACCEPTED** for the balance and the first-integral theorem: the exact identity was reproduced by an independent
  route, and I read the proof line by line (it is short). The prescribed-rate and first-order statements are
  accepted in outline.
- **What this means.** X59's energy law is an artefact of the limit. The magnetic coefficient and the dilation drift
  are built on it, so they have no foundation at W != 0. The joint system of levels 3 and 4 is not covered. The
  phrase "joint first integrals" is the wrong question there, see "What it answers".
- **The sign criterion (10) is correct, natural and sharp on helices.** **ACCEPTED.** The criterion: if M != 0 and
  the principal axes of the quadrupole turn, relative to parallel transport, no faster than its eigenvalue, then
  h_F >= 0. Equivalently, the developed metric curve Z is less curved than a horocycle. But **it is a level-2
  statement**. It uses no quasisymmetry beyond D^2 k = h_F k, nothing from X59's mechanics, and nothing at W != 0
  beyond k, Dk being independent. In general form it is the standard invariant-cone (quadratic Lyapunov form)
  criterion for the linearised field-line flow: it holds on a closed field line of any vacuum field. It is new to
  the project, but it is not progress on (N): level 2 is a free curve, and (N) is about what levels >= 3 exclude.
- **Route verdict (asked).** The negative is decisive for what X63 was asked: X59's mechanics cannot be lifted to all
  W. A resume on "joint level-4 identities" is not worthwhile. At W != 0, levels <= 4 are a determined vector field
  on a 9-dimensional space plus one function that must stay constant (M126 Proposition 7.1). Local first integrals
  of such a system exist for trivial reasons. What would matter is (R4) itself, or a monotone (Lyapunov) function.
  Nothing in X63 or in the limit points to one. The degenerate-axis problem remains only as a corner of (N)
  (small W, bounded constants). Its value no longer includes a structure to lift.

## Verdicts

1. **The finite-W level-3 balance (3)-(4)** (`result.md` l. 7-61). With zeta = -conj(z) = m + iu, p + iq = c zeta,
   sigma = l + in the Frenet components of M e (e = k/kappa), R = |sigma|^2, x = kappa'/kappa, E = R + 1/(4u),
   Lambda = 2uE' + 5upR:
   Lambda' + 2uq Im(conj(sigma) sigma') = P, with P as in (4) (position, velocity, h_F, h_FF, omega_F, omega_G).
   Equivalently C3 = kappa^4 (Lambda' + 2uq Im(conj sigma sigma') - P). The kinematics (1) and the Killing form (2),
   sigma = -i(zeta' - K(zeta))/(2u) with K(zeta) = h_F/c - c zeta^2, are part of the same check.
   **ACCEPTED (exact).** Lane `check.py` rerun (0.5 s). `review/check_balance.py` (3.8 s) is a second derivation of
   the rewriting, in the global parallel frame. Also U = U_0 and V = V_0 of X60's (9). So (3) is the explicit form of
   X60's constant-free A.
   The limit statement (l. 32) is right. For c -> 0 with h_F = O(c^2) and zero level-3 constants, K -> 0, P -> 0, the
   work coefficient 2uq = 2cu^2 -> 0, and (3) becomes (2uE')' = 0, X59's I-law with a_F = a_G = 0.

2. **The obstruction (6) and the period identity** (l. 63-77). On the velocity plane over a fixed position the work
   form is beta = (c/2) Im(conj(v - K) d_v v), with d_v beta = c dv_m ^ dv_u = c u^2 dA_hyp. A change
   Lambda -> Lambda + f(zeta, zeta') changes beta by -d_v f, so d_v beta is an invariant of the equation. Along a
   path the work is (c/2) Im(conj(b) b'), b = zeta' - K(zeta) = 2iu sigma. Around a closed axis
   oint P ds = c * (signed Euclidean area enclosed by the hodograph b). **ACCEPTED (exact)**:
   `check_balance.py` checks b = 2iu sigma and the work formula; the rest is two lines.
   This is exactly the term of order omega_0 the brief asked for in item 3. Its coefficient is c = omega_0 = W_0/4.
   It is present when all level-3 constants vanish. The period identity is new and exact but has no sign. It fixes
   the mean of h_FF.

3. **No finite-order local first integral of level 3** (l. 79-112). Precisely: fix c != 0 and h_F, h_FF, omega_F,
   omega_G. On the regular part R > 0 (M != 0, equivalently zeta' != K(zeta)), let F be a smooth function on an
   open set of finite-order jets of level-2-3 solutions. F may depend explicitly on s, and optionally on the position
   and Frenet frame of the space curve. If F is constant along every local solution with jets in that set, then F is
   locally constant. Vector-valued F is included.
   **ACCEPTED.** I checked every step.
   - By (3), the coefficient 2u of R'' never vanishes. So regular solutions are exactly the solutions of the
     first-order system (1), (7) for (p, q, R, Lambda), driven by an arbitrary angle theta(s) of sigma. Finite jets
     are coordinatised by (s, p, q, R, Lambda, theta, theta', ...).
   - Highest free derivatives give F = F(s, p, q, R, Lambda, theta). The theta' coefficient then gives
     (d_theta - H d_Lambda)F = 0 with H = 2uqR = 2cu^2 R != 0, hence F = F(s, p, q, R, t), t = theta + Lambda/H.
   - The drift (8) of t is quadratic in j0 = t - theta, which is not periodic in theta. Its other coefficients are
     trigonometric in theta. At fixed (s, p, q, R, t) the identity (9) is analytic in theta with constant
     coefficients F_s, ..., F_t. Hence it holds for all real theta, also for theta + 2 pi k. The k^2 and k terms give
     F_t = F_R = 0. The sin and cos terms of p', q' give F_p = F_q = 0, and then F_s = 0. I re-derived (7) and (8).
   - The frame extension (l. 112) is also right. Its drift D_T + kappa J_j + (q - sqrt(R) sin theta) J_T gives
     F_q = 0 and 2qF_p + J_T F = 0, then F_p = J_T F = 0 by varying q. Next J_j F = 0 through kappa = sqrt(c/q),
     then frame independence and grad_gamma F = 0.
   Scope: level 3 alone, local, regular data, fixed constants, finite order. Not covered:
   - levels 3 and 4 jointly, where theta is no longer free;
   - nonlocal quantities: with the hodograph area A, (Lambda + cA)' = P is again local in time;
   - identities that hold only on closed trajectories;
   - complex data.
   The class is not chosen to fail: X59's I-law lies in it at c = 0.

4. **First-order failure along h_F = -c^2** (l. 106-110). A correction Lambda + c I_1 would need
   d_theta I_1 = 2u^2 R, so I_1 = 2u^2 R theta + C. The secular term theta (2u^2 R)'_0 cannot be periodic, because
   (2u^2 R)'_0 = u Lambda + u(1 + 8uR) sqrt(R) cos theta. **Accepted in outline.** I checked the decisive
   coefficient: u' = 2u l and R' = (Lambda + l)/(2u) at c = 0. "All other coefficients periodic in theta" is asserted,
   plausible, and not written out. Missing for ACCEPTED: one paragraph listing the c-derivatives of (1)-(4) in
   (m, u, R, theta).

5. **Prescribed rates, Killing moments with coefficients chosen per solution, other groups** (l. 114-120). If
   E' = f(s, zeta) on level 3 for a finite-order E, then E = E(s). The same holds for E' = <alpha, X(zeta)> with alpha
   chosen per solution: alpha is recovered from E', E'', E''' where X, X', X'' are independent, so it is a first
   integral, hence fixed. The same holds for any finite-dimensional space of analytic moment functions (Wronskian
   argument). **Accepted in outline.** The logic is right. The genericity of the invertibility sets (the 2-jet is
   free; the Wronskian induction) is sketched, not written. This is the precise sense of "no change of energy or
   positional moments absorbs the term".

6. **Sign criterion (10)-(11)** (l. 122-139). Hypotheses: a closed axis with level-2 data, W_0 != 0, M nowhere zero.
   Write r = |M|, S = M/r and C = 2r Id - nabla S. Then
   h_F oint <Ck, k> = oint <Cg, g>, with g = Dk.
   Hence ||nabla S||_op <= 2r everywhere implies h_F >= 0, and strict inequality at one point implies h_F > 0.
   Quantitatively, h_F >= c^2 oint (2r - |nabla S|)/kappa^2 / oint (2r + |nabla S|) kappa^2.
   **ACCEPTED.** I read the proof.
   - The tensor g (x) g - h k (x) k is D-parallel. Pairing with S gives
     (<S, T>)' = <nabla S - SM - MS, T> = -<C, T>, since SM + MS = 2r Id.
   - Under the hypothesis C >= 0 with trace 4r > 0, and k, g are independent because omega(k, g) = c != 0.
   - Symbolic check of the derivative identity in `check_balance.py`.
   - Numerically, (11) holds to 9e-15 on 300 random level-2 data sets. The quantitative bound held in 41/41
     samples where (10) holds.
   - In the Frenet frame, nabla S v = i(theta' + 2 tau) e^{i theta} conj(v), so ||nabla S|| = |theta' + 2 tau|. I
     checked this by hand.

7. **The developed curve (12)** (l. 141-153). Z(s) = Phi_{-s}(zeta(s)), with Phi the flow of the Killing field K,
   has hyperbolic speed 2r and signed geodesic curvature k_g = (theta' + 2 tau)/(2r). So (10) is |k_g(Z)| <= 1.
   **ACCEPTED.** The lane's derivation is terse. I redid it with the complex form of the Levi-Civita connection.
   - nabla_Y K = (K' + iK/u)Y = i(-2q + Re K/u)Y; the real part vanishes because K is Killing.
   - The turning rate is theta' + (m' - Re K)/u + 2q = theta' + 2 tau, since Re b = -2un.
   - Numerically I developed Z explicitly by the Moebius flow exp(-s [[0, h/c], [c, 0]]). Agreement: 3e-9 for k_g,
     signed, and 8e-12 for the speed (12 random data sets, 40 points each).
   The rewriting of (3) as Lambda' + 4uqR^{3/2} k_g(Z) = P + 4uqR tau is algebra: ACCEPTED.

8. **Comparison at the farthest point (13), and the boundary case** (l. 155-160). For h_F < 0, Phi fixes
   o = i sqrt(-h_F)/|c|, and dist(Z, o) = dist(zeta, o) is periodic. At its maximum d,
   |k_g(Z)| >= coth d > 1. If h_F = 0 under (10), then |k_g| = 1 everywhere. **ACCEPTED.** This is standard
   comparison with distance circles, of geodesic curvature coth d. Numerically, all 138 random data sets with h_F < 0
   violate (10), and (13) holds at the farthest point in 138/138. This is an independent second proof of (10) for
   h_F < 0. It is also the level-2 half of the "distance to the centre" idea in `swarm/X60/REVIEW.md`, next step 4.

**Tests on examples** (`check_sign.py`, `compare_level2.py`).
- *Circle.* Killing data with tau = 0: sigma is constant, theta' = tau = 0, so nabla S = 0 and (10) holds strictly.
  This agrees with h_F = r^2 = p^2 + q^2 > 0.
- *Helical (Killing) data.* zeta is constant and theta' = 0, so ||nabla S|| = 2|tau|. Exactly
  h_F = r^2 - tau^2 (checked to 1e-13 on 200 samples). So (10) is equivalent to h_F >= 0 on helices: the criterion
  is sharp. This is the constant-coefficient "rotating saddle": eigenvalues +-sqrt(r^2 - phi'^2), where phi' is the
  rotation rate of the principal axes.
- *X60's spherical class.* Periodic phi, kappa = sec(phi), tau = phi', so mean(y tau) = 0. There (LM) gives h_F > 0
  for every level-2 data set. (10) holds in only 26/60 random level-2 data sets with periodic Riccati solutions.
  max|k_g(Z)| ranges from 0.17 to 3000, median 1.31. So (10) does not explain X60's class.
- *Versus (LM) and pointwise (S4.1).* Of 409 random data sets satisfying (10), 209 have c<u tau> > 0, where (LM)
  gives no sign for free. 120 fail the pointwise (S4.1) test x^2 + tau^2 <= R. So (10) is an independent level-2
  criterion, not a corollary of the known ones. It is restrictive: it holds in 41 of 162 random data sets with
  h_F >= 0.
- *No quasisymmetry.* For xi' = M xi with an arbitrary periodic symmetric trace-free M, whose principal-axis angle a
  and norm r are periodic: |a'| <= r everywhere gave a non-elliptic monodromy in 28/28 cases. 71 of the 372 others
  are elliptic. This illustrates the general form below.

## Errors and overstatements

1. `result.md` l. 5, "A separate comparison does survive", and l. 164, "a separate all-W sign class". The orchestrator's
   summary says "A sign criterion survives". Nothing of X59's mechanics survives in (10). It is a level-2 statement,
   as the lane itself says at l. 160 ("follow already at level 2"). Its general form needs no quasisymmetry:
   - Along any closed field line of any vacuum field, with xi' = M xi in a parallel frame, the form
     Q(xi) = <S xi, xi> has Q' = <(2r + nabla S) xi, xi>.
   - Under ||nabla S|| <= 2r, Q is monotone along the linearised flow. So the return map is not elliptic, and it is
     hyperbolic if the inequality is strict somewhere.
   - For a QS axis "not elliptic" is h_F >= 0. The lane's tensor g (x) g - h k (x) k is the dual form of the same
     argument.
   Correct statement: "a level-2 sign criterion, valid at every W_0 != 0; it does not use levels >= 3".
2. `result.md` l. 129, "applies at every W_0 != 0 without a condition on the higher multipoles": true but vacuous.
   Level 2 involves no higher multipoles.
3. Orchestrator's summary, "if the metric curve is regular": the hypothesis is regularity of the developed curve Z,
   that is M != 0 everywhere, or zeta' != K(zeta). It is not regularity of z.
4. `result.md` l. 3, "Level 3 already breaks the proposed hierarchy": correct for level 3 alone. It should not be read
   as a statement about levels 3 and 4 jointly. The lane says so at l. 164.

No mathematical error found.

## Relation to the graph

The graph has no node for (N_h), the closed-axis question. M126's and X60's (N) facts are not merged yet
(`swarm/X60/REVIEW.md`, Relation to the graph). The related node is Q8 [4b1dee36]. No fact is contradicted. X63 does
not change any of X59's limit facts: they are true in the limit, and X63 shows only that they do not lift. Proposed
entries, to sit with M126's and X60's (N) facts under Q8:

1. **Level 3 on the curve of metrics at W != 0 (X63).**
   - Statement: in the notation of X63 (`lane/result.md` (1)-(4)), level 3 with the sextupole eliminated is
     Lambda' + 2uq Im(conj(sigma) sigma') = P(zeta, zeta'), exactly, for all constants. The middle term along a
     path is (c/2) Im(conj(b) b'), b = zeta' - K(zeta) = 2iu sigma, K(zeta) = h_F/c - c zeta^2. Its vertical
     curvature on each velocity plane is c u^2 times the hyperbolic area form, invariant under
     Lambda -> Lambda + f(zeta, zeta'). Around a closed axis, oint P ds = c * (signed area of the hodograph b).
   - Grade: exact | ACCEPTED.
   - Evidence: `swarm/X63/lane/check.py`; `swarm/X63/review/check_balance.py`, `check_balance.log`, `rerun.log`.
2. **No finite-order first integral of level 3 at W != 0 (X63).**
   - Statement: for W_0 != 0 and fixed constants, every smooth local first integral of finite order of level 3 on
     its regular part M != 0 is locally constant. F may depend on s, the jets of the curve of metrics, and the
     position and Frenet frame of the axis. No finite-order quantity has its rate prescribed by position. This
     includes linear Killing moments with coefficients chosen per solution, and any finite-dimensional space of
     analytic moment functions. Not even a first-order deformation in omega_0 of X59's limiting integral 2uE'
     exists, along h_F = -omega_0^2.
   - Scope: level 3 alone (levels 3 and 4 jointly are open); local; regular data.
   - Grade: proved | ACCEPTED for the first-integral statement. Accepted in outline for the prescribed-rate,
     Killing-moment and first-order-deformation parts.
   - Evidence: `swarm/X63/lane/result.md`, sections "Why a different local energy cannot absorb the work" and
     "Consequence for Killing moments"; this review, verdicts 3-5.
   - Consequence: X59's energy law, and so its magnetic coefficient and dilation drift, are artefacts of the limit
     W -> 0.
3. **A level-2 sign criterion: strain beats rotation (X63).**
   - Statement: on a closed axis with level-2 data, W_0 != 0 and M nowhere zero, write r = |M|, S = M/r.
     If ||nabla S||_op <= 2r everywhere, then h_F >= 0; strict inequality at one point gives h_F > 0.
     Equivalently, with Z(s) = Phi_{-s}(zeta(s)) the development of the curve of metrics by the Killing flow of
     K(zeta) = h_F/c - c zeta^2, |k_g(Z)| <= 1 everywhere implies h_F >= 0. Z has speed 2r and
     k_g = (theta' + 2 tau)/(2r).
   - For h_F < 0, at the point of the loop farthest from the centre o = i sqrt(-h_F)/|omega_0|,
     |k_g(Z)| >= coth(d_max) > 1.
   - Sharp: on helical Killing data h_F = r^2 - tau^2.
   - In general form it is the invariant-cone criterion for the linearised field-line flow, valid on a closed field
     line of any vacuum field. It uses no condition of level >= 3.
   - Grade: proved | ACCEPTED.
   - Evidence: `swarm/X63/lane/result.md` (10)-(13); `swarm/X63/review/check_balance.py` (the identity),
     `check_sign.py`, `check_sign.log` (the development, (11), (13), examples).

## Open questions

1. **Levels 3 and 4 jointly at W != 0, in the right form.** On M126's 9-dimensional space W = {(K, g, Q, Q', J)}
   with its vector field X and the function Xi_4 (Proposition 7.1), is there a function that is monotone along X on
   {X^k Xi_4 = 0} away from the Killing family? That would be the W != 0 analogue of X59's dilation drift (8). Or
   decide (R4) directly. (Local first integrals of X exist trivially; "joint identities" without monotonicity
   decide nothing.)
2. **Level 3 at the farthest point.** For h_F < 0, (13) puts a point with |k_g(Z)| >= coth d > 1 at the maximum of
   the distance to o. Does the hyperbolic form of level 3,
   Lambda' + 4uqR^{3/2} k_g(Z) = P + 4uqR tau, or level 4, bound k_g at a distance maximum on closed axes? This is
   speculative. It is the only place where (10)-(13) could meet levels >= 3.

## What it answers

- **Against the brief.** The brief offered "yes" (item 2) or "no, with the exact obstruction" (item 3). The lane
  gives item 3 completely for level 3:
  - the term (verdict 2) and its coefficient omega_0 = W_0/4;
  - a proof that no other energy, Killing moment or finite-dimensional group absorbs it (verdicts 3 and 5);
  - its failure already at first order in omega_0 (verdict 4).
  The level-4 half of item 1 (the force/torque balance) is not treated. With the energy law gone, X59's level-4
  construction has no starting point: b is defined from constant E, and the dilation drift uses it.
- **Premise.** The brief asked a sharp, decidable question. Its summary of the setting checks out: level 2 is free;
  levels 3 and 4 add one and two real conditions (M126 Proposition 7.1, ACCEPTED); the limit dictionary is
  `statements/degenerate_axis.dictionary.md`. In the limit, zeta = p/c + iu has m' -> 2u tau when h_F = O(c^2),
  which is X59's mu. The brief did not foresee that the decisive answer comes at level 3 alone. Stopping after 19
  minutes was therefore reasonable: the remaining item (level 4) is a different problem, see below.
- **Comparison with known sign results.**
  - *X60's sign theorem* uses level 3 near noncircular spherical curves, with no bounds. *M126 Theorem 13* uses
    levels <= 4 near the circle, for bounded fields. Both use quasisymmetry beyond level 2.
  - (10) does not. It sits with (S4.1) and (LM): level-2 sign criteria of the type "strain beats rotation". It is not
    implied by them, and does not imply them (tests above). On spherical curves (LM) already gives h_F > 0 for every
    level-2 data set, while (10) holds only on part of them.
  - **Naturalness.** The class |k_g(Z)| <= 1 has a clean meaning: the transverse strain of the field-line flow beats
    the rotation of its principal axes, pointwise. It is exact for constant coefficients (h_F = r^2 - phi'^2). In
    H^2 the threshold is the horocycle. It is not a patch.
  - **Novelty.** The criterion is new to the project. The argument is classical in kind. For the general P, the
    identity (11) holds with any periodic symmetric form P:
    oint <MP + PM - nabla P, g (x) g - h k (x) k> = 0.
    So h_F >= 0 whenever some P makes MP + PM - nabla P positive semidefinite and nonzero. Conversely, a
    non-elliptic return map always has such an invariant cone field. The family is complete but tautological;
    P = M/|M| is the canonical choice built from M alone.
  - **Value for (N): none beyond level 2.** Level 2 is a free curve, and (N) asks which level-2 data the higher
    levels exclude. The criterion describes part of the region that linear dynamics already excludes.
- **Is the degenerate-axis route over as a route to (N)?**
  - *As a source of structure for all W: yes.* The energy law, which X59's whole mechanics rests on, has no
    finite-order continuation, not even to first order in omega_0. The proof is clean, in a class that contains the
    limit law. The lesson that does transfer was already drawn by X59's second referee: the limit "integrals"
    reflect overdetermination, not integrability. Overdetermination is also what levels <= 4 show at W != 0
    (M126 Proposition 7.1, Theorem 5).
  - *As a corner of (N): unchanged by X63.* Small W, bounded constants. Even a complete limit theorem gives (N) only
    there, and only after the bound-free scaling step (`swarm/X60/REVIEW.md`, open question 3). Its fate is for the
    X61 and X62 reviews. I see no reason to open new lanes on it for the sake of all W.
  - *A resume of X63 on level 4: not worthwhile.* Levels <= 4 at W != 0 are a determined flow X on a 9-dimensional
    space plus the constraint "Xi_4 constant" (M126 Proposition 7.1). Local first integrals exist trivially there.
    A meaningful structure would be a monotone function (open question 1), and neither the limit nor X63 gives a
    lead. M23 (round 3) found no Lyapunov function for the same system. A 2-hour hunt would most likely produce the
    patchwork the user does not want.

## Tools and techniques

- **The free-angle parametrisation of level 3** ((7)). On M != 0, the solutions of levels <= 3 are the system
  (1), (7) for (p, q, R, Lambda), driven by an arbitrary angle theta(s) of the quadrupole in the Frenet frame. It is
  an explicit form of "levels <= 3 depend on an arbitrary function". It is also a cheap way to construct level-3
  solutions numerically, for example closed ones with prescribed theta.
- **Winding test for first integrals.** Continue the identity analytically in a free angle and compare at
  theta + 2 pi k. A secular term then shows up as a polynomial in k. It is a clean, reusable way to exclude
  conservation laws of underdetermined equations.
- **The developed metric curve** Z = Phi_{-s}(zeta) and (13). It gives a geometric reading of ellipticity: h_F < 0
  iff K is elliptic with centre o. The development then turns faster than coth(d_max) at the farthest point. This is
  the natural frame for any future "distance to the centre" argument at levels >= 3 (open question 2).

## Important

- **No accepted fact is shown wrong.** All X63 results are new. The X59 limit facts stand, as facts about the limit.
- **Files in git.** Every file `result.md` relies on is in git: `lane/` was committed with the collection in
  be3d255. `lane/polys/C3.txt` is identical to `attach/polys/C3.txt`, and the sums in `lane/SHA256SUMS.txt` match.
  My `review/` files and this REVIEW.md are not committed (I do not commit).
- **Commit message be3d255** says "a level-3 sign criterion survives". The criterion is level 2, not level 3, and
  nothing survives from the mechanics (Errors 1). The record should say "a level-2 sign criterion".
- **Wording for the record.** "A sign criterion survives" should become "a level-2 sign criterion (no QS input beyond
  level 2)". The hypothesis is regularity of the developed curve (M != 0), not of z.
- **Tooling.** `swarm/sw run <ID>` pins to the lane's core file (`swarm/.state/X63.cores` = 0-7). For a referee
  assigned other cores, it would run on another agent's block. I bypassed it with systemd-run and taskset. Worth a
  `--cores` option, or a referee core file.

## Next steps

1. **Do not resume X63 on level 4.**
2. **If the project continues on (N) through levels <= 4, attack (R4) at W != 0 directly** (M126 open question 1),
   not through mechanics.
   - Shape: a computer-algebra lane that takes the X59 second referee's mod-p fibre test (`swarm/X59/review2/`) to
     M126's flow X and Xi_4 (`swarm/M126/lane/code/reduce4.py`).
   - Fix random constants mod p. Decide whether {X^k Xi_4 = 0, k >= 1} has points off the Killing family, and of
     what dimension.
   - Feasibility first, one hour: E40 has 766 monomials, and the prolonged conditions grow fast. This may need the
     cluster.
   - A "nothing off Killing" answer at generic constants would make (N) at level 4 a statement about a proper
     algebraic set of constants. That is the same shape as the limit case.
3. **Graph merge:** facts 1-3 above, with M126's, X60's and X59's (N) facts under Q8. Fact 3 must carry the remark
   "level 2; no QS input".
4. **Not recommended:** further work on (10)-type level-2 criteria (other choices of the form P). The identity
   family is complete only in a tautological sense, and level 2 cannot decide (N).
