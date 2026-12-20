# X317 careful statement review

2026-12-20 11:19:28 EST. Independent careful referee, under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`.
Lane commit `44a5e72acde630efb26243554fcfe8e017a09476`. The Lean files are unchanged since `b6cf28f`.
The blind reconstruction is in [review/back_translation.md](review/back_translation.md) and is unchanged since the
blind phase.

**Result.** The three definition files and all twelve statements are **FAITHFUL**, and so are the twelve witness
statements. No edits are required. Five witnesses are proved. Six reduce in Lean to two named geometric existence
lemmas that are still `sorry`. One (B4.2) is a conjunction of premises, not a test of satisfiability. All of this is
reported honestly in `result.md`.

## 1. Verdicts

### Definitions

| File | Contents | Source | Verdict |
|---|---|---|---|
| `QS/Defs/FamilyTranslation.lean` | `IsFamilyTranslation`, `translationSigma`, `HasFluxStrengthJet`, `FrontierSetting`, `FrontierSetting.Continues` | M280 split §2 | **FAITHFUL** |
| `QS/Defs/FlatCollar.lean` | `FlatCollar`, `mean`, `star`, `departure`, `source`, `strip`, `slab`, `box`, `rotatingMean`, `Valid` | M280 B4.5 §1 | **FAITHFUL** |
| `QS/Defs/FrontierErrors.lean` | `Signal`, `Modes`, `Bound`, `ModeBound`, `ScalarBound`, `VectorBound`, `modesOf`, `SmoothSubstitution`, `DisplacedEvaluation`, `ClosureRules` | M280 B4.5 §3 | **FAITHFUL** |

Notes on the definitions:
- **`FamilyTranslation.lean`** is identical in content to split §2.
- **`FlatCollar.lean`.** `Valid` is the normalized setting of B4.5 §1:
  - the known side is below;
  - w is C^∞ and w > 0 on all of I;
  - Ψ = 0 on S₀;
  - the product chart χ satisfies the flow condition;
  - F_τ is the maximum of |Z − 𝓡| on the slab.

  `source` = −l/w(s) is h_a = −λ/w of §1.
- **`FrontierErrors.lean`.**
  - 𝔏 is `Bound 1`, 𝔔 is `Bound 2` and 𝔈^κ is `ModeBound κ`. All three use γ ∈ (0,1) as in §3.1.
  - The ‖·‖_{j,τ} norm is replaced by operator norms of `iteratedFDeriv` for all orders i ≤ j. This is equivalent,
    with constants that depend on j.
  - The closure rules are rules 1–6 of §3.2. For the differences in rules 2 and 6, and the extra guard γ < k, see
    §2.

### Statements

| Statement | Source | Verdict |
|---|---|---|
| `QS.FamilyTranslation` | B4.1a | **FAITHFUL** |
| `QS.RotationIsTranslation` | B4.1b | **FAITHFUL** |
| `QS.SymmetryOfMatch` | B4.1c | **FAITHFUL** |
| `QS.TranslationDefect` | B4.1d | **FAITHFUL** |
| `QS.IsodynamicContinuation_of` | B4.2 | **FAITHFUL** |
| `QS.VaryingFrontier` | B4.3 | **FAITHFUL** |
| `QS.FiniteOrderFrontier` | B4.4 | **FAITHFUL** |
| `QS.FlatFrontier` | B4.5 | **FAITHFUL** |
| `QS.FiniteOrderCommonLine` | B4.4a | **FAITHFUL** |
| `QS.IsodynamicJoinGeometry` | J1 | **FAITHFUL** |
| `QS.IsodynamicJoinShear` | J2 | **FAITHFUL** |
| `QS.FlatFrontierEstimates` | C | **FAITHFUL** |

For each statement, the meaning I reconstructed blind (§2 of the back-translation) agrees with the M280 source and
with `lean-pressure/statements/X.md`. Every difference is listed in §2 below, and none is an error.
- B4.3, B4.4 and B4.5 together cover every case: ¬J₀; J₀ with some failing order; all orders.
- B4.2 is exactly the implication from B4.2's seven premises (01 = `JointBoozerAtlas`, B4.1a–c, B4.3, B4.4, B4.5)
  to `IsodynamicContinuation`.
- No junk value enters any target. Every log, inverse, division, `fderiv`, `deriv`, `iteratedDeriv`, rpow, Fourier
  coefficient and integral is used where the hypotheses make it genuine (back-translation §2 and §3 item 7).

### Witness statements

| Witness | Verdict | Lean proof |
|---|---|---|
| `FamilyTranslation_witness` | **FAITHFUL** | proved |
| `RotationIsTranslation_witness` | **FAITHFUL** | proved |
| `SymmetryOfMatch_witness` | **FAITHFUL** | proved |
| `TranslationDefect_witness` | **FAITHFUL** | proved |
| `VaryingFrontier_witness` | **FAITHFUL** | proved |
| `FiniteOrderFrontier_witness` | **FAITHFUL** | reduced to `circularVacuumCollar` (sorry) |
| `FiniteOrderCommonLine_witness` | **FAITHFUL** | reduced to `circularVacuumCollar` (sorry) |
| `FlatFrontier_witness` | **FAITHFUL** | reduced to `unitStrengthCollar` (sorry) |
| `IsodynamicJoinGeometry_witness` | **FAITHFUL** | reduced to `unitStrengthCollar` (sorry) |
| `IsodynamicJoinShear_witness` | **FAITHFUL** | reduced to `unitStrengthCollar` (sorry) |
| `FlatFrontierEstimates_witness` | **FAITHFUL** | reduced to `unitStrengthCollar` (sorry) |
| `IsodynamicContinuation_of_witness` | **FAITHFUL** (it is not a satisfiability test) | conjunction of the six main stubs, `JointBoozerAtlas.proof` and `IsodynamicContinuation_witness.proof` |

Each of the first eleven witnesses meets all the hypotheses of its statement jointly. Where it matters, the witness
also makes the distinguishing hypothesis bite:
- ¬J₀ in B4.3, derived from a nonconstant strength;
- J₀ ∧ ¬J₁ in B4.4 and B4.4a;
- σ ≠ 0 on every leaf in B4.1d;
- all jets, with F_τ = 0, in B4.5 and C;
- J₁ and J₂ in J1 and J2.

The details are in §3.

## 2. Differences between source, English and Lean

None is an error. "Flagged" means `result.md` states the point.

1. **B4.1a: (a) holds for every coprime (M,N), and (b) for every realization (Φ,Z).** This is the source's scope.
   Harmless. Flagged ("scope matters").
2. **B4.1d is quantified over all (o,e), with e not necessarily a unit vector.** The identity uses only the
   skewness of D(e×(·−o)), so the stronger form is true. M280 states no unit hypothesis. Harmless strengthening.
   Flagged.
3. **B4.1d uses `actionMean` (÷2π), where the English uses ∫₀^{2π} = 0.** Equivalent. Flagged. The σ-mean is
   automatic, but the source states it too.
4. **B4.1a's witness and B4.1d's witness.** The witnesses use `X 1 0` (k = (N,M) = (0,1)) and `X 0 1`
   (k = (1,0)). This matches the English "(0,1)" and "(1,0), in the first angle". Consistent.
5. **FrontierSetting.**
   - The known side may be above or below.
   - t₀ is any interior point with a one-sided match. No maximality is assumed.
   - Each leaf's quasisymmetry helicity is separate from the family's (M,N).

   All three are as in split §2. Harmless. Flagged ("No global transported phase or maximality", "still separate
   on each surface").
6. **B4.4a, J1, J2 and C fix the known side below.** The sources normalize this way (B4.4 §2, B4.5 §1). For the
   other side, reverse the translation together with the axis. Harmless. Flagged.
7. **B4.4a conjuncts are automatic.** "(t₀−δ, t₀+δ) ⊆ I" and "Z − 𝓡 flat on S₀" follow from the hypotheses. The
   source states both. Harmless.
8. **J1 asserts "simple zeros".** This is redundant: three distinct real zeros of a cubic with P ≠ 0 are simple. The
   source states it. Harmless.
9. **J1 uses G = B×Z directly.** It assumes no positive speed. The conclusion supplies w ≠ 0. Harmless. Flagged.
10. **J2 samples the two Boozer rows at the angle origin u = 0.** The rows are constant on the leaf. The Wronskian
    form c_θc_φ′ − c_φc_θ′ ≠ 0 equals −c_θ²ι′ and covers c_θ(t₀) = 0. Jets up to order 2, as M280's review
    requires for the new shear route. Harmless. Flagged.
11. **C's `Valid` requires w > 0 on all of I.** FrontierSetting gives only A² + w² > 0. A user must first get
    w(t₀) ≠ 0 from J1, orient, and shrink I. This is the source's normalization (B4.5 §1). Harmless. Flagged.
12. **C.4 bundles the generic `ClosureRules d`.** Source C.4 is "the closure rules of §3". Harmless. Flagged.
13. **Rule 2 drops "once F_τ ≤ 1" in 𝔔 ⊆ 𝔏 (`weaken`).** It holds unconditionally. Each bound needs only small τ,
    and F_τ ≤ C_M τ^M → 0 by C.1. Harmless. Flagged only indirectly ("shrinking until F_τ ≤ 1").
14. **Classes use the guard γ < k besides γ < 1.**
    - For 𝔏 and 𝔔 (k = 1, 2) it is redundant.
    - For 𝔈^κ with κ < 1 it avoids a nonpositive rpow exponent at F_τ = 0, where `0 ^ 0 = 1` would be junk.
    - The omitted γ follow by shrinking to F_τ ≤ 1.

    Harmless. Flagged (reading 2 of C).
15. **Rule 6 drops "g ∈ 𝔏".** Taken together with g − id ∈ 𝔏, the literal phrase would force id ∈ 𝔏 as τ → 0,
    which is degenerate. The Lean keeps only the small displacement, plus bounded derivatives of f on an open
    W ⊇ slab ε. That is what the proof in §3.2 uses. **Ambiguity** (A1). Flagged.
16. **B4.2's antecedent excludes B4.1d, B4.4a, J1, J2 and C.** These are lemmas towards the frontier companions,
    not premises of the assembly. This is as in B4.2. Harmless.

## 3. Ambiguities for the user

- **A1 (C, rule 6).** "g ∈ 𝔏 with g − id ∈ 𝔏" taken literally (degenerate) versus "g − id ∈ 𝔏" only (Lean).
  Recommend the Lean reading. M280 could replace "If g∈𝔏 is a map with g−id∈𝔏" by "If g is a map with g−id∈𝔏" in
  `proofs/B4.5.md` §3.2.
- **A2 (C, mode class 𝔈^κ for κ < 1).** All γ ∈ (0,1) (literal; a nonpositive exponent at F_τ = 0) versus
  0 < γ < min(1,κ) (Lean). Recommend the Lean reading; it loses nothing.
- **A3 (C, rule 2).** "𝔔 ⊆ 𝔏 once F_τ ≤ 1" as a conditional versus as automatic on short slabs (Lean). Recommend
  the Lean reading.
- **A4 (B4.1d).** Subtracted fields e×(x−o) for unit e only versus for all (o,e) (Lean). Recommend the Lean
  reading, which is stronger and true.

## 4. Mechanical checks

All runs went through `swarm/sw lean-pressure X317` in the 4,096 MB sandbox scope, with `LEAN_NUM_THREADS=1`.

- **Blind packet.** Regenerated at 44a5e72 (44 files) with `check.sh blind` into `lean-pressure/scratch/`. It is
  identical (`diff -r`) to `review/blind/`, so the blind phase applies to this commit.
- **Full check, `check.sh`: unfinished, exit 3, run twice.**
  - Step 1 (register and frozen hashes) passed: 387 rows, 149 frozen, 4,390 files.
  - Step 2 (forbidden constructs) passed: 0 hits.
  - Step 3 (lake build of the whole package, about 8,000 jobs) did not finish within the 585 s limit. In
    `.lake/check/build.log` the unrelated `QS.Data.ClockDiskInputShape` was killed at the 4 GB cap ("Lean exited
    with code 137").

  This is not a result about X317. The full build belongs to the orchestrator's combined check
  (`lean-pressure/README.md`).
- **Draft hashes.** Step 1 checks only frozen rows. I hashed all 27 `draft X317` files (register rows 40–66) with
  `sha256sum`, and all 27 match.
- **Targeted build.** The 26 `QS.Proofs.*` modules imported by `swarm/X317/axioms.lean`, plus
  `QS.Statements.IsodynamicContinuation_of_witness`: "Build completed successfully (6465 jobs)". The only warnings
  are on the declarations that use `sorry`.
- **Axioms** (`axioms.lean` copied to `scratch/X317-referee-axioms.lean`).
  - `[propext, Classical.choice, Quot.sound]` only:
    - the 9 definitions;
    - all 24 statement propositions;
    - `JointBoozerAtlas.proof` and `IsodynamicContinuation_witness.proof`;
    - the five proved witness proofs (FamilyTranslation, RotationIsTranslation, SymmetryOfMatch,
      TranslationDefect, VaryingFrontier).
  - `sorryAx`:
    - the 12 main `.proof` stubs;
    - the witness proofs of FiniteOrderFrontier, FiniteOrderCommonLine, FlatFrontier, IsodynamicJoinGeometry,
      IsodynamicJoinShear and FlatFrontierEstimates;
    - `IsodynamicContinuation_of_witness.proof`.

  This matches `result.md`.
- **Interface fit** (`fit.lean` copied to `scratch/X317-referee-fit.lean`). Compiles with no errors. It checks:
  - B4.2 against the seven inputs;
  - the 01 input;
  - the trichotomy followed by B4.1c;
  - J2 against `JointBoozer.rowC`.

### Do the witnesses test the hypotheses?

- **The five proved witnesses** build the resonant band of 01 with an explicit family and rotation.
  - B4.1b exercises the full symmetry hypotheses.
  - B4.1d exhibits σ ≠ 0 on every leaf, so the σ terms are not vacuous.
  - B4.3 derives ¬J₀ in Lean from a nonconstant strength (`exists_strengthSq_ne`).
- **The vacuum-collar witnesses** (B4.4, B4.4a) prove in Lean that dF = r ds on S₀ with nonconstant r gives J₀ ∧ ¬J₁.
  The existence of the collar is the private `circularVacuumCollar`, still `sorry`. I checked the construction:
  - Take the vacuum Grad–Shafranov Cauchy problem on an off-axis circular meridian of radius a, with ψ = 0 and
    ∂ₙψ = R.
  - Then B is poloidal with p = 0, ⟨B,Z⟩ = 0 and |B| = 1 on S₀.
  - On S₀, ∇F = 2(B·∇)B = −(2/(aR))∇ψ, so r = −2/(aR) is nonconstant.
  - The construction needs analytic Cauchy–Kovalevskaya, which is not in the pinned Mathlib.
- **The unit-collar witnesses** (B4.5, J1, J2, C) prove in Lean all flux jets by local equality, and F_τ = 0. The
  existence of the collar is the private `unitStrengthCollar`, still `sorry`. Mathematically it is fact
  [0eb11dc3](../../knowledge/graph/0eb11dc3.md): analytic, nonvanishing, unit-strength rotational isodynamic MHS
  collars with nonzero pairing, proved and ACCEPTED. This resolves the doubt in item 5 of §3 of my blind
  translation.
- **`IsodynamicContinuation_of_witness`** asserts the seven premises together with the frozen example. Beyond
  `IsodynamicContinuation_witness`, it tests nothing about satisfiability. It cannot be proved until the companions
  are. The premises are closed theorems, so this is the only form a witness can take. Stated as such in
  `result.md` and the English.

The brief allows only small proofs as witnesses. The two collar constructions are not small. The lane left them as
named lemmas, not used by any main statement or proof. Acceptable.

## 5. Effect on the graph and other lanes

1. **No verdict here changes the graph.** On freezing, the proof writers for B4.1a–d, B4.2, B4.3, B4.4a, J1, J2 and C
   can start, as INBOX says.
2. **Non-vacuity is not yet checked in Lean** for the hypotheses of B4.4, B4.4a, B4.5, J1, J2 and C. Two open witness
   obligations remain:
   - `circularVacuumCollar` rests only on the lane's own Cauchy–Kovalevskaya construction, which only I have
     checked, in outline. It needs analytic CK in Lean.
   - `unitStrengthCollar` is the Lean form of 0eb11dc3.

   Recommend tracking both as witness proof tasks.
3. **M280 text.** For A1, strike "g ∈ 𝔏" in `swarm/M280/proofs/B4.5.md` §3.2 rule 6. This changes M280's text, not
   any statement here.
4. **Proofs of B4.4 and B4.5 rest on parts accepted only in outline.** M280's review accepts B4.4b–c, G, E1a, E1c,
   S.7, E2a and Σ only in outline. The statements are faithful, but proof writers of `FiniteOrderFrontier.proof` and
   `FlatFrontier.proof` depend on these parts. `result.md` records this.

## 6. Process notes

- **Reading order.** As instructed, the blind turn read only the rule, the packet and Mathlib. `rules/COMMON.md`,
  `lean/README.md`, `lean-pressure/README.md`, the brief, the reports, the English and the sources were read in this
  turn.
- **M280's review is not in this worktree.** `swarm/M280/REVIEW.md` is on `swarm` (966e5ff), not in this worktree;
  I read it with `git show refs/heads/swarm:swarm/M280/REVIEW.md`. The `../M280/REVIEW.md` links in `result.md`
  resolve only after a sync.
- **Hash command refused.** The permission mode refused the `awk … | sha256sum --check` one-liner from `result.md`,
  so I hashed the files directly.
- **Nothing committed or edited.** My scratch files are in `lean-pressure/scratch/` (git-ignored). No commit, no Lean
  edit, and `review/back_translation.md` is unchanged.
