# M317 result

Lane M317, proof writer for X318's frozen B4.4 statements `QS.IsodynamicNonzeroPairingJoin` (B4.4c) and
`QS.IsodynamicJoinTests` (Proposition A), in `lean-pressure/`. Code revision checked: `6688daa` (merge of
`origin/swarm` at `742def1`); the following commit only adds this report and NOTES.

**GAP: none.** No step of M287 §1.3 (A1–A4) or of the B4.4c assembly failed. Nothing touches a frozen statement.

## Per statement

### `QS.IsodynamicNonzeroPairingJoin` (B4.4c): proved except for named `sorry` lemmas

`QS.IsodynamicNonzeroPairingJoin.proof` (`QS/Proofs/IsodynamicNonzeroPairingJoin.lean`) depends on
`[propext, sorryAx, Classical.choice, Quot.sound]`. The `sorry` comes only from:

* **new**, Proposition A: `QS.IsoJoin.J_visible`, `delta_visible`, `quad_visible`, `obs_visible` (below);
* **inherited**, Proposition B: `QS.IsodynamicJoinFixedModes.proof`, which is still a `sorry` stub in this tree
  (M318's lane).

Everything else in the chain is proved on the standard axioms:

| step | Lean | file |
|---|---|---|
| A1 orbit at `t₀` | from `IsFamilyTranslation.orbit` (inline) | `IsodynamicNonzeroPairingJoin` |
| A2 `a(t₀) ≠ 0` | `QS.IsoJoin.speed_ne_zero` | `IsodynamicJoinGlue` |
| A3 order transfer | `QS.IsoJoin.exactOrder_of_family` | `IsodynamicJoinOrder` |
| A4 inputs | `QS.IsodynamicJoinInputs.proof` (M316, merged) | — |
| zero mode | `QS.joinCore_mean_mode` | `IsodynamicJoinMean` |
| high modes | `QS.IsoJoin.high_modes` (34's `Uniform.cartesian`) | `IsodynamicJoinGlue` |
| fixed modes | `QS.IsoJoin.fixed_modes` (Prop B at loss 1/4 + 34's `Inputs.transfer`) | `IsodynamicJoinGlue` |
| summation, collar | 34's `eq_zero_on_slab_of_modes`, `exists_open_of_slabs`, `collar_of_open` | `IsodynamicNonzeroPairingJoin` |

### `QS.IsodynamicJoinTests` (Proposition A): proved except for four named `sorry` lemmas

`QS.IsodynamicJoinTests.proof` (`QS/Proofs/IsodynamicJoinTests.lean`) is the conjunction of

```
J_visible     (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).J
delta_visible (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).Δ
quad_visible  (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).quad
obs_visible   (h : d.TestSetting c α U j x) : d.Visible x (d.tests α).obs
```

`TestSetting` packages the hypotheses of the frozen statement at one point `x ∈ d.S`, nothing more
(`core, orbit, speed, center, pairing : α c ≠ 0, adapted, jets, order : d.ExactOrder α j, mem`).

**Why open.** M287's route for each test runs in 34's jet domain (`Point`, `View`, `Track`, `Trace`, `Path`,
`Curve`, …). All of it is typed by 34's `Meridian.High.Join`, which has `ha : α c = 0`. That is false here, and
`Path`, `Curve` and the replaced files use it through `Join.pair/field/strength`. The import chain also ties the
"core" files to replaced ones (`Physical → Basic`, `View → First`, `Force → Shear`), so a mechanical copy would
mean porting almost all 30 files. The new mathematics is P1–P10 (magnetic paths with velocity `bT + (A₀/ρ²)R`),
G1–G6 (G2 = Lemma 1, G4 = `curved'`, G5 tower, G6 = Lemma 2), V1–V7 and `Layer₀` steps 2–4. M287 estimates
1,000–2,000 new lines. That was out of reach in this lane once B4.4c and A3 were done.

Proved and not yet used: the ring-level core of the slow test, M287 §2.2 O0–O3 and §2.6 Step 1
(`QS.IsoJoin.Zp`, `Zideal`, `prod_order`, `Layer₀.Good.advance/pivot`, `Layer₀.obstruction₀`) in
`QS/Proofs/IsodynamicJoinLayer.lean`, standard axioms.

## Where the route departs from the source

* **A2** comes from the adapted reference, not Lagrange multipliers: `Adapted.nonzero` gives `∇Ψ ≠ 0` on
  `U ⊇ S`, and `action.speed` gives `∇Ψ = a(s)∇s`. That takes about 15 lines, against M287's estimate of 40–80.
* **A3** is done in the family variables, not through M287's triangular change `X^i = a^{-i}Y^i + …`.
  * Let `Y = uncurry X`, so that `X∘Y = DY(κ, β₁, β₂)` (`frameCoeff`, `pull`). Since `s∘Y = t`, `κ = (Xs)∘Y`.
  * By `action.speed` and `X_flux`, `κ·a(t) = 1 + φ∘Y`, where `φ = (Ψ − ψ̄)′X` is flat on `S` (`Jets`). So the
    `t`-jets of `κ` at `t₀` do not depend on `u`, and `κ(t₀, ·) = a(t₀)⁻¹`. This needs no smoothness of `a`.
  * `Λ = ‖B_*‖²` on `U` (`lambda_eq`) and `|B|² − Λ` is flat on `S` (`strength_flat`). Hence `Λ∘Y` and `|B|²∘Y`
    have the same `t`-jets (`lambda_jets`).
  * The triangular induction `QS.LabelJet.leading` (Schwarz for `∂ᵤ`) then gives `j = n₀`, the least failed
    flux order.
* **Zero mode.** 34's chain (`ZeroJoinFacts/Shrink/Compare/Mean`) reads neither zero pairing nor the angular
  leaves; it only uses `speed_ne_zero`. It was ported by script (`swarm/M317/gen_mean.py`) onto `JoinCore`, which
  is 34's setting without `leaves`/`pairing_zero` and with `speed`.
* **Prop B** is used at loss `τ = 1/4` and converted to Cartesian mode bounds with 34's `Meridian.Inputs.transfer`.

## Proposed changes to frozen statements

None.

## Noticed

* **A3 needs much less than `d.Valid`.** It uses the band, `action.speed`, `action.primitive.smooth`, `mem`,
  `leaves.constant` (only for `n₀ ≥ 1`), `Adapted α U` and `Jets α`. It does not use `flat`, `Orbit`, the angular
  leaves or the pairing.
* **A3's conclusion is stronger than stated.** `j` equals the least `n` with `¬ HasFluxStrengthJet d.B X d.t₀ n`,
  and for every `i ≤ j` the value `X^iΛ(X t₀ u) − a(t₀)^{-i} ∂ₜ^i|B(X t u)|²|_{t₀}` does not depend on `u`.
* **Duplicates to resolve at merge.** `JoinCore` coincides field for field with M316's `JoinSetting`, which was
  merged after I wrote it. `joinCore_mean_mode` duplicates M318's unmerged `IsoZeroJoin.mean_mode`. Either can go;
  B4.4c only uses the statement. There are no name clashes: M318 works in `QS.IsoZeroJoin`/`QS.IsoFixedModes`,
  M317 in `QS.IsoJoin`, `QS.LabelJet`, `QS.FlatJet`.
* **Reusable lemmas.**
  * `QS.LabelJet` (`IsodynamicJoinLabelJet.lean`): `t`-jets on `ℝ × ℝ²`, Schwarz `dt_du`, `jet_du_eq_zero`,
    triangular `leading`.
  * `QS.FlatJet` (`IsodynamicJoinFlat.lean`): flat functions under bilinear maps, derivatives and fields, and
    pull-back along a curve (`comp_curve`).
  * Joint-family frame lemmas in `QS.IsoJoin`: `family_inverse_apply`, `family_label`, `family_inverse_smooth`,
    `pull`, `smooth_along_iterate`, `lambda_eq`.
  * `IsodynamicJoinGlue.lean`: X318's fit made public, plus `tests_iff`, `uniform`, `center`, `S_nonempty`.
* **Next step for Prop A.** M318 has re-based 34's `Join` in place on `JoinSetting` + `orbit`, but kept `ha`.
  After M318 merges, the next step is to split `ha` (and `pair/field/strength`) into an extension of `Join`. The
  core files (`Point … View`, `Pressure`) would then be typed by the `ha`-free part, and P1–P10 and G1–G6 can be
  written on it.
* **Sandbox.** Writing to `QS/Lib/` was denied by the sandbox permissions, so the generic libraries are in
  `QS/Proofs/`.

## Checks (lean-pressure README, Proof checks)

* Cached Lake build at `6688daa` via `swarm/sw lean-pressure M317 lake build` of `QS.Proofs.IsodynamicNonzeroPairingJoin`,
  `QS.Proofs.IsodynamicJoinTests`, `QS.Proofs.IsodynamicJoinLayer`, `QS.Proofs.IsodynamicJoinOrder`,
  `QS.Proofs.IsodynamicJoinGlue`, `QS.Proofs.IsodynamicJoinMean`, `QS.Proofs.IsodynamicJoinLabelJet`,
  `QS.Proofs.IsodynamicJoinFlat`: success. The only `sorry` warnings are the four test lemmas and the inherited
  `IsodynamicJoinFixedModes`.
* `#print axioms` (`lean-pressure/scratch/M317ax.lean`, untracked):
  * `[propext, sorryAx, Classical.choice, Quot.sound]`: `IsodynamicNonzeroPairingJoin.proof`,
    `IsodynamicJoinTests.proof`, `IsodynamicJoinFixedModes.proof` (inherited), `J_visible`, `delta_visible`,
    `quad_visible`, `obs_visible`.
  * `[propext, Classical.choice, Quot.sound]`: `IsodynamicJoinInputs.proof`, `exactOrder_of_family`,
    `LabelJet.leading`, `FlatJet.comp_curve`, `joinCore_mean_mode`, `fixed_modes`, `high_modes`,
    `speed_ne_zero`, `Layer₀.obstruction₀`.
* Frozen `QS/Statements`, `QS/Defs` and `QS/Lib` are unchanged against the merge base. `native_decide` is not
  used. `lean/check.sh` was not run, because the pressure workflow replaces it.

## Files (`lean-pressure/QS/Proofs/`, all new except the two X318 stubs)

`IsodynamicNonzeroPairingJoin.lean` (stub → proof), `IsodynamicJoinTests.lean` (stub → proof from four named lemmas),
`IsodynamicJoinOrder.lean`, `IsodynamicJoinLabelJet.lean`, `IsodynamicJoinFlat.lean`, `IsodynamicJoinGlue.lean`,
`IsodynamicJoinMean.lean` (generated by `swarm/M317/gen_mean.py`), `IsodynamicJoinLayer.lean`.
