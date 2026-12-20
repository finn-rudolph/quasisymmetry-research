# M304 result: B4.2 assembly, B4.3 varying frontier, and B4

**No GAP.** Both natural-language proofs (M280 proofs/B4.2, proofs/B4.3) went through as written. I
propose no change to any frozen statement.

## Per statement

| Statement | Status | Axioms of the root |
|---|---|---|
| `QS.IsodynamicContinuation_of` (B4.2) | **proved**: `QS.IsodynamicContinuation_of.proof` | `propext, Classical.choice, Quot.sound` |
| `QS.VaryingFrontier` (B4.3) | **proved from 01, 02, 35 and B4.1c**: `QS.VaryingFrontier.varyingFrontier_of` | `propext, Classical.choice, Quot.sound` |
| | `QS.VaryingFrontier.proof := varyingFrontier_of JointBoozerAtlas.proof RegularAngularAction.proof PropagateRotation.proof SymmetryOfMatch.proof` | adds `sorryAx`, inherited **only** from `SymmetryOfMatch.proof` (B4.1c, M303's lane). 01, 02 and 35 are sorry-free. |
| `QS.IsodynamicContinuation` (B4) | **follows**, and is now `IsodynamicContinuation_of.proof ⟨01, B4.1a, B4.1b, B4.1c, B4.3, B4.4, B4.5⟩` | adds `sorryAx`, inherited from `FamilyTranslation.proof`, `RotationIsTranslation.proof`, `SymmetryOfMatch.proof`, `FiniteOrderFrontier.proof` and `FlatFrontier.proof`. Each is still a whole-proof `sorry` (other lanes). |

**New open lemmas: none.** No `sorry` appears in my files. The open obligations are all inherited and are exactly the
five companion proofs above. Once they are proved, B4 is complete with no further work here.

## Checks (lean-pressure/README "Proof checks")

- Revision `745e4b3` (Lean files last changed at `4ac8225`). I ran `swarm/sw lean-pressure M304 lake build
  QS.Proofs.FrontierBand QS.Proofs.IsodynamicContinuation_of QS.Proofs.VaryingFrontier
  QS.Proofs.IsodynamicContinuation QS.Proofs.IsodynamicContinuation_of_witness` from the cache. It reported "Build
  completed successfully (7253 jobs)" in 19 s wall with a peak RSS of 0.8 GB. Only
  `QS.Defs.QuasisymmetricFilling` was out of date in the cache at the start, and it rebuilt in seconds.
- `#print axioms` gives the values in the table above. I also audited the companions: 01, 02 and 35 are sorry-free.
  B4.1a, B4.1b, B4.1c, B4.4 and B4.5 depend on `sorryAx`.
- `lean/check.py`'s `forbidden()` scanner on my four files found no hits.
- No import closure of my modules reaches `QS.Proofs.AngularRigidity` (plan §5 hygiene). The closures have 16, 27,
  250 and 262 project modules.
- `QS.Proofs.IsodynamicContinuation_of_witness` imports `QS.Proofs.VaryingFrontier` and still builds.
- I did not run the full `check.sh`: no local clean build, as the brief directs.

## Files

- `lean-pressure/QS/Proofs/FrontierBand.lean` (new, imports definitions plus `ProfileForceFreeRotation`). It holds
  reusable band bookkeeping:
  - `regularBand_sep`: the restriction lemma. `{x ∈ V | s x ∈ E}` over a band interval `E` is a regular band.
  - `quasisymmetric_sep` and `jointFamily_sep`/`jointFamily_mono` restrict quasisymmetry and joint families, and
    `leaf_sep` shows the restriction keeps the same leaves.
  - `continuousOn_norm_field`: `t ↦ ‖B (X t u)‖` is continuous.
  - `norm_rotateVector` and band-interval lemmas.
  - The leafwise symmetry `LeafSymmetric`, with `isRotationSymmetry_sep_iff`:
    `IsRotationSymmetry {x ∈ V | s x ∈ E} ∅ B s E o e ↔ ∀ t ∈ E, LeafSymmetric V B s o e t`.
- `QS/Proofs/IsodynamicContinuation_of.lean` imports only statements and cheap helpers. It contains `continues`
  (the B4.3/B4.4/B4.5 trichotomy), `eventually_leafSymmetric` (the local step) and `of_companions`.
- `QS/Proofs/VaryingFrontier.lean` contains:
  - `coprime_pair_eq_or_neg`;
  - `matches_of_varying` (the core lemma);
  - `exists_varying_interval` (Step 1);
  - `varyingFrontier_of`;
  - `.proof`.
- `QS/Proofs/IsodynamicContinuation.lean` contains the B4 `.proof` line.

## Where my route departs from the source

- **B4.2: real induction instead of the supremum.** M280 takes the maximal symmetric interval `D*` and argues at
  `t₀ = sup D*` (Steps 1, 2, 8, 9). I instead feed the same local step (Steps 3–7) to `propagate_interval`, the real
  induction already used for companion 35, applied to the property "the leaf at `t` is rotation-symmetric".
  Because a symmetry over a band interval is the same as the symmetry of each of its leaves
  (`isRotationSymmetry_sep_iff`), M280's union step disappears. The final step `V_I = V` is
  `isRotationSymmetry_of_leaves`. The local step cuts the family's interval at the base point `t₁`, as M280 does at
  `d`. B4.1b runs on the known side `W`, B4.1a on `E₁`, then the trichotomy, then B4.1c.
- **B4.3: no label reversal.** The core lemma `matches_of_varying` takes any band interval `E` of varying leaves and
  any band subinterval `D ⊆ E` where `Z = R`, and concludes `Z = R` on all of `E`. Both alternatives of `known` then
  take `D = E ∩ (-∞, t₀)` or `D = E ∩ (t₀, ∞)` with the same proof. Steps 2–7 are otherwise M280's.
- **B4.3 Step 5** works with `‖B‖` and the profile `b` directly, not `b²`. Taking `u = 0` already forces `b` to be
  constant when `M'N − N'M ≠ 0`, so no argument for arbitrary `z` is needed.

## What I noticed

- **Stronger reusable form of B4.3:** `matches_of_varying` needs no frontier point. On any band interval of
  nonconstant-strength leaves, inside one family translation, agreement of `Z` with `R` on a nonempty open
  subinterval spreads to the whole interval. It uses 01's fixed phase line, 02 with its reversed action, 35 once,
  and B4.1c at one leaf only.
- **Hypotheses not needed:** B4.3 does not use B4.1b, as M280 already says. B4.2 uses only the `local_family` field of
  01's atlas, and uses quasisymmetry only to produce charts for 01 and to fill `FrontierSetting.quasisymmetric`.
- `FrontierBand` holds bookkeeping that M303 (B4.1a–d) and M308 may want: the restriction lemma and the leafwise
  symmetry iff. It imports nothing heavy.
- `coprime_pair_eq_or_neg` is a general fact: coprime `(M,N)`, `(M',N')` with `M'N = N'M` agree up to a simultaneous
  sign.

## Rules

None of the rules got in the way. One practical note: the Write tool was refused once while the shell's working
directory was inside `lean-pressure/`, and worked again from the worktree root.
