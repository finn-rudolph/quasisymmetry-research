# X318 careful statement review

2026-12-20 13:41:30 EST. Independent careful referee, under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`.

- Lane commit: `cc66f2c277b1f8c3c7f3dc9efbcd139b9ed5505f`.
- Blind reconstruction: [review/back_translation.md](review/back_translation.md), written at 12:21:19 before I read any
  source. It is unchanged since.
- A fresh `check.sh blind` of the twelve targets at cc66f2c is byte-identical to the reviewed packet (`diff -r`, no
  output).

**Result.**

- The five definition files, the six statements and the six witness statements are all **FAITHFUL**. No edits are
  required.
- Every difference between my blind reading, the sources and `lean-pressure/statements/*.md` is harmless or intended
  by the brief. The lane flagged each of them in `result.md` or the English text.
- No witness is proved unconditionally:
  - five reduce in Lean to the one new open lemma `IsoJoin.circularVacuum`, which is `sorry`;
  - `FiniteOrderFrontier_of_witness` is the conjunction of its premises, by design, as for B4.2.
- The full package check did **not** finish within the 4 GB share (§4). The parts that bear on X318 pass:
  - register and hashes;
  - forbidden constructs;
  - the build of all twelve X318 roots;
  - the axiom audit;
  - the lane's equivalence checks against companion 34.

## 1. Verdicts

### Definitions

| File | Contents | Source | Verdict |
|---|---|---|---|
| `QS/Defs/IsodynamicJoin.lean` | `HasIsodynamicJoin`, `IsoJoin`, `S`, `Core`, `Valid`, `Collar`, `Vacuum` | M280 B4.4 §2 (the `HasIsodynamicJoin` code is verbatim), M287 §1.1 | **FAITHFUL** |
| `QS/Defs/IsodynamicReference.lean` | `Orbit`, `Center`, the reference frame, `Adapted`, `Jets`, `Λ`, `ExactOrder`, `slab`, `amplitude` | M287 §1.1, X155/M181 §1, `statements/IsodynamicJoinInputs.md` | **FAITHFUL** |
| `QS/Defs/IsodynamicTests.lean` | `observation`, `tests`, `Visible`, `Tests` | 34's `terms`, `Block`, `Row.obstruction`, `Tests` | **FAITHFUL** |
| `QS/Defs/IsodynamicSlabs.lean` | `strain`, `transport`, the six errors, `Order`, `JetBounds`, `Controlled`, `Slabs`, `Scalars`, `Inputs` | 34's `Meridian.Inputs` | **FAITHFUL** |
| `QS/Defs/IsodynamicModes.lean` | `mode`, `modeSize` | 34's `Meridian.mode`, M181 §4 | **FAITHFUL** |

The definitions are faithful copies of 34's objects. I checked this by reading them against the English text, and the
lane's [fit.lean](fit.lean) also proves it mechanically. I reran it (§4); it type-checks with the three standard axioms only:

- `coefficients`, `quadratic` and `observation` are `rfl` against 34's `terms` and `Row.obstruction`.
- `tests` proves `d.Tests α x ↔ Meridian.High.Tests (ref d α) x`.
- `adapted` and `of_adapted` prove that `Adapted` is equivalent to 34's `Adapted` plus `S ⊆ U`.
- `inputs` and `of_inputs` prove that `Inputs` is equivalent to 34's `Meridian.Inputs` for the same slab, departure,
  field, primitive and defect.
- The `modeSize` example is `rfl` against 34's `f.mode`.

The English transcription of the test coefficients matches the Lean line by line. That includes:

- B₀ = −ρ⁻², c₀ = −ℓ and the factor −bρ;
- the doubled "− m" in C_e;
- the row recurrence;
- L(p,q) and D(p,q), with q₁, q₂, q₃ = step¹, step², step³ of (J,H,0,0).

### Statements

| Statement | Source | Verdict |
|---|---|---|
| `QS.IsodynamicZeroPairingJoin` | B4.4b: M280 B4.4 §2, 34, M181 Thm 1 | **FAITHFUL** |
| `QS.IsodynamicNonzeroPairingJoin` | B4.4c: M280 §2 with M287 review Important 2, M181 Thm 2 | **FAITHFUL** |
| `QS.FiniteOrderFrontier_of` | M280 B4.4 §4 | **FAITHFUL** |
| `QS.IsodynamicJoinTests` | Proposition A in 34's form, M287 §§1.1–2 | **FAITHFUL** |
| `QS.IsodynamicJoinFixedModes` | Proposition B, M181 §4 | **FAITHFUL** |
| `QS.IsodynamicJoinInputs` | A4, M287 §1.3, 34's `meridian_inputs` | **FAITHFUL** |

### Witnesses

| Witness | Verdict | Tests every hypothesis? | Lean proof |
|---|---|---|---|
| `IsodynamicZeroPairingJoin_witness` | **FAITHFUL** | yes: `Valid`, A(t₀) = 0, D = I | from `circularVacuum 0` (sorry) |
| `IsodynamicNonzeroPairingJoin_witness` | **FAITHFUL** | yes: `Valid`, A = 1, `IsFamilyTranslation` with (1,0), ¬Jet 1, D = I | from `circularVacuum 1`. The Jet 0 / ¬Jet 1 chain rule is proved |
| `IsodynamicJoinInputs_witness` | **FAITHFUL** | yes: `Valid` and `Center` at both pairings | from `circularVacuum` |
| `IsodynamicJoinFixedModes_witness` | **FAITHFUL** | yes: `Valid`, A ≠ 0, `Center`, `Adapted` | from `circularVacuum 1`. `mean_eq` and `adapted` are proved |
| `IsodynamicJoinTests_witness` | **FAITHFUL** | yes: `Core`, `Orbit`, a ≠ 0, α(c) ≠ 0, `Adapted`, `Jets`, `ExactOrder 1` | from `circularVacuum 1`. B* = B, Λ = |B|² and X s = 1 are proved |
| `FiniteOrderFrontier_of_witness` | **FAITHFUL** (it is not a satisfiability test) | the second conjunct, B4.4a's frozen witness, realizes B4.4's hypotheses | conjunction of the six stubs and `FiniteOrderCommonLine_witness.proof` |

**`FiniteOrderFrontier_of_witness`.** In the blind phase I flagged that it contains the three target theorems as a
conjunct. That is the only form a witness of a closed implication can take. It matches the frozen precedent
`IsodynamicContinuation_of_witness`, which X317's review found FAITHFUL, and the English says so explicitly ("The
three premises are the three companion theorems themselves").

**`circularVacuum`.** This is the new open input. It asserts a `Vacuum m` together with a family translation by (1,0),
and dF = r ds on S with r nonconstant. I checked the Cauchy construction in
`statements/IsodynamicZeroPairingJoin.md` by hand:

- B = (R×∇s + mR)/ρ² is curl-free exactly when Δ*s = 0.
- B × R = ∇s and B·R = m.
- On S, F = (|∇s|² + m²)/ρ² = 1.
- The normal-curvature computation gives r = −(2/G)(G²/ρ² + m²ν_ρ/ρ³):
  - for m = 0 this is r = −2/ρ;
  - for m = 1, r = −5/(4√3) ≈ −0.722 at ρ = 2 and r = −61/(32√15) ≈ −0.492 at ρ = 4.

  So r is nonconstant, the leaves near S vary, and `ExactOrder 1` and ¬Jet 1 follow.

The input is plausible, but it rests on Cauchy–Kovalevskaya and is not small. The brief allowed small witness proofs
only. The lane reports this honestly.

## 2. Comparison: blind reading, sources, English, result.md

Every difference is classified below. "Flagged" means the lane said so in `result.md` or in `statements/X.md`.

### B4.4b, zero pairing

| Difference | Class | Flagged |
|---|---|---|
| M181 Thm 1 assumes a known side (rotation for s < 0) and concludes a one-sided collar. Lean, following M280 §2 and 34, takes the given action on the whole band and concludes a collar inside every D ∋ t₀ (two-sided). The M280 referee accepted this form in outline ("M181's proofs use the one-sided rotation only through flatness"). | harmless, source-mandated by the brief | yes |
| M181 Thm 1's further conclusions (j = 1; the line for s > 0) are not asserted. | harmless (they are proof steps) | yes |
| No finite-order hypothesis. My blind flag 1 is resolved: M280 §2 says "Zero pairing needs no order hypothesis: by M181 Lemma 3 it forces order one". | not an error | yes |
| "∀ D ∋ t₀, Collar D" is equivalent to "Collar I". | harmless, same shape as 34 | — |
| No orbit at t₀ is assumed (the bare `HasIsodynamicJoin.chart`). The lane's proof-writer note 1 derives the orbit from the two Boozer rows, `decomposition`, K = R on S, ODE uniqueness, `fibers` and freeness. I checked this argument: the two Boozer values determine a tangent vector, because the coefficient determinant is J|B|²/|∇s| ≠ 0. | harmless | yes |

### B4.4c, nonzero pairing

| Difference | Class | Flagged |
|---|---|---|
| M280 §2 says "a joint family X on I". Lean takes `IsFamilyTranslation` for the given Φ, K: a joint family, coprime (M,N), and the orbit on every leaf including t₀. This follows the brief and M287 review Important 2. It is a stronger hypothesis, so a weaker theorem, and B4.4's `FrontierSetting.translation` supplies it after restriction. By the note in the previous table it is in fact derivable at t₀. | harmless, intended | yes |
| ∃ n, ¬Jet n allows n = 0, while the English says j ≥ 1. Under `Valid` order 0 always holds, so the two are equivalent. | harmless | yes ("order zero already constant") |
| No speed hypothesis. a(t₀) ≠ 0 follows from `Valid` (M287 A2, ACCEPTED; my blind fact F2). | harmless | yes |
| Known side dropped, as for b. | harmless | yes |

### Assembly, `FiniteOrderFrontier_of`

| Difference | Class | Flagged |
|---|---|---|
| Only B4.4a, b and c are premises. M280 §4 also uses 01 (`leaf_change`), B4.1a (`FamilyTranslation`: label invariance, A, w), B4.1d (`TranslationDefect`) and B4.3 Step 2. These are proof dependencies, not premises, unlike `IsodynamicContinuation_of`, which lists its premises. The statement is still the implication M280 §4 proves. | harmless; see §5 for the proof writer | yes |
| B4.4a covers only the "below" side. The reduction reverses the label (M280 §4 step 1). In the blind phase I checked that every definition involved is reflection-invariant. | harmless | yes |

### Proposition A, `IsodynamicJoinTests`

| Difference | Class | Flagged |
|---|---|---|
| The hypotheses are M287 §1.1's `IsoJoin`, field by field: `Core` (band, action, unit, mem, flat), `Orbit` (chart with orbit), `speed`, `hc`, `pairing : α c ≠ 0`, `adapted` + `inside`, `jets`, and `j`/`pos`/`order`/`exact` as `ExactOrder`. There is no `HasIsodynamicJoin`; this matches M287 and the English. | identical | — |
| The conclusion is 34's four `Visible` tests, not M181's "a₂₁ has flux order exactly 2j on a dense open set". The brief asks for Proposition A "in 34's form", and the M287 review accepted that `obs` is the right coefficient (R2, R5). | intended | yes |
| M181's order is defined by Λ in (ξ, ℓ) coordinates, Lean's by X-derivatives of Λ on S. M181 §1 notes the two agree because the lower flux derivatives are constant. | harmless | yes |
| The speed hypothesis is redundant given `Adapted.nonzero` on S, since ∇Ψ = a(s)∇s. | harmless | yes (note 2) |

### Proposition B, `IsodynamicJoinFixedModes`

| Difference | Class | Flagged |
|---|---|---|
| The statement holds for **any** adapted (α, U), while M181 uses the specific ψ = ⟨Ψ⟩_R, A(ψ). For x near S, ψ(x) ∈ Ψ(U∩U′) by the intermediate value theorem on the rotation orbit, so α∘ψ = α′∘ψ near S and every term of `modeSize` agrees. Equivalent. | harmless | yes |
| The `if F = 0 then 0` guard is forced anyway by any τ < 3/2, and it avoids 0⁰ = 1 at τ = 3/2. | harmless | yes |
| No `Inputs` or order hypothesis. M181 says "j arbitrary, finite or not". The proof obtains `Inputs` from A4. | identical | yes |
| e = Pd: the mode of the directional derivative, as in M181. | identical | yes |

### A4, `IsodynamicJoinInputs`

| Difference | Class | Flagged |
|---|---|---|
| Same shape as 34's `meridian_inputs`, with α(c) = A(t₀) in place of α(c) = 0. There is no pairing, order or speed hypothesis, as in M287 A4. | identical | yes |
| `Adapted.inside` is extra. It is implied by `Slabs.inside`. | harmless | yes |
| `nonneg`, `Slabs.subset` and α(c) = A(t₀) are tautological or implied. All are inherited from 34. | harmless | partly ("inserted zero is harmless") |
| `solenoidal` is asserted for every ε. It is automatic, since div K = 0 and div R = 0. | harmless | yes ("negative widths impose no assertion") |

I found no junk value in any target (back-translation §§1–2). Every inverse, `fderiv`, `iteratedDeriv`, sSup, rpow and
Fourier integral is genuine where it is used.

## 3. Ambiguities for the user

All four have the same recommendation: keep the current reading.

1. **B4.4b and c, side.** The readings are M181's one-sided collar from a known side, or M280's two-sided collar from
   a given global action. Recommend keeping M280, as the brief does. This is the form B4.4 consumes.
2. **B4.4c, family premise.** The readings are a bare joint family (M280) or `IsFamilyTranslation` (M287 Important 2).
   Recommend keeping `IsFamilyTranslation`. It is supplied by `FrontierSetting`, and the orbit at t₀ is derivable anyway.
3. **Proposition B, reference.** The readings are "any adapted reference" or "the reference A4 constructs". Recommend
   keeping "any". The two are equivalent near S.
4. **Assembly, dependencies.** The readings are three premises with 01, B4.1a and B4.1d as proof dependencies, or the
   style of B4.2 with every ingredient as a premise. Recommend keeping three premises, and recording the dependency (§5).

## 4. Mechanical checks (cores 10–11, 4 GB)

The commands below were run one at a time, at cc66f2c in the X318 worktree.

**`swarm/sw lean-pressure X318 check.sh`** (SW_TIMEOUT 3600): **UNFINISHED, exit 3.**

1. Register and hashes: pass. 404 rows, 176 frozen, 4,421 project files.
2. Forbidden constructs: 0 hits.
3. Build: stopped by the timeout after 3600 s, at about job 7,914 of 8,649. Lake compiled `QS.Data.*` modules missing
   from this worktree's cache. Three of them were killed by the 4 GB cap (`Lean exited with code 137`):
   - `QS.Data.ClockDiskInputShape`, after 707 s;
   - `QS.Data.QuarticRigidityJetC32`;
   - `QS.Data.LargeTiltSeries`.

   None of them is X318's. **MEMORY: the whole-package check needs more than 4 GB per Lean process and more than one
   hour on this cache.** It is ORCH's combined check by `lean-pressure/README.md`.

**`lake build` of the twelve roots** listed in [axioms.lean](axioms.lean): "Build completed successfully (6387 jobs)",
exit 0. The `sorry` warnings are exactly these:

- the six main stubs;
- `IsodynamicJoinInputs_witness.lean:10` (`circularVacuum`);
- the inherited `FiniteOrderCommonLine.proof` and X317's `FiniteOrderFrontier_witness`.

**`lake lean` of a scratch copy of [fit.lean](fit.lean):** exit 0, no errors. All ten named checks and 34's
`Uniform.cartesian` depend only on `propext`, `Classical.choice` and `Quot.sound`.

**`lake lean` of a scratch copy of [axioms.lean](axioms.lean):** exit 0.

- All twelve definitions listed and all twelve propositions use the three standard axioms only.
- `Vacuum.center`, `interval`, `mean_eq` and `adapted` use the same three.
- The six `.proof` stubs, `circularVacuum` and the six witness proofs add `sorryAx`.

This agrees with `result.md`.

**Hashes.** `sha256sum` of the 17 new files matches their `draft X318` register rows.

**Scope of the changes.** `git diff --stat 98db867 cc66f2c` shows 42 files and additions only. No frozen file or row
changed.

**Data.** There are no data files and no generator.

**Blind packet.** A fresh `check.sh blind` of the twelve targets is identical to `review/blind`.

## 5. For the graph, other lanes and the orchestrator

- **Graph.** Nothing changes. These are formal statements of f78b2eda (proved), and no source fact is contradicted.
- **Proof writer of `FiniteOrderFrontier_of`.** Following M280 §4, the proof will import `JointBoozerAtlas.proof`,
  `FamilyTranslation.proof` and `TranslationDefect.proof`, which M303–M308 are proving now. Its axiom closure will
  carry their status. Schedule it after them, or record the dependency.
- **Proof writer of B4.4b.** The orbit at t₀ needs no new hypothesis (§2, B4.4b, last row). Use the lane's note 1.
- **Witness inputs.** Three geometric existence lemmas are now open: X317's `circularVacuumCollar` and
  `unitStrengthCollar`, and the new `IsoJoin.circularVacuum`. `circularVacuum 0` appears to contain everything that
  `FiniteOrderCommonLine_witness` needs. `Vacuum` has K = R everywhere, and `Valid` gives quasisymmetry on every leaf.
  So one construction lane could discharge both circular inputs (heuristic, not built). Recommend tracking them as
  witness proof tasks.
- **MEMORY.** The full check does not fit a 4 GB share (§4).
