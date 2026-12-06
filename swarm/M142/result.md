Last updated 2026-12-05 by the Theorem 1 chain auditor (Claude Opus 5.5). Not a lane, not a referee.

# Theorem 1's conclusion without (AX), once (T) holds at h_F != 0: audit of the chain

No computation was run, so there are no scripts or transcripts. The graph and every file outside this directory are
unchanged. Grades are quoted from the graph and the reviews, dated addenda included. My own readings are marked
"(audit)".

**Read.**
- `rules/COMMON.md`; `swarm/M24/theorem.md` Sec. 1, 2, 3b, 5; `statements/N_closed_axis.md` and its dictionary;
  `statements/KNOWN_THEOREMS.md` Sec. 3; `rounds/R16/STRATEGY.md`, "Three readings".
- M126: `BRIEF.md`; `lane/result.md` Sec. 1, 4.1, 4.2; `REVIEW.md` verdicts 1-7 and "The loop identity";
  `notes/torsion-obstruction.tex` (proposition and last section).
- `swarm/M132/REVIEW.md`, addendum 2026-12-02 15:25 (its end); `swarm/X53/REVIEW.md` verdict 4;
  `swarm/ORCH/review_R14_composed_claim.md` verdict 3.
- X73: `BRIEF.md` (head), `REVIEW.md` with its addendum 2026-12-05, `one_slope.md` (head).
- X75: `REVIEW.md` with its addendum 2026-12-05.
- X78: `BRIEF.md` ("The problem"), `REVIEW.md` verdicts 1, 4, C7 and the addendum 2026-12-05,
  `irregular_position.md` l. 162.
- X83: `REVIEW.md` verdict 1 and "Relation to the graph", `tree.md` (the table).
- X84: `REVIEW.md`, `REVIEW_2.md` verdicts 1-4, `REVIEW_3.md` with addenda 1-4, `slope_projection.md` l. 1-13.
- X86: `REVIEW_1.md` with its addendum, `REVIEW.md`. X88: `REVIEW.md`.
- Graph: c288533e, 7f470209, 2f15dd88, 4033d044, 9a2c8571, a6f912ca, c398917b, 90f798f4, 5c076437; 6394de0d (for
  Lemma N's footing).

## Answer

- **Yes, on the reviews' grades of 5 Dec.** Theorem 1's conclusion holds without (AX) once (T) holds at h_F != 0.
- **The chain proves more than Theorem 1.** It never uses stellarator symmetry. It gives (N) [2f15dd88] itself, and
  (N_sigma) [7f470209] as the symmetric case.
- **Every link is ACCEPTED in a review** (proved or exact). (T) at h_F != 0 is ACCEPTED in both halves (X84
  `REVIEW_3.md`, addendum 4).
- **The graph does not show this yet.** (T) [a6f912ca] is "open"; (R5) [4033d044] and (N_sigma) are "partial";
  c288533e says (N_sigma) is proved only on classes.
- **No mathematical statement is missing.** Two things are missing:
  - (a) the composition itself, written out and read by a referee. It is a pointer argument (next section). Today it
    is CLAIM, composed here.
  - (b) the graph merge, with (T) stated in the form the reviews prove.
- (N) needs (T) only at h_F < 0. Of (T)'s pieces only the surface half uses h_F != 0 (X83 verdict 1). By the reviews
  the threefold half and dim S <= 3 hold at every complex profile.

## The composed argument (for the referee)

Let (B, u) be as in M24 Theorem 1 (Sec. 5). The symmetry sigma is never used.

1. W != 0 on Gamma, and W is constant there. u = grad F x grad G / W near Gamma, so u is real-analytic. (M24 Lemma N
   (a), (b).)
2. Replace (B, u) by (B/b, b u), so |B| = 1 on Gamma; psi is unchanged. (chi, F, G) are coordinates on a tube.
   H = h(F, G) and W = w(F, G) with h, w analytic, and d psi = (h dF - G dG)/w. Gamma is elliptic iff h_F < 0. So
   h_F < 0, and w_0 = W|Gamma is real and nonzero. (Torsion note, last section; M126 (S1)-(S3).) kappa > 0, since
   4 Im(conj(K) g) = w_0 != 0 (M126 Theorem 3 (a), (b): y = kappa^-2 > 0; ACCEPTED, M126 REVIEW verdict 3).
3. In Bishop coordinates the germ satisfies every level of M126's hierarchy, since H - h(F, G) and W - w(F, G) vanish
   identically. The data are real: Kb = conj(K), Qb = conj(Q) (M126 Lemma 4.1 for real chi), and the twelve
   constants are real. So on every arc it is a real solution of levels <= 5 with w_0 != 0.
4. Q is analytic on the closed axis. If Q = 0 on an arc, u is Killing (5c076437; also 8af2d63b at level 4), which step
   9 excludes. Otherwise take an arc A with Q != 0. On A, K Kb Q Qb w_0 != 0, since K Kb = kappa^2 > 0.
5. On A the fixed-w_0 frame-quotient state is an orbit of M126's level-<=4 flow X. If the orbit is a point, kappa, tau
   and the Frenet quadrupole are constant (Killing data). Step 9 excludes this.
6. If the orbit moves, (g/K)' and (gb/Kb)' are not identically 0 on A (`one_slope.md`; real case elementary, X73
   verdict 2). On a subarc, levels <= 5 hold iff Phi = (w_0, Xi_4, M, L) is constant along the orbit (d5aef20e).
7. Let S be the Zariski closure of the orbit, at the field's own constants. S is irreducible and X-invariant. It meets
   the guarded chart, the eight fixed-profile rows hold on it, and D is not identically 0 on it.
   - If dim S = 1, the orbit is algebraic. Then the curvature is constant (c398917b), so step 9 applies.
   - If t = 1/k is constant on S, the curvature is constant on A: step 9 again.
8. So dim S >= 2 and t varies on S. This contradicts (T) at the field's profile, where h_F < 0, so h_F != 0.
9. Constant curvature on an arc of a closed elliptic axis is impossible (9a2c8571). The data are then constant on the
   arc (90f798f4), the Riccati equation with a' = 0 gives 2 tau/kappa^2 = (omega_0^2 |z|^2 - h_F)/omega_0 != 0 (M126
   Theorem 3 (b), ACCEPTED; real z, h_F < 0), and analytic continuation makes Gamma a closed circular helix with
   tau != 0, which does not exist. Killing data have constant curvature.

Hence no pair as in (N) exists, and in particular no field as in M24 Theorem 1.

## The chain, link by link

### Link 1. Theorem 1's conclusion without (AX) is (N_sigma)

- **Statements.** M24 Theorem 1 (`swarm/M24/theorem.md` Sec. 5): under its hypotheses, (P) + (B) give a
  contradiction; c288533e has (AX) at finite stages in place of (P), (B). Its conclusion without the finite input is
  "no such field". (N_sigma) [7f470209] (`swarm/M126/BRIEF.md`): no pair as in (N) with stellarator symmetry. (N_h)
  (`statements/N_closed_axis.md`): h_F >= 0 for every QS germ along a closed axis.
- **Grade.** proved | ACCEPTED.
  - Theorem 1's text against (N_sigma), clause by clause: R14 composed review, verdict 3 (it compared the guide's
    Theorem 1 with M126's brief).
  - (N) <=> (N_h): M126 REVIEW, "The loop identity" (1), last two items.
  - The weakened hypotheses (a C^1 witness, definiteness at one point): X53 REVIEW verdict 4, ACCEPTED.
- **Hypotheses, line by line (audit), M24 Sec. 5 against (N_sigma) and (N_h):**

| Clause | M24 Theorem 1 | (N_sigma) | (N_h) |
|---|---|---|---|
| Curve | closed C^2 curve | embedded closed curve | closed embedded curve |
| Field | curl B = div B = 0 on N, chi may be multivalued | the same, B C^2 | the same |
| Witness | u C^2: div u = 0, [u, B] = 0, u.B = 1 on N | the same | none; u := grad F x grad G / W |
| On Gamma | B != 0 tangent; u x B = 0 | B != 0 tangent; u parallel to B | integral curve; |B| = 1 |
| Flux | grad psi = u x B, psi C^3 | d psi = (B x u).dx | d psi = (h dF - G dG)/w |
| Ellipticity | transverse Hessian of psi definite at every point | Hessian on normal planes definite | conclusion h_F >= 0 (elliptic iff h_F < 0) |
| W, analyticity | not assumed | not assumed | W != 0 on Gamma, h, w analytic: assumed |
| Symmetry | sigma rotation by pi about l, sigma(N) = N, sigma(Gamma) = Gamma, sigma_* B = -B | sigma(Omega) = Omega, sigma(Gamma) = Gamma, d sigma B(x) = -B(sigma x) | none |

- **Match.** Exact.
  - Embedded and C^2 are automatic: Gamma is a nonstationary periodic orbit of an analytic field.
  - The sign of psi does not matter for definiteness. |B| = 1 is a rescaling that keeps psi.
  - sigma_* B = -B is d sigma B(x) = -B(sigma x). sigma_* u = -u is assumed by neither (Lemma N (b) derives it).
  - W != 0 and analyticity, assumed in (N_h), follow from ellipticity (Lemma N (a), (b); the torsion note).
- **The reverse direction (audit).** For (N_sigma) => Theorem 1's conclusion the hypotheses are identical, so nothing
  is needed. For the X53 form, definiteness at one point spreads by congruence and a C^1 witness is analytic near
  Gamma (X53 verdict 4). Then the C^2 hypotheses of (N_sigma) hold.
- **STRATEGY's hedge.** "(N) on W != 0 contains Theorem 1's conclusion wherever W != 0 at the crossing (I did not
  compare the regularity hypotheses)": the comparison above shows that they match. The qualifier is vacuous: every
  field of Theorem 1, and every pair of (N), has W != 0 on the whole axis.

### Link 2. A field as in Theorem 1 is a real elliptic solution of all levels, with h_F < 0

- **Statements.** Steps 1-3 above.
- **Sources and grades.**
  - Lemma N (a), (b) (M24 Sec. 3b): part of Theorem 1's footing, ACCEPTED as an implication (M27 Theorem A, proof l.
    180; M71 REVIEW verdict 12; read again for 6394de0d).
  - Coordinates, H = h(F, G), W = w(F, G), elliptic iff h_F < 0: torsion note, last section; M126 `result.md`
    (S1)-(S3). ACCEPTED as the (N) <=> (N_h) step (M126 REVIEW, "The loop identity" (1)). KNOWN_THEOREMS Sec. 3
    states the same.
  - The hierarchy: (L2) ACCEPTED (M126 REVIEW verdict 3); levels 3-4 exact | ACCEPTED (verdict 4); the level-5 rows
    confirmed by an independent engine (X73 REVIEW verdict 0); Lemma 4.2's coefficients -12i, -24i, -40i
    conj(K)^2 (X73 verdict 0).
- **Match.** Real, analytic, any chart, h_F < 0, w_0 real and nonzero, kappa > 0, no symmetry needed. The (R5)
  definition (4033d044) asks for an arc with W != 0 and twelve constants: met on every arc.

### Link 3. (R5) for real data at h_F < 0 gives (N)

- **Statements.** (R5) [4033d044]: every solution of levels <= 5 is Killing (kappa, tau and the Frenet quadrupole
  constant; M126 Lemma 6.1). M126 Corollary 3.1 (`result.md` Sec. 4.2): S = 0 on an arc of an elliptic axis gives a
  circular helix with tau = Omega cosh d != 0. 9a2c8571: no pair as in (N) with W|Gamma != 0 has constant curvature on
  an arc.
- **Grades.** Cor. 3.1 ACCEPTED (M126 REVIEW verdict 3). Lemma 6.1 ACCEPTED (verdict 7). 9a2c8571 exact | ACCEPTED (X73
  REVIEW, Relation to the graph). "(R5) iff constant curvature": 90f798f4 exact | ACCEPTED (X73 verdict 5). "iff a
  helical axis": M132 REVIEW, addendum 2026-12-02 15:25, ACCEPTED.
- **Match.** Exact. (N) needs (R5) only for real data, at h_F < 0, w_0 != 0, along a closed axis.
- **A precision (audit).** Step 9 needs only Theorem 3 (b) (ACCEPTED), not 3 (c), (d) (accepted in outline): constant
  data give a' = 0, and the Riccati equation then gives tau != 0 for real z and h_F < 0.

### Link 4. (T) gives (R5) on the chart K Kb Q Qb w_0 != 0

- **Statement.** On that chart a moving solution of levels <= 5 has Zariski closure S. dim S = 1 is excluded by
  c398917b with 90f798f4. dim S >= 2 is excluded by (T). A stationary solution is Killing.
- **Inputs and grades.**
  - c398917b exact | ACCEPTED (X75 verdict 1 upgraded by M137): real data, and complex data with K Kb not identically
    0.
  - 90f798f4 exact | ACCEPTED.
  - d5aef20e proved | ACCEPTED: on the guarded chart (Da Db != 0), levels <= 5 <=> Phi constant along the orbit.
  - `one_slope.md`: a stationary slope forces constant data. ACCEPTED (X73 verdict 2; complex case by the addendum
    2026-12-05). This puts every moving orbit into the guarded chart.
- **The composition.** The X78 brief and a6f912ca's text state it ("(T) is equivalent to (R5) on that chart"). No
  review grades it separately; X83's and X84's referees use it as the premise. It is a pointer argument.
- **X83 REVIEW, Relation 2: "(N) needs (T) only at real h_F < 0".** Correct for the field's own constants (real w_0).
  Two precisions (audit):
  - The charts of X78, X84 and X88 normalize delta = K gb - Kb g = w_0/(2i) to 1 by a dilation. For real data delta is
    imaginary, so that dilation is not real. It does not keep the data real or the sign of h_F: the purely imaginary
    cube root takes real h_F < 0 to real h_F > 0, the other two to non-real values. "h_F != 0" is the
    dilation-invariant condition, and it is what the reviews prove.
  - A restriction "(T) at real h_F < 0" would have to be stated before normalization.

### Link 5. The strata off (T)'s chart: (R5)'s Missing (c)

- **For a real field they never arise (audit).**
  - Kb and Qb are the complex conjugates of K and Q (M126 Lemma 4.1 for real chi; Sec. 4.1).
  - K Kb = kappa^2 > 0, since 4 Im(conj(K) g) = w_0 != 0 ((L2)). X75 verdict 1 says the same: the real case meets K Kb != 0
    automatically.
  - One-sided Q = 0 is impossible: Q = 0 iff Qb = 0.
  - Q = Qb = 0 on an arc: 5c076437 (elliptic, level 4; proved | ACCEPTED, M126 REVIEW verdict 5) and 8af2d63b (real,
    every sign of h_F, level 4; exact | ACCEPTED, X73 verdict 6).
  - Isolated zeros of Q: work on a subarc. Killing on a subarc is Killing on the germ, by analyticity. The X73 brief
    says this in its "Scope".
- **The open questions named in the prompt, for real fields.**
  - X73 open question 1 (E_6): now (T).
  - X73 open question 2 (alternative 2): algebraic orbits by c398917b, transcendental orbits by (T).
  - X73 open question 3 (zeros of k): not needed, since a nonconstant rational function has a pole (X75 verdict 1).
  - X73 open question 4 and X75 open question 3 (K Kb = 0, one-sided Q = 0): not met by real data.
  - X73 open question 5 (degree count): not needed.
- **What remains.** Over C only: the strata K Kb = 0 identically and one-sided Q = 0 on transcendental orbits. (N)
  does not need them.

### Link 6. (T) at h_F != 0: coverage of the case split

- **Form proved.** At fixed complex constants with h_F != 0 and w_0 != 0: no irreducible D-invariant S of dim >= 2 in
  the fixed-w_0 chart t c d != 0 (that is, K Kb Q Qb != 0) on which the eight fixed-profile rows hold and D is not
  identically 0. Dictionary (X78 addendum 2026-12-05): t = 1/(K Kb), c = Q Kb/K, d = Qb K/Kb, a = g/K.
- **The split.** dim S >= 4, = 3, = 2. It is exhaustive. t constant on S means constant curvature, so every orbit is
  Killing and D = 0 on S (90f798f4; X84 REVIEW verdict 1, "Inputs"). So t varies in every case below.

| Piece | Node | Covered by | Grade |
|---|---|---|---|
| dim S >= 4 | - | X88 verdict 1 (D3), from (I), (III), (IV) (verdicts 2-4) | ACCEPTED, every complex profile, h_F = 0 included |
| dim S = 2 | t, x independent; prime over t = 0 of the (t, x) projection: Dt/t and Dx bounded (log-regular) | X83 verdict 1, on X78 5(b) and C8 (X78 addenda 2026-12-04) | ACCEPTED; the only use of h_F != 0 |
| dim S = 2 | the pole of Dt/t strictly larger | X75 addendum 2026-12-05 (transverse divisors are invariant) | ACCEPTED |
| dim S = 2 | Dx has the larger or an equal pole (`slope_projection.md` l. 9: "at least as large") | X84 REVIEW verdict 1, step 1 (weighted residues) | ACCEPTED |
| dim S = 2 | x algebraic over C(t), metric slope +-1 | X73 `one_slope.md` (verdict 2, addendum 2026-12-05) | ACCEPTED |
| dim S = 2 | x algebraic, other slopes (prime at s = infinity, conic, census, transverse layer) | X84 REVIEW verdict 1, steps 2-3 | ACCEPTED |
| dim S = 2 | the whole surface fact | X84 REVIEW verdict 1 with REVIEW_3 addendum 4 | ACCEPTED |
| dim S = 3 | S dominates (t, c, d); use the prime over the generic point of t = 0 | X78 verdict 1 (addendum 2026-12-05); X88 verdict 2 | ACCEPTED |
| dim S = 3 | G, p < 1 | X78 verdict 4 | ACCEPTED |
| dim S = 3 | G, p = 1, m <= 0 | X78 C7 (addendum 2026-12-04) | ACCEPTED |
| dim S = 3 | G, p = 1, 0 < m < 1 | both positions affine: X84 REVIEW_3 verdict 3. F_0 = 0, r != 1: REVIEW_3 verdict 6, V1-V5. F_0 = 0, r = 1: X86 REVIEW_1 verdicts 1-4 (with X84 V7, REVIEW_3 addendum 2). F_0 != 0, K_0 = 0: X86 REVIEW_1 verdict 5 (with X84 V6, addendum 2) and verdicts 6-14 (11, 12 by its addendum). F_0 != 0, K_0 != 0: X86 REVIEW_1 "The K0 question" with X86 REVIEW verdicts 1-4 | ACCEPTED |
| dim S = 3 | G, m = p > 0 | X78 verdict 4 leaves m = p = 1, omega_F = 4, l_FG = -2 omega_G; X84 REVIEW verdict 2 excludes it | ACCEPTED |
| dim S = 3 | G, p > 1, m < p, omega_F != 4, p - m_+ < 1/2 | forces omega_F = 4, so empty (X78 `irregular_position.md` l. 162, inside verdict 4) | ACCEPTED |
| dim S = 3 | G, p > 1, unforced (omega_F = 4 or p - m_+ > 1/2) | conic reduction: X78 verdict 4. One stationary and one affine position only: X84 REVIEW_3 verdict 2. Excluded in region I (verdict 1), at p >= 2 (verdict 4), at 1 < p < 2 off region I (verdict 5 (a)-(e); ratios F/(VL) = 1/4, 1, -1/3 by addenda 3, 4) | ACCEPTED |
| dim S = 3 | G, forced tie p - m_+ = 1/2, omega_F != 4 | classification: X84 REVIEW verdict 5(a). Affine pair: REVIEW_2 verdict 1. Stationary-quadratic family: REVIEW_3 verdict 1 | ACCEPTED |

- **Exhaustive (audit).** m <= p always, by p's definition (X83 `tree.md`). For p = 1 the rows m <= 0, 0 < m < 1 and
  m = 1 cover all m. For p > 1 the rows m = p and m < p cover all m. Within m < p, the rows "p - m_+ < 1/2,
  omega_F != 4", "= 1/2, omega_F != 4" and "omega_F = 4 or > 1/2" cover all cases. A threefold needs one prime, so
  X83's R and I rows are not needed for threefolds (X78 addendum 2026-12-05, "The second question").
- **Every profile.** Each node is closed at every complex profile on the chart; no exceptional set is left. The G
  nodes, dominance and (D3) hold at h_F = 0 too, by the reviews (X84 REVIEW Errors 3; REVIEW_3 "What it answers"; X86
  REVIEW_1, "Setting"; X88 verdict 1).
- **Nodes I cannot trace to a review: none at h_F != 0.** Four remarks:
  - An S with D identically 0 (a family of stationary points) is covered by no review. It is not needed: it is not
    the closure of a moving orbit, and the guard Da Db != 0 of the X78 brief removes it from (T). See Errors 1.
  - Two cases are covered inside an argument rather than by a named verdict: "p - m_+ < 1/2, omega_F != 4"
    (`irregular_position.md` l. 162, read line by line in X78's addendum 2026-12-05), and the equal-pole case of the
    surface split (`slope_projection.md` l. 9).
  - Some ACCEPTED verdicts have their second engine only at sample points, or only by reading. The referees graded
    them ACCEPTED knowing this; I did not re-referee.
    - X84 REVIEW_3 addendum 2: the V6 inputs at 24 sample runs; Gamma at eight position pairs.
    - X86 REVIEW_1 verdicts 6, 8, 10, 13: their "Missing" column.
    - X84 REVIEW_3 addendum 4: step (U) read, not machine-checked.
  - The X78 addendum 2026-12-05 said three local items were still being checked. They were closed later the same day:
    X84 REVIEW_3 addenda 3-4 and the X86 REVIEW_1 addendum.

## The smallest set of statements still missing

On the reviews' grades nothing mathematical is missing for Theorem 1's conclusion without (AX). Two items stand
between the reviews and a graph entry.

1. **(a) The composition "(T) at h_F != 0 => (N)"**, hence (N_sigma) and Theorem 1's conclusion without (AX).
   - Grade today: CLAIM (composed in this audit; every input ACCEPTED).
   - What it takes: a referee reads the nine steps above against the cited verdicts, as the R14 composed claim was
     read (read-only, about an hour).
   - Pieces exist in four places, none complete: the X73 brief's "Scope" (Q = 0 and zeros of Q), X75 verdict 1 (K Kb
     != 0 for real data), the d5aef20e text (every moving real orbit has a subarc with Da Db != 0), and X83 Relation 2
     (h_F != 0 suffices).
2. **(b) (T) at h_F != 0 as a graph fact.**
   - Grade on the reviews: ACCEPTED (X84 REVIEW_3 addendum 4; X78 addendum 2026-12-05; X86 REVIEW_1 addendum; X88
     verdict 1).
   - In the graph: "open". What it takes: the pending merges, with the statement fixed as in Errors 1.

## Errors and mismatches in the wording

1. **a6f912ca, the statement of (T).**
   - It says "the fixed-w_0 chart K Kb Q Qb != 0" and "Phi constant". The X78 brief's chart also has the guard
     (Da)(Db) != 0, on which Phi is defined.
   - Without the guard, Phi is undefined on {Da Db = 0}. Read literally, a family of stationary (Killing) points of
     dimension >= 2 would then fall under (T), and no review excludes one.
   - The reviews prove other forms: X84 verdict 1 assumes D not identically 0; X88 verdict 1 and the X75 addendum use
     the rows and assume t (or k) nonconstant.
   - Proposed text: "no irreducible D-invariant S, dim S >= 2, of the fixed-w_0 chart t c d != 0 (K Kb Q Qb != 0) on
     which the eight fixed-profile rows hold and D is not identically 0". t then varies (90f798f4). X88 recommends the
     rows form (Errors, second item).
2. **a6f912ca, grade and Missing.** "open", and Missing (1)-(3) (exceptional constants; varying-centre walls,
   surfaces and irregular primes at h_F != 0; sampled sections) are behind the reviews at h_F != 0.
3. **c288533e, last note, and 7f470209, Missing.** "Without (AX) the conclusion is (N_sigma) ..., proved on the
   classes listed there", and "at CLAIM through Theorem 1, exact only off S0". Both are superseded once the composition is
   refereed: (N_sigma) follows from (N).
4. **`rounds/R16/STRATEGY.md`, "Three readings", second bullet.** The hypotheses match line by line (Link 1). "Wherever
   W != 0 at the crossing" is vacuous, since W != 0 on the whole axis.
5. **`statements/KNOWN_THEOREMS.md` Sec. 3, last sentence.** "A non-Killing level-5 solution lies on a transcendental
   orbit or, over C, on the stratum k = 0." It omits one-sided Q = 0 over C. It could say that real data avoid both.
   (Minor; I changed nothing.)
6. **X83 REVIEW, Relation 2.** Right as stated for unnormalized constants; see Link 4 for delta = 1.
7. **X84 REVIEW_3 verdict 4, "Coverage": "x = 0 identically is impossible (Dx = h_F != 0 there)".** This uses
   h_F != 0, while REVIEW_3 says every G result holds at h_F = 0 too. For a dominant threefold, x identically 0 is
   impossible at every profile (audit): Dx = h_F - x^2 + 2 beta t y - beta^2 t^2 = 0 would make y = c - d algebraic over
   C(t). No effect at h_F != 0.
8. **Superseded lists of "what stays".** These were overtaken later on 5 Dec: X88 REVIEW Relation 4 and "What it
   answers", X86 REVIEW "What follows" and Relation 2, and X78 addendum 2026-12-05 "Consequence". The latest texts are
   X84 REVIEW_3 addendum 4 and the X86 REVIEW_1 addendum.
9. **X84 REVIEW_3, Relation 1, "F_0 != 0 (then m = 1/2, omega_F != 4, K_0 = 0, ...)".** It must not be merged as
   written (X86 REVIEW_1, Errors 1). Use the X86 REVIEW_1 addendum's p = 1 item, which includes X86 REVIEW Relation 1.
10. **c288533e, headline.** "Vacuum, stellarator-symmetric, nested tori, elliptic axis": nested tori is not a
    hypothesis of M24 Sec. 5. Ellipticity gives small tori. (Minor.)

## Notes for R16's graph merge

1. **One pass, latest text wins.** In order:
   - the X73 addendum 2026-12-05 (d5aef20e note);
   - the X75 addendum 2026-12-05 (new evidence in 29f45d4d (a));
   - the X78 addenda 2026-12-04 (C7, C8), 2026-12-04 second (5(a), 5(b)) and 2026-12-05 (verdicts 1, 4);
   - X88 REVIEW, Relation 1-5;
   - X83 REVIEW, Relation 1-3;
   - X84 REVIEW Relation 1-4, REVIEW_2 Relation, REVIEW_3 Relation 1-3 as amended by its addenda 1-4;
   - X86 REVIEW_1 Relation 1 as amended by its addendum and by X86 REVIEW Relation 1.
2. **(T) [a6f912ca].** Restate it (Errors 1). Add a part "(T) at h_F != 0": proved | ACCEPTED.
   - Covers: dim S >= 4 by X88 verdict 1; dim S = 3 by X78 verdicts 1, 4 and C7, X84, X86; dim S = 2 by X84 verdict 1.
   - What stays open, at h_F = 0, is surfaces only (X84 REVIEW open question 2), if the merge accepts the reviews'
     profile-uniformity of the threefold half (Errors 7).
3. **(R5) [4033d044].** Add "real data at h_F != 0: proved", via Link 4 and Link 5. Missing becomes: over C, (T) at
   h_F = 0 and the strata of Missing (c). Add to (c): "real data never meet these strata".
4. **New fact for the composition, once refereed: "(N) from (T) at h_F != 0".**
   - Uses: a6f912ca (the h_F != 0 part), c398917b, 90f798f4, d5aef20e, 5c076437, 8af2d63b, 9a2c8571, Lemma N (in
     c288533e's footing), and (N) <=> (N_h) as 2f15dd88 states it (M126 REVIEW, "The loop identity" (1)).
   - Then 2f15dd88 (N) and 7f470209 (N_sigma) become proved, and c288533e's note "Without (AX) ..." changes.
   - Do not enter (N) as proved before a referee has read the composition (COMMON.md: a decisive claim needs a referee).
5. **Regularity note for (N), optional.** X53 verdict 4 uses no symmetry. (N) therefore holds with a C^1 witness and
   definiteness at one point, as Theorem 1 does.
6. **Consequences beyond this audit.** These are for the orchestrator and the user; I did not act on them.
   - Theorem 1's conclusion no longer needs (AX). The (AX)-route facts (S0, the container forms, the R14 composed
     claim) become a second route.
   - `rules/COMMON.md` lists (AX) as a current big open question. Only the user edits it.
   - (N) leaves open: degenerate axes (W = 0 on Gamma, Theorem 2's setting and (AX0)), pressure ((AX_p)), and fields
     without an elliptic closed axis.
