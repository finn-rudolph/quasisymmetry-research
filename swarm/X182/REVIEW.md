# X182 statement referee report · 14 December 2026

**Both statements, the definition file and both witnesses are FAITHFUL at `13d1674`. No edit is needed before
freezing.** The package check passes. Nothing here changes the graph.

Careful review under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, finished Mon Dec 14 11:57 EST 2026. The blind
phase is [back_translation.md](review/back_translation.md), written from the comment-free packet before I read any
source; it is unchanged since (sha256 `86215c98…8566`). I made no commit and edited no Lean file.

## Verdicts

| File | Declarations | Verdict |
|---|---|---|
| `QS/Statements/ResonantAzimuthal.lean` | `QS.ResonantAzimuthal` | **FAITHFUL** |
| `QS/Statements/NonzeroPairingJoin.lean` | `QS.NonzeroPairingJoin` | **FAITHFUL** |
| `QS/Defs/RotationMatch.lean` | `QS.rotationField`, `MatchesRotationOn` | **FAITHFUL** |
| `QS/Statements/ResonantAzimuthal_witness.lean` | `QS.ResonantAzimuthal_witness` | **FAITHFUL**, proved, tests the hypotheses |
| `QS/Statements/NonzeroPairingJoin_witness.lean` | `QS.NonzeroPairingJoin_witness` | **FAITHFUL**, proved, tests the hypotheses |

In each case the Lean, the English in `lean-pressure/statements/` and the cited sources say the same thing. The
blind reconstruction matched the English clause by clause. Every junk value is excluded by a hypothesis; the table
is section 8 of the back-translation. The other ten imported definition files are frozen and were reviewed in X171
and X172; I unfolded them in the blind phase and found nothing to add.

I did not re-referee the two proofs. They are ACCEPTED in Q5 §§3a–b and §5c and in X164. I did check that the Lean
hypotheses supply every input those proofs use (below).

## Differences between Lean, English and source

No difference is an error. "Flagged" means the lane's `result.md` says it.

### 32 · `ResonantAzimuthal`

Sources: companion 32, graph b018fce0, S6 lines 648–730, Q5 §§3a–b, `review/moments.md`, X164/audit §1.

| Difference | Kind | Flagged |
|---|---|---|
| Sources say "Mι = N throughout". Lean and English say a ≡ 0 on D, that is K ∥ B. | ambiguity (1 below); the two agree wherever ι is defined, and S6 line 70 calls w = 0 "phase resonance" | yes |
| Sources speak of a resonant band. Lean takes a nonempty open subinterval D of a larger band, with the band's own action. | harmless; equivalent by restricting the band, or by D = I | yes |
| The data (Φ, K, Ψ, A, a) are universally quantified. | ambiguity (3 below) | yes |
| S6 §1 works with globally nonconstant pressure. Lean allows constant pressure. | harmless; X164 audit and review remove the condition, and b018fce0 cites them | yes |
| K = e × (x − o) exactly, with ‖e‖ = 1 and a signed c. Sources say "K its signed unit rotation" and "a nonzero constant c". | ambiguity (2 below) | yes |
| The conclusion also says A ≡ c on D. The companion sentence does not. | harmless; S6 line 656 and X164 §1 have A constant, and A = c follows from K = R and the field formula | yes |
| `c ≠ 0`, `R ≠ 0`, invariance of each leaf, `curl B = 0` and `dp = 0` follow from K = R and B = (c/‖R‖²)R under the hypotheses. | harmless redundancy; each is named in the sources | partly ("retains") |
| Angular leaves are required on all of I, the conclusion is over D. | harmless | yes |
| No smooth chart family (`HasJointAtlas`) is assumed. | harmless; the proof does not use one, and 01 supplies one from the same hypotheses | yes |
| Smooth, not analytic; no vacuum or current-profile hypothesis. | none, agrees with "even if variable force-free current is allowed initially" | yes |
| One (o, e, c) for the whole of D, chosen after D. | none, agrees with "one fixed line" | yes |
| Only an open interval of zero speed, never one leaf. | none, agrees with "this is not an assertion about one rational leaf" | yes |

Inputs of the source proof, and where the Lean hypotheses give them:
- K = (A/F)B and BF = 0 on the band: `decomposition` with a = 0, `strength_deriv`, `no_common_zero`.
- dp = dA = 0: statement 03, which has the same hypothesis prefix and is proved, together with strength varying
  on every leaf (`HasAngularLeaves`).
- The time-2π|A| map of B/F is the identity with its differential: `IsFreeCircleAction` (`add`, `free`,
  `velocity`) and A constant on the open band.
- Signed unit rotation: least period 2π from `free`.

### 33 · `NonzeroPairingJoin`

Sources: companion 33, the nonzero-pairing step of graph 22ddbfcd, S6 lines 553–620, Q5 §5c, X162/geometry §5,
X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| S6 and the graph state continuation over the whole connected interval. Lean states one collar step at t₀. | none; companion 33 asks for the collar, the global result is 35 | yes |
| The known side is all of D below t₀, or all of D above it. | ambiguity (4 below); equivalent to a one-sided neighbourhood because D can be shrunk | yes |
| The rotation is `rotationField o e` with ‖e‖ = 1. Sources say "a rotation field R". | ambiguity (5 below); a non-unit e cannot meet the hypothesis, because orbits have least period 2π | yes |
| The conclusion keeps the hypothesis' own (o, e). | none, agrees with "the same equality" | yes |
| The conclusion is an open interval E with t₀ ∈ E ⊆ D, nothing beyond. | none, agrees with "through a collar" | yes |
| Only A(t₀) ≠ 0 is assumed. The speed a may vanish at t₀ or on intervals; nothing is assumed on A elsewhere. | none, agrees with Q5 §5c ("does not require w ≠ 0 throughout") | yes |
| S6's local Cauchy assertion needs κ > 0 and a transverse binormal. Lean has no such hypothesis. | none; S6 line 618 and Q5 §5c.4 derive both from strength variation on the leaf and A(t₀) ≠ 0 | yes |
| The conclusion says nothing about B or invariance of the tori. | none; those belong to 35 and 41 | yes |
| Universal action data, constant pressure allowed, no chart family, smooth only. | as for 32 | yes |

Inputs of the source proof, and where the Lean hypotheses give them:
- The undivided defect, 𝓛_K α = −h_s ds with B h_s = 0, at every speed: statement 03.
- A whole K-circle on the leaf t₀ where the leaf gradient of |B|² is nonzero: `HasAngularLeaves` and
  `strength_invariant`.
- Proportionality to equality on the patch: `solenoidal` and least period 2π from `free`.
- Every magnetic line of a nearby leaf with a ≠ 0 meets the patch: in the leaf's joint chart B/|B|² is a constant
  vector (constant coefficients of both forms) and K is ε(N, M) (`orbit`). One chart per leaf suffices.
- Open zero-speed intervals: statement 32, applicable to the same band with D′ ⊆ E.
- Magnetic-time analyticity: statement 31 needs only the equilibrium.

### `QS/Defs/RotationMatch.lean`

- `rotationField o e x = e × (x − o)`. For ‖e‖ = 1 it is the velocity at every angle of the frozen
  `rotatePoint o e` (checked by hand, back-translation §2.5; the witness proofs confirm it in Lean for
  e = ±e_z). Flow period 2π, matching `IsFreeCircleAction.free`.
- It has the form of 08's corollary, K = n × (x − o) with n ∈ {e, −e}; the first interface test derives
  `rotationField o n` from 08.
- `MatchesRotationOn V s D K o e` is equality on every full leaf over D. It does not ask ‖e‖ = 1; 33 assumes it
  and 32 concludes it. The docstring says so.

### Witnesses

- **32.** Resonant example of 41 on U ∖ Γ, any constant pressure, the action reversed: K = −e_z × x, Ψ = 0,
  A ≡ −1, a ≡ 0, D = I. Every hypothesis of 32 is a conjunct, except `∀ t ∈ D, a t = 0`, which is `rfl`. The
  conclusion holds there with (o, e, c) = (0, −e_z, −1), so it exercises the flipped axis and negative c.
- **33.** Two instances on the same V, s, I, for every p₀ and every t₀ ∈ I. Resonant, from below, (o, e) =
  (0, −e_z), A ≡ −1, a ≡ 0. Varying pressure, from above, (o, e) = (0, e_z), A ≡ 1, a ≡ −1, ∇p ≠ 0 on V. Every
  hypothesis is a conjunct, except `A t₀ ≠ 0` and `t₀ ∈ D`, which are immediate.
- In both instances K is the rotation on the whole band. A strictly one-sided match cannot be exhibited: by 33–35
  none exists.
- Lean matches the English witness sections exactly. My hand check of every clause is in the back-translation
  §§5–7 and agrees with the Lean proofs.

## Ambiguities for the user

1. **32, resonance.** a ≡ 0 on D (K ∥ B), or Mι = N in flux coordinates. Keep a ≡ 0: it needs no finite ι, it is
   S6's w = 0, and it is what 03, 40 and 43 can supply.
2. **32, orientation.** Axis oriented by K with signed c = A, or c > 0 with K = ±R. Keep the lane's: 33 takes
   (o, e) unchanged, and the witness has c = −1.
3. **32 and 33, the action.** Every action satisfying 02's conditions, or the one constructed in 02. Keep "every":
   the plan says "given primitive action data", 03 is stated the same way, and 35 and 40 apply it to their own
   action.
4. **33, known side.** All of D on one side of t₀, or a one-sided neighbourhood. Keep the lane's: equivalent after
   shrinking D.
5. **33, the rotation.** Unit e only, or any rotation field. Keep unit e: nothing is lost.

All five were flagged by the lane with the same reading.

## Mechanical

- **Check.** `SW_CORES=0-1 SW_MEM_GB=4 SW_TIMEOUT=2400 swarm/sw lean-pressure X182 check.sh` at `13d1674`:
  **PASS**, exit 0. 149 register rows, 114 frozen hashes intact, 457 project files, 0 forbidden constructs, build
  exit 0, 7149 declarations with only the allowed axioms, 57 `sorry` declarations. The counts equal the lane's.
  [Output](review/mechanical/check.txt).
- **Status table.** `ResonantAzimuthal_witness.proof` and `NonzeroPairingJoin_witness.proof`: proved.
  `ResonantAzimuthal.proof` and `NonzeroPairingJoin.proof`: whole-proof `sorry` stubs, as assigned.
- **Interface tests.** `QS/Tests/RotationMatchInterfaces.lean` builds. It type-checks 08 into `rotationField`,
  32 followed by 33 in a punctured filling, and both theorems applied to their witnesses.
- **Imports.** `python3 lean-pressure/interfaces.py --files`: 37 statements, 0 import problems. 32 and 33 each
  reach ten definition files and nothing else. [Output](review/mechanical/interfaces.txt).
- **Blind packet.** Regenerated from the files on disk into a second folder: identical to the packet I reviewed.
- **Register.** Five rows `draft X182` with complete declaration lists. Statements are closed `def X : Prop` with
  a source docstring; imports are specific. `lean/` is untouched since the lane's launch.
- **Data.** None; no generator to rerun.

sha256 of the five draft files at `13d1674`, for the freeze:

| File | sha256 |
|---|---|
| `QS/Defs/RotationMatch.lean` | `168a5aeeab96d7b4e8bcc9d08674e3c018f063db1ac5282d9959c0274201b8f6` |
| `QS/Statements/ResonantAzimuthal.lean` | `5e6d79414025eb936099a26868b93884d755da697f807737ca8f35099b81d0b6` |
| `QS/Statements/ResonantAzimuthal_witness.lean` | `3f2ec5ad4e236fa634d971f7e6f8c8341cf7954129c887b8fdf57b0c84594a6b` |
| `QS/Statements/NonzeroPairingJoin.lean` | `b174b0c7027e1d0632ff77478430aaebe38d0cf916a96ceef6a9eeb2e9ad9b11` |
| `QS/Statements/NonzeroPairingJoin_witness.lean` | `411213216b192f712212c812f8c8094cc9ce8eb31f0942e1a5dfbdb6e6e64c33` |

## For the graph and other lanes

Nothing changes the graph. Three points for downstream authors, none a mismatch:

- **35.** At an interior endpoint t₀ of a maximal interval of equality, choose D with its known half inside that
  interval. With A(t₀) ≠ 0, 33 gives a collar and contradicts maximality. This uses 33 exactly as stated.
- **40 and 43.** 32 gives the rotation, the unit e and `curl B = 0` only on an open zero-speed interval. At an
  isolated zero of a it says nothing; 03 still gives dp = dA = 0 there.
- **Proofs of 32 and 33.** The hypotheses contain no smooth chart family. One is available from the proved 01,
  whose hypotheses follow from these. For 08, the magnetic lines must first be reparametrised by arclength.

## Evidence

- [review/back_translation.md](review/back_translation.md): blind phase.
- [review/blind/](review/blind/): the packet, 14 files.
- [review/mechanical/](review/mechanical/): check and import-audit outputs.

Process notes. The time at the top of the back-translation was the one supplied with the task, because the first
turn had no shell. In the first turn I did not read `rules/COMMON.md` or `lean/README.md`, as instructed; I read
both before this phase and nothing in them changes the blind text. `swarm/.state/X182.cores` is not readable from
this sandbox, so I passed `SW_CORES=0-1` as specified.
