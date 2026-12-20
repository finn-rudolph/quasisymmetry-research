# M310 result · B4.5 `QS.FlatFrontier`

**No GAP.** Nothing in the natural-language proof was found wrong. No frozen statement is changed, and none
looks false.

**Status.** `QS.FlatFrontier.proof` (`lean-pressure/QS/Proofs/FlatFrontier.lean`) is proved **except for three
named `sorry` lemmas** (new obligations) and the six frozen companions it uses through their `.proof`
(inherited obligations, all still `sorry` on this branch: B4.1a `FamilyTranslation`, B4.1c `SymmetryOfMatch`,
B4.1d `TranslationDefect`, J1 `IsodynamicJoinGeometry`, J2 `IsodynamicJoinShear`, C `FlatFrontierEstimates`).

| Open lemma (whole proof `sorry`) | File | What it is | Why open |
|---|---|---|---|
| `QS.FlatFrontierCollar.exists_productChart` | FlatFrontierCollar.lean | B4.5 §1 "Product chart" and "Slabs", §4 choice 1: the rotation-invariant collar `W`, the chart `χ(ψ,m,φ) = T_φ Fl^X_ψ(γ₀(m))`, `L`, `ε`, the slab maxima `F` | A multi-thousand-line geometric construction (meridian of the join by arclength, the flow of `X = ∇ψ̄/|∇ψ̄|²`, injectivity mod periods). `FlatCollar.Valid.flow` forces a genuine flow box; Mathlib has no smooth dependence of flows, but the project's `QS/Lib/SmoothFlow*` (M198: `IsFlow`, `contDiffOn_infty_of_isFlow`, `flow_box`) does. |
| `QS.FlatFrontierProof.flat_highModes` | FlatFrontier.lean | E1 with E2a: modes `|n| ≥ N₁` on the level `ψ = τ` are `≤ C_m |n|^{κ-m} F_τ^{1+η}` | The analytic core (R, S, O, G, E1a–c, E2a), tens of thousands of Lean lines by M280's estimates. |
| `QS.FlatFrontierProof.flat_fixedModes` | FlatFrontier.lean | E2b: each fixed mode `n ≠ 0` is `≤ C_{n,M} τ^M F_τ^{3/2}` on `D_τ` | Same core (R, S, O.4, C, J1, J2). |

Both mode lemmas take J1, J2 and C as hypotheses (`QS.IsodynamicJoinGeometry` etc.), the collar takes B4.1c.
Their conclusions are the `Prop`s `FlatCollar.HighModes` and `FlatCollar.FixedModes` (FlatFrontierSum.lean).

**Proved, standard axioms only** (`#print axioms`: `propext`, `Classical.choice`, `Quot.sound`):

| Step of M280 proofs/B4.5 | Lean | File |
|---|---|---|
| Σ (summation; choices 8 and 10 of §4) | `FlatCollar.exists_departure_eq_zero` | FlatFrontierSum.lean |
| B4.5.0 (reduction) | `FlatCollar.continues_of_F_eq_zero` | FlatFrontierReduce.lean |
| Normalization (i), label reversal | `FlatReverse.frontierSetting_neg`, `fluxJet_neg`, `continues_of_neg`, … | FlatFrontierReverse.lean |
| Normalization (ii), sign of `w` (with J1 for `w(t₀) ≠ 0`) | `FlatReverse.frontierSetting_flip`, `FlatFrontierProof.exists_flatCollar` | FlatFrontierReverse.lean, FlatFrontier.lean |
| Normalization (iii), `Ψ = ∫_{t₀}^s w`, `∇Ψ = B × Z`, `A` in flux, `l` (from B4.1a, B4.1d) | `FlatFrontierCollar.exists_flatCollar_pos` (from `exists_productChart`) | FlatFrontierCollar.lean |
| Assembly | `FlatFrontierProof.flatFrontier_of`, `QS.FlatFrontier.proof` | FlatFrontier.lean |
| R, layer A (M288's rows (4), A1–A5) | `QS.FlatRows.*` (not yet used) | FlatFrontierRows.lean |

**Checks** (cached Lake build of the affected roots only, cores 12–13, 4 GB; no local clean build, as the brief
says): `swarm/sw lean-pressure M310 lake build QS.Proofs.FlatFrontier QS.Proofs.FlatFrontierRows` passes, with
`sorry` warnings exactly for the three open lemmas and the six inherited `.proof`s. `#print axioms` via
`lean-pressure/scratch/M310.lean` (not in git). The forbidden-construct filter of `lean/check.py`
(`check.forbidden`) on the six new files: no hits. No new file in `QS/Defs`, `QS/Statements` or `QS/Data`, so no
register row. Revision: see the last `[M310]` commit on branch M310.

## Where the route departs from the source

1. **Modes in Cartesian components.** `HighModes` and `FixedModes` bound `azimuthalMode o e v x i n` (ZeroJoinSlab),
   the Cartesian components of the modes of the departure in the rotating frame, instead of the frame modes
   `a_{T,n}, d_n, u_n`. The frame `T, N_⊥, R` is equivariant, so the Cartesian modes at `x` are
   `a_{T,n}T(x) + d_n N_⊥(x) + u_n R(x)` (`azimuthalMode_frame`, ZeroJoinFrame:93) times a phase; the source's
   bounds give these with one more constant `max(1, sup ρ)`. This keeps the frame out of the interface.
2. **Σ** follows the text, with Fourier inversion at one point (`norm_le_of_modeWeight_bound`, ZeroJoinFourier,
   weight `1/(1+n²)`), the zero mode bounded by C.5 (the zero mode *is* the rotating mean,
   `azimuthalMode_zero_eq`), and the maximum handled as in choice 10: if `F_τ₂ > 0` is attained at level `r`,
   then `F_r = F_τ₂` and `F ≤ K F^{1+η}` contradicts `F_τ₂ ≤ C₁τ₂` small; a maximum on the join (`r = 0`) is
   excluded by C.1.
3. **B4.5.0.** The text cites "the argument of ZeroJoinShrink". I prove it directly: `χ((-τ,τ)×ℝ²)` is open
   (inverse function theorem, `HasStrictFDerivAt.map_nhds_eq_of_surj`), so it holds the full leaves near `t₀`
   (`leaves_subset_of_open`); on `D_τ`, `Z = R` gives `RΨ = ⟨B×Z, Z⟩ = 0`, hence `Ψ ∘ χ = ψ`; a leaf `t > t₀` is
   connected, meets `χ((0,τ)×ℝ²)` (intermediate values of `s` along `r ↦ χ(r,0,0)`) and misses the closed part
   `ψ = 0` (there `Ψ = ψ(t) > 0`), so it lies in `D_τ`.
4. **Normalization (ii)** is derived from J1.1 (`w ≠ 0` on the join) instead of being assumed.

## Steps that needed more than the text (accepted in outline: Σ)

* Σ needs, besides E1, E2a, E2b and B4.5.0, the zero mode (C.5) and C.1 for the maximum on the join; both are in C.
* The profile `A` as a function of `Ψ` (§1 "A, w from B4.1a.3") needs `ψ⁻¹` smooth: inverse function theorem,
  `FlatFrontierCollar.contDiffOn_comp_invFunOn`.
* The restricted band needs the circle action restricted (`freeCircleAction_sep`, from `s ∘ Φ_v = s` of B4.1a).

## Proposed changes to frozen statements

None.

## What I noticed

* **Hypotheses not needed in Σ.** E2b is used only with `M = 0` (`τ^0 F^{3/2} ≤ F^{1+η}` once `η ≤ 1/2`, `F ≤ 1`),
  so choice 8's "`M > C_n + 2`" is not needed for the summation; E1 is used for one `m = ⌈κ⌉ + 2`.
* **The collar needs no flux jets.** `exists_productChart` takes `hjet` only for uniformity; the chart uses the
  known side (flatness of `v` on the join) and `w > 0`. B4.1b (`RotationIsTranslation`) is not used anywhere.
* **Reusable.** `FlatReverse` (label reversal and generator sign of `FrontierSetting`, `HasFluxStrengthJet`,
  `Continues`) serves B4.3 and B4.4 as well. `FlatCollar.continues_of_F_eq_zero` and
  `FlatCollar.exists_departure_eq_zero` hold for any valid flat collar. `freeCircleAction_sep`,
  `contDiffOn_comp_invFunOn`, `primitive_props` are general.
* **For the E-lemmas.** The rows of R are in `QS/Proofs/FlatFrontierRows.lean` (M288's layer A, unchanged
  statements; unused `simp` arguments dropped, compiles clean). Still missing for R (M288 REVIEW, next steps 2–5):
  R.6 as six `linear_combination … * p.inv` lemmas, Lemma G, the `Data` instance and K1–K8.
