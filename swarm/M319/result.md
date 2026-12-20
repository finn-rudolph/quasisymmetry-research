# M319 result · B4.5 product chart `exists_productChart`

**No GAP.** The natural-language proof takes the meridian `γ₀` of the join for granted. I proved it,
and I found nothing wrong. No frozen statement is changed, and none looks false.

## Status

**`QS.FlatFrontierCollar.exists_productChart` is proved.** It has no `sorry`, and `#print axioms` gives
`propext, Classical.choice, Quot.sound`. The statement is unchanged; only `:= sorry` was replaced.

* So `QS.FlatFrontierCollar.exists_flatCollar_pos` (normalization (iii), the collar) is now
  sorry-free too (`#print axioms`: the three standard axioms).
* `QS.FlatFrontier.proof` still uses `sorryAx`, only through obligations that are not this lane's:
  * M310's `flat_highModes` and `flat_fixedModes` (lanes M320, M321);
  * J2 `IsodynamicJoinShear.proof` (M306).
* **New open lemmas: none.**

## Files (all in `lean-pressure/`)

| File | Content |
|---|---|
| `QS/Lib/SmoothFlowCompact.lean` (new, general ODE) | `exists_isFlow_of_compact`, a flow on a neighbourhood of a compact set for a uniform time; `exists_tube`, small times keep the compact set in the domain; `injective_fderiv_of_isFlow`, `D_xFl_τ` injective; `fderiv_flow_field`, `D_xFl_τ (W) = W ∘ Fl_τ` |
| `QS/Proofs/FlatFrontierProductChart.lean` (new) | `IsMeridian`, `IsChart`, `ChartHyp`, `ChartFlow`; `isChart_of_meridian`, the chart `χ(ψ,m,φ) = T_φ Fl_ψ(γ(m))` from a meridian |
| `QS/Proofs/FlatFrontierMeridian.lean` (new) | `exists_meridian` (with `exists_unimodular`, `sameAngle_unimodular`, `exists_azimuth`, `halfPlane_of_angle`, `ray_of_wronskian`, `rotatePoint_eq_of_halfPlane`, `exists_arclength`, `hasDerivAt_rotatePoint_curve`); `flow_eq_rotatePoint_of_mem` |
| `QS/Proofs/FlatFrontierCollar.lean` (M310's, edited) | `exists_productChart` proved from the above. The module docstring and the lemma's docstring are updated. |

No file was added to `QS/Defs`, `QS/Statements` or `QS/Data`, so there is no register row. No frozen
file was touched.

## Checks

Following `lean-pressure/README.md`, "Proof checks": a cached Lake build, cores 4–5, 4 GB, and no
local clean build. The revision is the last commit on branch M319.

* **Build.** All of these pass, exit 0:
  * `swarm/sw lean-pressure M319 lake build QS.Proofs.FlatFrontier` (6,447 jobs);
  * `... QS.Proofs.IsodynamicContinuation QS.Proofs.IsodynamicContinuation_of_witness` (7,327 jobs);
  * `... QS.Proofs.FlatFrontierCollar` after the last docstring edit.

  The new and edited files give no warnings. The only `declaration uses sorry` warnings are in
  `FlatFrontier.lean:90, :96` (M310's two mode lemmas) and in `IsodynamicJoinShear.lean` (J2).
* **Axioms.** `#print axioms` gives `propext, Classical.choice, Quot.sound` for each of:
  * `exists_productChart`, `exists_flatCollar_pos`;
  * `exists_meridian`, `exists_azimuth`, `exists_arclength`;
  * `isChart_of_meridian`, `injective_fderiv_chartMap`;
  * `exists_isFlow_of_compact`, `exists_tube`, `injective_fderiv_of_isFlow`, `fderiv_flow_field`.

  These were run from `lean-pressure/scratch/M319.lean`, which is not in git.
* **Forbidden constructs.** `check.forbidden` of `lean-pressure/check.py` on the four files finds
  nothing.
* **Imports.** `QS.Proofs.AngularRigidity` is not in the import closure of `QS.Proofs.FlatFrontier`
  (94 project modules).
* No `maxHeartbeats` option is used; every file builds within the default.

## Route, and where it departs from the source

M280 proofs/B4.5 §1, "Product chart", gives only the formula `χ(ψ,m,φ) = T_φ Fl^X_ψ(γ₀(m))` and the
claimed properties.

1. **The meridian needs more than the text gives** (`exists_meridian`). The text does not say why
   `S₀ ∩ Π₀` is a single closed curve. I do not classify 1-manifolds. I use the torus chart
   `Y = X t₀` of the join (`IsJointChart`) and the orbit law `Φ_v Y(u) = Y(u + v(N, M))`.
   * On the join `Φ_v = T_v` (`flow_eq_rotatePoint_of_mem`, uniqueness for `x' = R x`). It uses
     only the invariance of the join under `Φ`, which the orbit law gives. The label invariance of
     B4.1a is not needed.
   * Coprimality of `(M, N)` gives `j` with `j₁M - j₂N = 1`. In the angles `σ j + v (N, M)`,
     `T_w` is `v ↦ v + w`, and the fibers are still `2πℤ²`.
   * `c₀(σ) = Y(σ j)`, lifted by the azimuth `θ = -∫⟨R, c₀'⟩/|R|²`. Then `c = T_θ c₀` has zero
     angular speed, so it stays in the open half-plane through `c₀(0)`. The proof uses
     `q²/(p²+q²)` constant and the intermediate value theorem.
   * `c` is regular because `Y` is an immersion and `j`, `(N, M)` are independent.
   * `c` is `2π`-periodic: a rotation that keeps a point of an open half-plane through the axis in
     that half-plane fixes the point.
   * `γ₀ = c ∘ s⁻¹` with `s = ∫|c'|`. The inverse is smooth by `Homeomorph.contDiff_symm_deriv`, and
     `L = s(2π)`.
2. **The flow for a uniform time** (`exists_isFlow_of_compact`). This is a finite cover by the local
   flows of `exists_local_flow`. `IsFlow` is a condition on each initial point separately, so the
   local flows need no gluing. Smoothness then follows from `contDiffOn_infty_of_isFlow` (M198).
   The width `ε` comes from the tube lemma, so that `Fl_ψ(S₀)` stays in the domain for `|ψ| ≤ ε`.
3. **`dχ` is invertible.** This step is not in the text. It is injectivity in dimension 3:
   * `dχ(a,b,c) = Q_φ DFl_ψ(aX + bγ₀' + cR)`;
   * `DFl_ψ` is injective, with left inverse `DFl_{-ψ}` by the group law;
   * `DFl_ψ(X) = X∘Fl_ψ` and `DFl_ψ(R) = R∘Fl_ψ` on `S₀`. The second holds because the flow commutes
     with the rotations on `S₀`, since `X` is equivariant;
   * then `dψ̄(X) = 1`, `dψ̄(γ₀') = dψ̄(R) = 0` and `⟨R, γ₀'⟩ = 0` (the half-plane).
4. **The rest** (`ψ̄∘χ = ψ`, `flow`, `rotation`, `fibers`, `central`, `meridian`):
   * `ψ̄∘χ = ψ` is the first integral `dψ̄(X) = 1`;
   * the fibers use `T_φ Fl_ψ = Fl_ψ T_φ` on `S₀`, the inverse flow, and the fibers of the meridian.

## Proposed changes to frozen statements

None.

## What I noticed

* **Hypotheses of `exists_productChart` that the proof does not use:**
  * `_hbelow`, `_hjet`, `_hspeed`, `_hpos`;
  * `_hprim`, `_hrad`, `_hcent`, `_hprof`, `_hpair`;
  * `_hl`, `_hform`, `_hdmean`.

  `_hWV` is used only for the field `sub`.
* **What it does use:**
  * from `FrontierSetting`: the joint family, so the torus chart `X t₀` and its smoothness; the
    orbit law; the action; `‖e‖ = 1`; compactness of the join;
  * `Z = R` on the join, and the invariance of the join;
  * the facts on `W` and `ψ̄`.

  It is not a careful statement, so I left the hypothesis list as M310 wrote it.
* **Reusable pieces:**
  * `QS/Lib/SmoothFlowCompact.lean` is general: a uniform flow near a compact set, the tube, an
    injective `D_xFl`, and `D_xFl(W) = W∘Fl`.
  * `exists_arclength`: arclength for any smooth regular periodic curve in `E3`.
  * `exists_azimuth`: a smooth azimuth lift for a curve off an axis.
  * `isChart_of_meridian` holds for any compact invariant `S` and any invariant `f` with
    equivariant gradient. It could serve other collars, for example the zero-join ones.
  * `flow_eq_rotatePoint_of_mem` is the variant of `ZeroJoinTorus.flow_eq_rotatePoint_on_leaf`
    without label invariance.
* **The two remaining B4.5 lemmas** of M310 do not depend on this one.
