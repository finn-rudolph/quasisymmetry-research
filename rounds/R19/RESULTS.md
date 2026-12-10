Last updated 2026-12-09 21:16 by the record agent of round 19 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 19: what we understand or formalized now

Round 19 runs from the merge 272597c (8 Dec 09:58) to bc518e4 (9 Dec 20:40). Aim (`rounds/R19/aim.md`): the main
definitions and statements of the proof of (N) in Lean, no proofs; the user allowed small proofs (the witnesses; 8 Dec,
07ead64), and some lanes proved more (Sec. 1.2). Lanes and agents: `rounds/R19/LANES.md`; cluster: `rounds/R19/JOBS.md`.
Grades come from the reviews (`swarm/<ID>/REVIEW.md`; "M174 REVIEW §8" is a section of it). M163, R18's independent
lane, ended 8 Dec 00:59 after R18's close, which left it out; it is recorded here. Lean counts are from the register
`lean/STATEMENTS.md` and the files at HEAD; `lean/check.sh` passed at 9bccd2d (20:28) and was not rerun.

**In one paragraph.** (N) has a Lean statement, `QS.N` (C^∞ pairs elliptic at one point of a closed curve), written
three times independently and proved equivalent in Lean, and every node of the route to it has a frozen, reviewed
statement: 189 register rows (31 definition, 26 data, 132 statement files), all reviewed (statements and definitions
FAITHFUL, a few after edits; data reproduced from their generators), all frozen. The route is fixed: the core is
(T*_4), the four-row form (M163 REVIEW, S4); (T0), which would have removed the threefold and surface nodes, stays
open (M166); the surfaces need neither foliated models nor Fuchs theory (M176, in outline). In Lean, `QS.N` follows
from seven statements (`TopInputs`, `Level2`, `Bridge`, `QZero`, `TCore`, `TCurve`, `TConstCurv`) by two
kernel-checked compositions; below them sit leaf statements and the compositions into five of the seven (`TopInputs`
is one statement; `TCore`'s leaves exist, its composition does not). The certificate layer has one polynomial format
(M169's `CPoly`; kind 8 stores M173's integer and packed rows) and kernel checkers for kinds 1-8, 10, 11 of S5's 16,
with soundness proved for kinds 1-6; kernel cost is measured at full size (M167, M173). 74 statements are `sorry`:
every leaf and hypothesis; proved are the two compositions, `CertA1`, the soundness of kinds 1-6 and the witnesses.
Reviewing the Python checkers against the Lean soundness statements exposed gaps (graph tools eb941ee0, dc6ef8d6
disputed in the round, f96b97c, and superseded at the merge by [225e0b22], [e1fcfded]: sound for the 23 stored
certificates only; no stored certificate affected). No accepted mathematical fact was shown wrong.

## 1. What changed in the picture

### 1.1 The route (M163, S4, M166, M176, S5, M171)

- **(T*_4) is the core and is proved by composition** (M163 REVIEW, Relation 1: (T) [a6f912ca], [c398917b],
  [90f798f4]). M163's Theorem A (ACCEPTED, exact; not new, = M149 Theorem 1) puts R_4..R_7 in the ideal of
  R_0..R_3, DR_1, DR_2, so the core needs four rows. Theorem B (ACCEPTED): on Da·Db ≠ 0, Z(κ) is a fibre of a
  rank-6 profile map; off a set E_0 that lies in a closed set of codimension ≥ 2 (not computed), Z(κ) is empty or a
  curve. Theorem G (ACCEPTED, exact): at certified real resonant Killing data the invariant scheme has a
  2-dimensional tangent space and is rigid only at second order, so arguments through the Zariski tangent spaces of
  V(D^kR_i), stationary points included, fail (arguments through the radical are untouched). S4
  (`rounds/R19/strategy/strategy.tex` §0-1, unrefereed): the names (T*_4) (proved) and (T*_3) [bb93df15] (open); no
  major simplification in sight; formalize now.
- **(T0) stays open** (M166 REVIEW). No component of dimension ≥ 2 of Z(κ) was found. The Lyapunov-Schmidt
  criterion and the reduction of E_0 to jet strata are ACCEPTED (expected dimensions counted, not justified); null
  results at random points of eleven strata are CLAIM (two primes); local dimension 1 at the 18 planted points is
  CLAIM (mod p), confirmed by an independent Singular tangent-cone certificate. The two likeliest strata (off-θ
  q ≡ 0, off-θ rank ≤ 4) hit the 60 GB cap (JOBS.md w2, w3). Parked as M166-a (the user, 8 Dec 14:03), so the
  threefold and surface nodes of (T) must be formalized.
- **Surfaces by places** (M176 REVIEW). [b400eeac] in place form (Theorem B_N: entry II of [0e11e0c0] (i) does not
  occur) is accepted in outline: Lemmas T, L ACCEPTED, A, I ACCEPTED exact; the transfer of cell (ii) of the curve
  classification to formal germs is accepted in outline (missing: the germ write-up of M137's family B, candidate
  M176-a). [0d12eb98] 5(b3) is off the route (ACCEPTED), and so is clause F (`PlaceTaylor`). S4's costliest risk
  (§1.3, last item: +23-66k lines of foliations and Fuchs theory) is averted, pending that write-up.
- **The top layer shrinks to one statement.** With B C^∞ and (T*_4) evaluated along the frame-quotient curve, M156's
  trichotomy, ODE uniqueness, Lemma 5 and Lemma 10's bootstrap leave the top layer (S5 `formalization_plan/plan.md`).
  M171 proved constancy and the endgame in Lean from `Level2`, `Bridge`, `QZero`, `TStar4` and one top-layer
  hypothesis, by an open-closed argument instead of ODE uniqueness and boundedness instead of the period integral
  ("correct and simpler than M156", M171 REVIEW §5); M156 Theorem 1 (the circle) is not used. That hypothesis is now
  `QS.TopInputs`, the field step and the flow box (X96 REVIEW).
- **Closure of (N)** in this form (S5 `formalization_plan/nodes.md`): 37 nodes, 27 on the Lean route; graph node
  a221f893 = `QS.N` (7755989). The conventions of the Lean definitions hold off stationary points: at a
  non-stationary jet of a degree-7 harmonic χ all seven components of P' = D(P) hold to 5e-46 and R_0 to 3e-44, and
  sign and frame controls break them (M171 REVIEW §3 item 4; numerical; R_1-R_3 need higher jets). So `Bridge` is not
  false or vacuous by a convention mismatch.

### 1.2 What the Lean project states, checks and assumes

The check (`lean/README.md`, "The check") verifies the sha256 of all 189 frozen rows, forbids `native_decide` and
local instances, metaprograms outside `QS/Tests/`, and `sorry` in `QS/Defs/`, `QS/Statements/`, `QS/Data/`, builds
everything, and allows no axioms but `propext`, `Quot.sound`, `Classical.choice` (and `sorryAx` as the whole proof of
a named theorem). The comparator step has no `comparator.json` yet. Unproved inputs are statements, never axioms. Of
132 statements, 53 are proved (47 witnesses; `TStar4OfParts`, `CertA1` and the soundness of kinds 1-6) and 79 are
`sorry` (74 statements, 5 witnesses).

| Layer (lanes; tier) | Frozen statements | Proved | `sorry` |
|---|---|---|---|
| (N) (M168; careful; = X92's and X90's `QS.N`, `swarm/M168/review/Equiv.lean`, `swarm/X92/review/Equiv.lean`) | `QS.N`; defs `Space`, `Curves`, `Pairs` | 3 witnesses | `N` |
| Above the core (M171, X96, M170) | `NOfInputs` = `Level2 → Bridge → QZero → TStar4 → N`; `TopInputs`; `NOfInputsOfTopInputs`; `TStar4OfParts` | `TStar4OfParts` (K1, e384a4f); `TopInputs → NOfInputs` as `QS.N_of_inputs_of_flowBox` (`QS/Proofs/Endgame_of_inputs.lean`) | `TopInputs`, `NOfInputs`; `NOfInputsOfTopInputs` (its one-line proof type-checked by X96's referee) |
| Hypotheses and hierarchy (M171 careful; M175: `GenuineRows` [9229f3d5], its definitions, three jet-row data files and two witnesses careful, rest light) | `Level2`, `Bridge`, `QZero`; defs `FieldFunctions`, `Frames`, `Profile`, `AxisData`, `Tube`, `Levels`; jet rows; `GenuineRows`, `Hierarchy`, `LevelTwo`, `ProfileRelation`, `QuadrupoleIsC2`, `Multipoles`, `ChartIdentities`, `QZeroJets`, three discharges | 6 witnesses (`GenuineRows_witness` rests on `ProfileRelation`) | all 14; `QZero_witness` |
| Core (X91, M170; careful) | `TStar4` (chart ring, D, rows as data); `TCore`, `TCurve`, `TConstCurv`; def `TStarPrimes` | 4 witnesses | all four |
| Curves (M174: `Places`, place lemma careful; leaves light) | place lemma (10), `CurvePoleCells`, `CurveNoPoleI-III`, `ConstCurv*`, `TCurveOfLeaves`, `TConstCurvOfLeaves` | none | all 18; 4 witnesses |
| Threefolds, N = 0 (X95; light) | `ThreefoldDimension`, `VelocityBoundary`, `ThreefoldDominance`, `NineRowsGenericFibre`, three at q | 1 witness | all 7; no composition into `TCore` |
| Surfaces, germs (X98: `IsGerm`, `PlaceLeaf` careful) | `NoSurface` (P3), `NoSurfaceOfLeaves` and nine leaves; G1, G2, `PlaceLeaf`; def `IsGerm` | 2 witnesses | all 14 |
| Theorem A (X97 light; `CertA1` careful in the register, reviewed light) | `EightRowsAreFour`, `CertA1`-`CertA4`, R_4..R_7 as data | `CertA1` (24 012 products, 40 s, 4.0 GB) | 4 |
| Checkers (M169 careful; X93, M177, X99 light) | kinds 1-4, 5-6, 7-8, 10-11: 13 soundness statements | kinds 1-4 (M169), 5-6 (X94: 855 lines, no referee: the check is the proof referee); 31 accept and reject witnesses | 9 (kinds 7, 8, 10, 11) |

Q4's physics check of `N.md` (`rounds/R19/N_to_physics.md`, unrefereed): a strong form of what physicists ask;
parabolic axes (ι₀ = N) are not covered; a finite-order version is a later candidate. Weyl's lemma is not needed for
the C^∞ form (lane W dropped).

**Kernel cost** (M167 REVIEW, M173 REVIEW). Kernel reflection checks the project's identities at 0.2-0.45 ms per
term product with `propext` only, 1.08·10^6 products in one theorem on the cluster (403 s, 49 GiB); M167's carry gap
(`ctl_carry`, cofactors not range-checked) is closed by M169's proved soundness, which has no range hypothesis.
Resultants and minors run at full size: route A (M152 alt. 2's last closing) in about 4.5 min, N = 0 C3's order-560
minors in 22-25 s each, at most 3.3 GB (2.93 GB in five segments) (ACCEPTED as computations, in outline as
certificates; cost models CLAIM). The Isabelle fallback and `native_decide` are not needed. Kernel hash pitfall
(ACCEPTED): `Nat` literals are hashed by their low 64 bits, so coefficients that agree mod 2^64 make checks slow (A1
×2^64: 167 s against 4.7 s), never wrong; M152 alt. 2's polynomials are of this kind.

### 1.3 Wrong or overstated

- **The Python checkers** (M172 REVIEW). The `pivot` gap (found by X93's referee) is real and fixed (ACCEPTED); the
  lane's "the only such gap" is rejected by M172's referee's probes: `define`, `divide` and dilation weights let
  wrong certificates PASS both fixed checkers. None of the 23 stored certificates uses them, so no certificate-backed
  fact changes, but "a PASS proves the conclusion" is false for eb941ee0 and dc6ef8d6 (dc6ef8d6 was ACCEPTED in R18,
  M155 add. A5); both disputed (f96b97c), superseded at the merge by [225e0b22], [e1fcfded]. The user: new
  certificates through the Lean checkers only.
- **Checker claims:** M173's "the frozen `checkSum` is not affected" (only for colliding codes; `lean/README.md`
  corrected); M167's "the generator asserts the range" (not enough).
- **Limits found:** 7a could not certify a point where the divisor's head vanishes mod M (a completeness gap found by
  M177's referee; fixed, E1); 8a certifies the stored matrix only (flagged by the lane; a tie check is needed before
  [fa81b4a3], M177 REVIEW ambiguity 1).
- **Caught before freezing:** `CurvePoleCells` lost an h_F (X = 2h_F L; M158's 2L holds at h_F = 1; M174 REVIEW
  edit 1); in M176's K4 sheet, "H_40 = 16R_3, four rows suffice" for [e7997b82] is a face-level correspondence
  (Theorem A is needed), and `PlaceLeaf` lacked "ν trivial on ℂ" (M176 REVIEW §2).
- The brief's "curves and surfaces of stationary points exist" has no source; their existence is open (M170 REVIEW).
  M166's off-θ rank-5 result is its referee's, not S4's (M166 REVIEW, Errors).

## 2. Against the aim, and what R20 needs

**The aim is met for the route.** Every node of S5's Lean route has a frozen, reviewed statement; the definitions
are frozen with one owner each; the compositions above the core are stated and proved
(`QS.N_of_inputs_of_flowBox`, `TStar4OfParts`; the registered wrapper `NOfInputsOfTopInputs` still awaits its
one-line proof). Still missing at the level of statements:
1. A composition of `TCore` (K5) from `ThreefoldDimension`, dominance with `NineRowsGenericFibre`, and `NoSurface`;
   sketched in X95 REVIEW (Other lanes, K5) and X98 REVIEW §3 (`TCore → NoSurface` is immediate).
2. Formats for certificate kinds 9 (rank over a function field: N = 0 C5, no certificate of known size), 12 (symbolic
   exponents: M155's first-exponent charts, M158's fan), 13 (irreducibility), 15 (the hierarchy from the PDE) and 16
   (depth tables, a Boolean scan); kind 10 does not cover series over a residue field of transcendence degree 1 or
   clause G (LANES, Open items); form 8a needs the tie check before [fa81b4a3].
3. The stored certificates (M152, M155, M160/M165, M164) are not yet in the Lean format; only A1 and the witnesses
   are.

**R20's aim is "Prove QS.N in Lean"** (`rounds/R20/aim.md`). That means the `sorry` statements on `QS.N`'s tree,
nearly all 74 (`GenuineRows` is used by none of the discharges, M175 REVIEW §4), `Bridge` included. S4
(strategy.tex §4, "Axioms first, discharged later") and S5 (`plan.md`, hypotheses table) treated `Bridge` (the
verified expansion, H3) as a possible lasting hypothesis; the user decided (9 Dec, after this section) that R20
proves it too (`rounds/R20/proof_plan.md` l. 3, option (a)). S4's scale, unrefereed: 65-156k Lean lines. One data
point on speed: X94 proved `CertBranchSound` (855 lines) in 14 min. What the reviews hand the proof lanes:

| Part | Open | Where the reviews point |
|---|---|---|
| Top layer | `TopInputs` | M171 REVIEW §5-6 (frame on ℝ); Mathlib has the inverse function theorem, not a Poincaré lemma (S5 plan M1c) |
| Hierarchy | `ProfileRelation`, `LevelTwo`, `Hierarchy`, `ChartIdentities`, `QZeroJets` and the discharges; `Multipoles`, `QuadrupoleIsC2` (used by no discharge) | M175 REVIEW §4 (the discharges need neither `GenuineRows` nor M145's (16)); A1: certify the four row identities on C3 = W11 = 0 jets |
| Theorem A | `CertA2`-`CertA4`, `EightRowsAreFour` | X97 REVIEW (time one DR_1 block first; `CertA1`'s bridges are private); every curve leaf and [e7997b82] need R_4..R_7 ∈ `J k` (M174 REVIEW §8, M176 REVIEW §2) |
| Curves | place lemma, leaves, compositions | M174 REVIEW A1-A6; witnesses of the place lemma are 400-600 lines (the lane's estimate, M174 `result.md`; the referee: "not small"); the fan (kind 12) has no format |
| Threefolds, N = 0 | X95's seven | X95 REVIEW: the 23/21 bound is vacuous given N = 0, so no Hilbert polynomials; a bridge lemma `universalRow` = `chargedRow`; C5 (kind 9) |
| Surfaces | X98's fourteen | X98 REVIEW §3: `NoSurfaceOfLeaves` needs a place extending the t-adic valuation (Mathlib `LocalSubring.exists_le_valuationSubring`; discreteness for finite extensions missing) |
| Checkers | soundness of kinds 7, 8, 10, 11 | M177 REVIEW, X99 REVIEW (`CertTwistClearSound` rests on `PlaceTwisted`) |

## 3. Observations across lanes

1. **The zero-constant orbit.** At all fourteen constants zero the field is weighted homogeneous, and M174's referee
   found an exact moving algebraic orbit on which the four rows vanish (M174 REVIEW §3, §8: a ray D(X_0) = μE(X_0), as
   M146's ray solutions); M176's referee: all eight rows vanish, and it is Lemma A's balance (M176 REVIEW §1 item 4);
   X98 proved in Lean that it solves the field and kills J (`QS.IsGerm_witness`). It is a type-(ii) pole over t = 0
   with x ≡ 0, the branch x_0 = 0 (h_F = 0) of M152's `curve_ii_full`. So the guard δh_F ≠ 0 of `TCurve` and (T*),
   and the guards of germ exclusions, cannot be dropped at k = 0; it is the positive control that makes `PlaceCurve`
   non-vacuous. Open: ray orbits at other weight-0 constants (ω_F, λ_FF, μ_FFF keep the homogeneity; M174 REVIEW §8).
   In the graph since R19's merge: [9311f53e], with X98's kernel proof as evidence.
2. **Reading the older checkers against Lean soundness statements found gaps, and no stored certificate hit one**:
   M167's pilot (`ctl_carry`), the Python checkers (`pivot`, found by X93's referee; `define`, `divide`, dilation
   weights, M172's referee). The new Lean checkers had none: kinds 1-6 proved (M169, X94); no false accept in X99's
   and M177's reviews (98 adversarial checks); M177's 7a had a completeness gap (E1). M173's hash pitfall costs time,
   never soundness. In my reading, guards that are syntactic in Python had to become semantic in Lean: the Lean
   pivot allocates fresh inverses, and X94's proof uses a semantic scope invariant in place of the review's
   syntactic one.
3. **The Lean statements are often stronger than their sources or than the route needs, by choice**: Theorem A at
   all constants, δ = 0 included (X97 REVIEW); `ChartIdentities` row by row (M175 A1); the place lemma without the
   rows (M174 A1); `Level2`, `Bridge`, `QZero` on any curve (M171 A1); `TConstCurv` in every dimension (the source's
   form; the route needs trdeg < 2, M170 REVIEW). Each was judged true or plausibly true and kept; the proof lanes
   inherit them.
4. **Some hypotheses are witnessed only on paper.** `QZero` is stated on any curve because its hypotheses cannot hold
   on a closed one (M156 Theorem 1), and its witness needs Bessel functions or Cauchy-Kovalevskaya (M171 REVIEW A1,
   A5); `GenuineRows_witness` rests on `ProfileRelation`; the place-lemma and `PlaceCurve` witnesses are unproved.
5. **Memory, not time, binds the kernel**: memory is per declaration (M167; M173 verdict 9), so every lane chunks (X91
   and X98 in 96-term blocks, M173 in segments, X99 one theorem per check), and M169 moved the final algebra to a
   generic ℚ-algebra because it recursed in `ChartRing`. A fresh worktree's full build does not fit 2 GB (M175 REVIEW).
6. **Places are the common library** of K2, K4 and C4: M174's `Places`, X98's germs and `PlaceLeaf`, M176's formal
   leaf, X99's series at a place. All need valuations extended to finite extensions and residue-field algebra
   structures (M176 REVIEW open question 3; the `letI` question of X98 REVIEW, decided in a2573ee).

## 4. Also in this round

- **Agents.** S4 (strategy before R19; unrefereed), Q4 (physics check of (N)), S5 (the formalization plan: closure,
  definition owners, certificate inventory), the Lean rule writer, rules author and setup agent (`rules/lean/`,
  `lean/README.md`, `lean/check.sh` with a selftest, `swarm/sw lean`). X90 and X92 wrote (N) before M168; X90's
  branch stays unmerged as an independent check. X98, X99 (Astra) were stopped by Astra's usage limit and continued
  on Opus; X100 became M177. Astra statement lanes took 4-28 min per turn, Opus and Fable statement lanes 8-90 min.
- **Rules.** `rules/lean/` (English text first, careful and light statement referees, proof lanes, the check as
  proof referee); ORCH.md: statement and proof from different lanes (8 Dec; M169 deviated by the orchestrator's
  brief, and its careful review found its statements full-strength), Lean briefs are pointers; COMMON.md: Lean
  through `swarm/sw lean`, wait on the PID; `lean/README.md` (the user): every file under `QS/` a module (eb2daba),
  `letI` allowed in proofs (a2573ee).
- **Candidates.** Added M176-a (cell (ii) for germs); added and parked M166-a; M151-a stays parked (7 Dec); listed
  S4-1, S4-4, S4-5, S4-6, M167-c, T-a; dropped M167-a, M167-b, S4-2 and lane W; X93-a became M172, and no M172-a
  (the user).
- **History.** f9e2f08 (37.5 MB of generated Lean) squashed into 7da459a with the user's go.
- **Merged into the graph at the close** (`rounds/R19/RESULTS_REVIEW.md` §1; snapshot `rounds/R19/STATUS.md`): new
  facts [61eecf32], [7a3db9fc], [e79475d4], [19a7fd1f], [0d9a96d4], [cbd92fbd], [9311f53e], [4900edb6], [29da3975],
  [225e0b22], [e1fcfded].
