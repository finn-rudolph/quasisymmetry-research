# M318 result · B4.4b and Proposition B (+ the small proof B4.4)

Branch M318, Lean revision 96e71ca (after merging origin/swarm at 79f74c7). All builds are cached Lake
builds of named targets through `swarm/sw lean-pressure M318 …`; no clean build.

## Per statement

### `QS.IsodynamicZeroPairingJoin` (B4.4b, careful): **proved**

`QS.IsodynamicZeroPairingJoin.proof` (`QS/Proofs/IsodynamicZeroPairingJoin.lean`) depends on
`[propext, Classical.choice, Quot.sound]`. No named `sorry` lemma is left.

Route (34's route, as in M280 §2b, M287 §5 and M181 Theorem 1):
* A4 (`QS.IsodynamicJoinInputs.proof`, M316) gives the inputs on the slabs. They are mapped to 34's
  generic `Meridian.Inputs` by `IsoZeroJoin.inputs` and `adapted` (`IsodynamicZeroJoinModes.lean`). The
  slabs shrink by `Slabs.reach` (`eventually_subset`).
* Zero mode: `IsoZeroJoin.mean_mode` (`IsodynamicZeroJoinMean.lean`), a copy of 34's
  `zeroJoin_orbit_comparison`/`zeroJoin_mean_mode` on `IsoJoin.Core`, with Lipschitz collar `cthickening r S`.
* Fixed modes: 34's `Meridian.Fixed.Family.cartesian` (`IsoZeroJoin.fixed_mode`).
* High modes: 34's `Meridian.High.Uniform.cartesian` (`IsoZeroJoin.high_modes`). It is fed by the four
  tests `IsoZeroJoin.zero_tests` (`IsodynamicZeroJoinTests.lean`) on the join `isoJoin`:
  * 34's `Join.J_visible`, `Join.delta_visible` and `Join.quad_visible`, verbatim;
  * the new slow test `QS.Meridian.High.Join.obs_visible_iso` (`IsodynamicZeroJoinSlow.lean`).
* Central orbit: `IsoZeroJoin.central_orbit : d.Valid → d.Orbit` (`IsodynamicCentralOrbit.lean`).
* Assembly: 34's `eq_zero_on_slab_of_modes` and `exists_open_of_slabs`, plus a copy of its file-private
  `collar_of_open`.

### `QS.IsodynamicJoinFixedModes` (Proposition B, careful): **proved except one named `sorry` lemma**

`QS.IsodynamicJoinFixedModes.proof` (`QS/Proofs/IsodynamicJoinFixedModes.lean`) has `sorryAx` only through
`QS.IsoFixedModes.core` (`QS/Proofs/IsodynamicFixedModesCore.lean`).
* What `core` says: for A4's own adapted profile and every fixed `n ≠ 0` and `τ > 0`,
  `modeSize ≤ C F^{3/2-τ}`. That is M181 §4 for A4's reference: the rows (B0) with errors, Lemma 4 (T),
  (M1)–(M4) and Gronwall.
* Why it is open: it is the whole analytic content of M181 §4 at nonzero pairing. 34's fixed-mode
  machinery (`ZeroJoinFixed*`) handles `A(t₀) = 0` (X155 continuation §3) and has no `s₀`/`h` rows and
  no Lemma 4. I did not attempt it beyond the reduction; it is far more than one lane-session.
* Proved here:
  * the adapted profile does not matter near the centre (`profile_eq_near`, `collar_profile`,
    `modeSize_eq`);
  * the reduction of the statement's arbitrary `(α, U)` to A4's.

### Small proof from the inbox: `QS.FiniteOrderFrontier` (B4.4): **assembled**

`QS.FiniteOrderFrontier.proof` (`QS/Proofs/FiniteOrderFrontier.lean`) is
`QS.FiniteOrderFrontier_of.proof ⟨B4.4a, B4.4b, B4.4c⟩`, built after the merge.
* Its `sorryAx` is **inherited only**, through B4.4c (`QS.IsodynamicNonzeroPairingJoin.proof`, M317):
  * `QS.IsoJoin.J_visible`, `delta_visible`, `quad_visible`, `obs_visible` (M317, now M326);
  * `QS.IsoFixedModes.core` (above).
* B4.4a, B4.4b and `FiniteOrderFrontier_of` are on the standard axioms.

## GAPs

None. M287 §5 and M181 Theorem 1/Lemma 3 are correct as used.

## Departures from the sources

* **34's `Meridian.High.Join` re-based** (M280 §5's minimal re-base; commit a426269):
  * What changed: its setting is now M316's `JoinSetting`, plus a new field `orbit` (a joint chart with
    an angular orbit). It no longer contains `leaves : HasAngularLeaves`, which is false on an isodynamic leaf.
  * Why `leaves` could go: 34 reads it only in its own slow test. So `varying`, `varies`,
    `Inflection.impossible`, `View.exclude`, `Point.second`, `Join.obs_visible` and `Join.tests` now take
    it as an argument `hl`, and `ZeroJoinHigh.lean` passes `h.leaves`.
  * Paths: `Join.path` uses the new `lines_return_of_orbit`; `lines_return` stays as a corollary.
  * Effect on 34: no statement changed meaning. `QS.ZeroPairingJoin.proof`, `QS.zeroJoin_high_modes`,
    `Join.tests` and `Join.obs_visible` are on the standard axioms.
  * What stays: the re-base removes `leaves`, not `ha : α c = 0`. So 34's `Join` still means zero pairing.
* **Z1–Z5 done directly in 34's tangential field**, instead of M287's route through `XΛ` and the pressure
  constant `P₁`:
  * constant strength gives `g = 0` on S (`Join.iso_slope`);
  * then `v.F = 0`, the numeral `c` vanishes in the field, and `v.F₁ c = v.num d` reads `T k − t k = d b k`;
  * hence `T(k/ρ) = d b (k/ρ)`. A maximum and a minimum of `k/ρ` on S give `d = 0`, since otherwise
    `k ≡ 0`, against `curved`;
  * `View.num_of_T` then gives `k = c₀ρ` in the field (`Point.View.iso_k`). No pressure terms are needed.
* **Z6** as in M287 (`Point.View.iso_false`):
  * `2nρ + c₀ρ² = c₁` in the field, and a highest point of S fixes `c₁ = c₀ρ̄²`;
  * `w = Tρ + c₀ρ̄ζ` (ζ = ⟨e,x⟩) has `2Tw = −c₀²(ρ−ρ̄)²(ρ+ρ̄)`;
  * along `Join.path`, `w` is antitone and returns to its value, so ρ is constant on an open arc;
  * so `t = 0` there and its whole tower vanishes (`Join.Path.iterate_zero`), and `Trace.propagate`
    gives `t ≡ 0` on S, against `turns`. No identity theorem is needed beyond 34's `propagate`.
* The mean mode and `collar_of_open` are copies of 34's proofs that are setting-bound or file-private.

## Proposed changes to frozen statements

None.

## Noticed

* `IsoZeroJoin.central_orbit` holds at every pairing: it uses neither zero pairing nor `no_common_zero`.
* `Join.obs_visible_iso` holds for every 34 `Join` of constant strength, with no order hypothesis and no
  pressure. Its last step `Point.View.iso_false` (no leaf with `k = c₀ρ`, M181 Lemma 3 by a monotone
  function) reads only the tangential field and the path. M326 may reuse it once `k = c₀ρ` is reached.
* Prop B's exponent 3/2 is more than B4.4c needs: o(F) suffices.
* `zero_tests`'s hypothesis `hα : α c = 0` follows from `Adapted` and `Center` at zero pairing.
* M317's modules (namespace `QS.IsoJoin`) do not touch the re-based API, and the names do not clash
  with `QS.IsoZeroJoin`, `QS.IsoFixedModes` or `QS.Meridian.High.*iso*`. M326, if it wants 34's
  `Join`, should build on the re-base (field `orbit`, `hl` arguments) rather than make a second one.

## Checks (lean-pressure README, Proof checks)

* **Builds on 96e71ca** (`LEAN_NUM_THREADS=1`):
  `lake build QS.Proofs.FiniteOrderFrontier QS.Proofs.IsodynamicZeroPairingJoin QS.Proofs.IsodynamicJoinFixedModes QS.Proofs.IsodynamicNonzeroPairingJoin`
  completed (6845 jobs). The only `sorry` warning is in `IsodynamicFixedModesCore.lean`.
* **`#print axioms`** (`lean-pressure/scratch/M318b.lean`, which is git-ignored):
  * standard axioms only: `QS.IsodynamicZeroPairingJoin.proof`, `QS.IsoZeroJoin.zero_tests`,
    `QS.Meridian.High.Join.obs_visible_iso`, `QS.ZeroPairingJoin.proof`, `QS.zeroJoin_high_modes`,
    `QS.Meridian.High.Join.tests`, `Join.obs_visible`, `Join.J_visible`, `Join.quad_visible`,
    `QS.Meridian.High.lines_return_of_orbit`, `QS.FiniteOrderFrontier_of.proof`,
    `QS.FiniteOrderCommonLine.proof`;
  * with `sorryAx`: `QS.IsodynamicJoinFixedModes.proof` and `QS.IsoFixedModes.core` (**new obligation:
    `core`**), and `QS.IsodynamicNonzeroPairingJoin.proof` and `QS.FiniteOrderFrontier.proof`
    (**inherited**: M317's four test lemmas, plus `core`).
* **Modules downstream of the re-base.** 44 modules import the edited 34 files.
  * Rebuilt here without error: 34's `ZeroJoinHigh*`, `ZeroJoinLocal`, `ZeroPairingJoin`,
    `FiniteOrderFrontier_of_witness`, `IsodynamicContinuation(_of_witness)` and mine, all before the
    merge. After the merge and the new `FiniteOrderFrontier.lean`, I rebuilt only the four targets above.
    `IsodynamicContinuation` uses only the name `QS.FiniteOrderFrontier.proof`, whose type is unchanged.
  * **Not rebuilt locally:** `QS.Proofs.AngularRigidity`, `ForceFreeProfile`, `PressureRigidity`,
    `PropagateRotation`, `QS.Tests.PropagateInterfaces`. Their closure contains two uncached Data
    modules, `QS.Data.TransverseInvDegreeFour` (built, 800 s) and `QS.Data.TransverseInvMid`. The latter
    was killed for memory (137) twice inside the 4 GB share, the second time after 2327 s. That run
    then stopped at its 5400 s limit (exit 3) with no Lean error.
  * Why they cannot break on the re-base: none of them, and no module outside `ZeroJoinHigh*` and mine,
    mentions the changed API (`Meridian.High.Join`, `Point`, `lines_return`, `obs_visible`, `Join.tests`,
    `varies`). They reach 34 only through `QS.ZeroPairingJoin`/`zeroJoin_high_modes`, whose statements are
    unchanged. The orchestrator's `check.sh` should confirm.
* **Process note:** the stalled second root build could not be stopped from the sandbox. I started the
  requested `FiniteOrderFrontier` build beside it, which displaced it (the OOM kill above). This broke
  "one Lean run at a time" for about two minutes.

Rerun: `swarm/sw lean-pressure M318 lake build <targets above>`, then
`swarm/sw lean-pressure M318 lake env lean scratch/M318b.lean`.
