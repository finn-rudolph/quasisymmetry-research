# M310 result · B4.5 `QS.FlatFrontier`

**No GAP.** I found nothing wrong in the natural-language proof. No frozen statement is changed, and none looks
false.

**Status.** `QS.FlatFrontier.proof` (`lean-pressure/QS/Proofs/FlatFrontier.lean`) is **proved except for three
named `sorry` lemmas**. These are new obligations. It also uses five frozen companions through their `.proof`.

* After merging origin/swarm (14:07, INBOX: M307 and M305 merged), four of them are proved on the standard axioms
  (`#print axioms` here): B4.1a `FamilyTranslation`, B4.1d `TranslationDefect`, J1 `IsodynamicJoinGeometry`
  and C `FlatFrontierEstimates`.
* **The only inherited obligation is J2 `IsodynamicJoinShear.proof`** (a `sorry` stub; M306 is running).

B4.1c `SymmetryOfMatch` is **no longer used** (see "Departures" 5). B4.1b is not used either.

| Open lemma (whole proof `sorry`) | File | What it is | Why open |
|---|---|---|---|
| `QS.FlatFrontierCollar.exists_productChart` | FlatFrontierCollar.lean | B4.5 §1 "Product chart", §4 choice 1. Given the collar `W` and the facts on `ψ̄` listed below, it gives `L`, `ε` and the chart `χ(ψ,m,φ) = T_φ Fl^X_ψ(γ₀(m))` with all fields of `IsProductChart` | Still open: the meridian `γ₀` of the join by arclength in a half-plane (`meridian`, `central`); the flow of `X = ∇ψ̄/|∇ψ̄|²` for `|ψ| ≤ ε` uniformly near the join; `ψ̄ ∘ χ = ψ`, `flow`, `rotation`; injectivity mod `(L, 2π)` (`fibers`); `dχ` invertible. A long geometric construction. The project's sorry-free `QS/Lib/SmoothFlow*` (M198, M285: `flow_smooth`, `flow_box`, `timeMap`) supplies the ODE part. |
| `QS.FlatFrontierProof.flat_highModes` | FlatFrontier.lean | E1 with E2a: the modes `\|n\| ≥ N₁` on the level `ψ = τ` are `≤ C_m \|n\|^{κ-m} F_τ^{1+η}` | The analytic core (R, S, O, G, E1a–c, E2a); M280 estimates tens of thousands of Lean lines. |
| `QS.FlatFrontierProof.flat_fixedModes` | FlatFrontier.lean | E2b: each fixed mode `n ≠ 0` is `≤ C_{n,M} τ^M F_τ^{3/2}` on `D_τ` | The same core (R, S, O.4, C, J1, J2). |

* The two mode lemmas take J1, J2 and C as hypotheses. Their conclusions are the `Prop`s `FlatCollar.HighModes`
  and `FlatCollar.FixedModes` (FlatFrontierSum.lean).
* `exists_productChart` takes no companion. It takes the first block of `FlatCollar.Valid` and these proved facts:
  * `Z = R` on the join `S₀`, and `S₀` is rotation invariant;
  * `W` is open, `S₀ ⊆ W ⊆ V`, rotation invariant and off the axis;
  * `ψ̄ = d.mean` is smooth on `W` and rotation invariant;
  * `ψ̄ = 0` and `dψ̄ = dΨ` on `S₀`;
  * `dψ̄ ≠ 0` on `W`;
  * `∇ψ̄` is rotation equivariant on `W`.

  The slab maxima `F` are not part of the open lemma (`IsProductChart` is `Valid` without `maximum`).

**Proved, standard axioms only** (`#print axioms`: `propext`, `Classical.choice`, `Quot.sound`, or a subset):

| Step of M280 proofs/B4.5 | Lean | File |
|---|---|---|
| Σ (summation; choices 8 and 10 of §4) | `FlatCollar.exists_departure_eq_zero` | FlatFrontierSum.lean |
| B4.5.0 (reduction) | `FlatCollar.continues_of_F_eq_zero` | FlatFrontierReduce.lean |
| Normalization (i), label reversal | `FlatReverse.frontierSetting_neg`, `fluxJet_neg`, `continues_of_neg`, … | FlatFrontierReverse.lean |
| Normalization (ii), sign of `w` (J1 gives `w(t₀) ≠ 0`) | `FlatReverse.frontierSetting_flip`, `continues_flip_iff`, `FlatFrontierProof.exists_flatCollar` | FlatFrontierReverse.lean, FlatFrontier.lean |
| Normalization (iii), `Ψ = ∫_{t₀}^s w`, `∇Ψ = B × Z`, `A` in flux, `l` (from B4.1a, B4.1d) | `FlatFrontierCollar.exists_flatCollar_pos` (from `exists_productChart`), `primitive_props`, `contDiffOn_comp_invFunOn`, `freeCircleAction_sep` | FlatFrontierCollar.lean |
| §1 Objects: `Z = R` on `S₀` from below, `S₀` invariant under every `T_φ` | `FlatFrontierCollar.join_invariant` | FlatFrontierCollar.lean |
| §1 Objects: the collar `U₀`, and a shrink with `dψ̄ ≠ 0` | `exists_collar`, `exists_subcollar` | FlatFrontierCollar.lean |
| §1 Objects: `ψ̄ = orbitMean o e Ψ`: smooth, invariant, `ψ̄ = 0` and `dψ̄ = dΨ` on `S₀`; `∇ψ̄` equivariant | `FlatFrontierMean.mean_props`, `gradient_mean_equivariant` | FlatFrontierMean.lean |
| §1 Slabs: `D_τ` compact, `F_τ = max_{D_τ} \|v\|` attained | `IsProductChart.isCompact_slab`, `isGreatest_slab` | FlatFrontierCollar.lean |
| Assembly | `FlatFrontierProof.flatFrontier_of`, `QS.FlatFrontier.proof` | FlatFrontier.lean |
| R, layer A (M288's rows (4), A1–A5) | `QS.FlatRows.Rows.*` | FlatFrontierRows.lean |
| R.6 (M288 §4): (F1), (F2), `L_d`, `L_u`, `c_s`, null | `QS.FlatRows.Frame.F1` … `null` | FlatFrontierRows.lean |
| Layer K (M288 §5): the concrete coefficients form a `Frame` (K1–K4), K5–K8 | `QS.FlatRows.Concrete.frame`, `K1` … `K8`, `K5_q` | FlatFrontierRows.lean |
| Slow factor and E1b Steps 2–4 (M288 §4) | `Data.null_ker`, `Frame.L_null`, `Frame.slow` (the 306-term identity), `Data.det_forms`, `vecMul_Mf`, `vecMul_Mf_sq`, `det_N2`, `q_eq`, `det_orbitRows` (4×4), `Concrete.q_concrete` | FlatFrontierRowsDet.lean |

The R files are not yet used by the open lemmas. They are inputs for E1/E2b.

**Checks** (README "Proof checks"; cached Lake build of the affected roots, cores 12–13, 4 GB; no local clean
build):

* Revision: commit `efb2cd9` on branch M310. It is the merge `770fc80` of origin/swarm plus a docstring rewrap
  in FlatFrontierCollar.lean. This file is committed after it. All checks below were run after the merge.
  After the rewrap, `QS.Proofs.FlatFrontier` was rebuilt and `check.forbidden` rerun.
* Build:
  `swarm/sw lean-pressure M310 lake build QS.Proofs.FlatFrontier QS.Proofs.FlatFrontierRowsDet QS.Proofs.IsodynamicContinuation QS.Proofs.IsodynamicContinuation_of_witness`
  passes (exit 0; 7,323 jobs; it compiled the merged C and J1 files). The last two are the existing importers of
  `QS.Proofs.FlatFrontier`.
  * In the eight M310 files, the only warnings are `declaration uses sorry` for the three open lemmas
    (`FlatFrontierCollar.lean:75`, `FlatFrontier.lean:90`, `:96`).
  * J2's `.proof` warns in its own file.
* Axioms: `#print axioms` on the 30 main declarations and the five companions' `.proof`
  (`lean-pressure/scratch/M310.lean`, not in git; exit 0).
  * `sorryAx` occurs exactly in the three open lemmas, in `IsodynamicJoinShear.proof` and in the declarations
    above them: `exists_flatCollar_pos`, `exists_flatCollar`, `continues_of_below`, `flatFrontier_of`,
    `QS.FlatFrontier.proof`.
  * Every other listed declaration uses only standard axioms.
* Forbidden constructs: `check.forbidden` of `lean-pressure/check.py` on the eight files gives no hits.
* Imports: no file in their import closure is `QS.Proofs.AngularRigidity` (88 project modules after the merge).
* Register: no new file in `QS/Defs`, `QS/Statements` or `QS/Data`, so no register row.

Files (all new, `lean-pressure/QS/Proofs/`): `FlatFrontier.lean` (replaces the stub), `FlatFrontierSum.lean`,
`FlatFrontierReverse.lean`, `FlatFrontierReduce.lean`, `FlatFrontierCollar.lean`, `FlatFrontierMean.lean`,
`FlatFrontierRows.lean`, `FlatFrontierRowsDet.lean`.

## Where the route departs from the source

1. **Modes in Cartesian components.**
   * `HighModes` and `FixedModes` bound `azimuthalMode o e v x i n` (ZeroJoinSlab). These are the Cartesian
     components of the modes of the departure in the rotating frame, not the frame modes `a_{T,n}, d_n, u_n`.
   * The frame `T, N_⊥, R` is equivariant. So the Cartesian modes at `x` are
     `a_{T,n}T(x) + d_n N_⊥(x) + u_n R(x)` times a phase (`azimuthalMode_frame`, ZeroJoinFrame:93).
   * The source's bounds give these with one more constant, `max(1, sup ρ)`. This keeps the frame out of the
     interface.
2. **Σ** follows the text, with three points of detail:
   * Fourier inversion at one point (`norm_le_of_modeWeight_bound`, ZeroJoinFourier, weight `1/(1+n²)`).
   * The zero mode is bounded by C.5; the zero mode *is* the rotating mean (`azimuthalMode_zero_eq`).
   * The maximum is handled as in choice 10. If `F_τ₂ > 0` is attained at level `r`, then `F_r = F_τ₂`, and
     `F ≤ K F^{1+η}` contradicts `F_τ₂ ≤ C₁τ₂` small. A maximum on the join (`r = 0`) is excluded by C.1.
3. **B4.5.0.** The text cites "the argument of ZeroJoinShrink". I prove it directly:
   * `χ((-τ,τ)×ℝ²)` is open (inverse function theorem), so it contains the full leaves near `t₀`.
   * On `D_τ`, `Z = R` gives `Ψ ∘ χ = ψ`.
   * A leaf `t > t₀` is connected. It meets `χ((0,τ)×ℝ²)` and misses the closed part `ψ = 0`, so it lies in `D_τ`.
4. **Normalization (ii)** is derived from J1.1 (`w ≠ 0` on the join) instead of being assumed.
5. **B4.1c is not needed.** §1 cites B4.1c for "`S₀` is invariant under every `T_φ`". I prove it from the known
   side alone:
   * `v = Z - R` is flat on `S₀` by continuity from below (`matchesRotationToAllOrders_of_below`, B4.4a Step 6).
   * So `Z = R` on `S₀`, and `Φ_φ = T_φ` on `S₀` by uniqueness for `x' = R x`
     (`rotatePoint_mem_leaf`, ZeroJoinTorus, lane M250).
   * `FlatFrontier.proof` therefore no longer depends on `SymmetryOfMatch.proof`. (J1 and J2 may use B4.1c in
     their own proofs.)
6. **`ψ̄` on a general collar.** M250's lemmas on the rotation mean are stated for `ZeroJoinSetting`, which
   includes `A(t₀) = 0`.
   * `FlatFrontierMean` reproves the four that B4.5 needs: `hasDerivAt_rotate`, `abs_sub_orbitMean_sub_le`,
     `fderiv_primitive_departure_eq_zero` and `fderiv_orbitMean_eq`.
   * Its hypotheses are the primitive, a smooth generator and flatness on `S`, on any open invariant `W` with
     `S ⊆ W ⊆ V`.
   * The proofs are M250's, adapted.

## Steps that needed more than the text

* Besides E1, E2a, E2b and B4.5.0, Σ needs the zero mode (C.5) and C.1 for the maximum on the join; both are in C.
* The profile `A` as a function of `Ψ` (§1, "A, w from B4.1a.3") needs `ψ⁻¹` to be smooth. The inverse function
  theorem gives it (`contDiffOn_comp_invFunOn`).
* The restricted band needs the circle action restricted (`freeCircleAction_sep`, from `s ∘ Φ_v = s` of B4.1a).
* `F_τ` needs compact slabs. With unrestricted lifted angles, compactness follows from `fibers` (one period of
  both angles covers `D_τ`).

## Proposed changes to frozen statements

None.

## What I noticed

* **Hypotheses not needed in Σ.**
  * E2b is used only with `M = 0` (`τ^0 F^{3/2} ≤ F^{1+η}` once `η ≤ 1/2` and `F ≤ 1`). So choice 8's
    "`M > C_n + 2`" is not needed for the summation.
  * E1 is used for one `m = ⌈κ⌉ + 2`.
* **Inputs the collar does not use.** `exists_productChart` takes `hjet` only for uniformity; the chart uses
  the known side and `w > 0`. B4.1b (`RotationIsTranslation`) and B4.1c are not used.
* **Reusable pieces.**
  * `FlatReverse` (label reversal and the generator sign of `FrontierSetting`, `HasFluxStrengthJet`,
    `Continues`) serves B4.3 and B4.4 as well.
  * `FlatCollar.continues_of_F_eq_zero` and `FlatCollar.exists_departure_eq_zero` hold for any valid flat collar.
  * `FlatFrontierMean` is general.
* **For the E-lemmas.**
  * M288 REVIEW next steps 1, 2 and 5 are done, with Steps 2–4 of E1b and the slow factor. Not done from
    step 2: the single `ring` for `L = TC₅ + C₅M₀ + C₄M₁`.
  * Still missing for R: Lemma G (step 4), and the forcing bookkeeping (open question 1).
  * As the M288 referee asks, R.6 carries the `H I r̂` term (docstring of the R.6 section).
* **Module system.** The definitions of `FlatFrontierRows` (`Data.J`, `Concrete.data`, …) are not `@[expose]`d.
  Downstream files cannot unfold them, so identities that need their bodies belong in that file (as `K5_q`
  does). Exposing the whole file fails: the body of `Concrete.frame` uses a privately imported Mathlib name.
