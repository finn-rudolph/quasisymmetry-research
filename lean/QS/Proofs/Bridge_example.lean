module

public import QS.Statements.Bridge
public import QS.Proofs.Level2_example
public import QS.Proofs.TStar4WitnessPoint
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! The bridge on the example of its witness (`lean/statements/Bridge.md`, Witnesses), for the components
`t, c, d, a` of `P' = D(P)`: for the unit circle, the field `B₁ = ∇(φ + z log R)`, the frame (inward normal,
vertical vector) and every profile of `B₁` around a point of the circle, the frame quotient is the constant point
`(1, -i/2, i/2, -i, 0, 0, 0)`, the constants of the profile begin with `δ = 2i`, `h_F = 1`, and the frozen
components `D_t, D_c, D_d, D_a` vanish there. This checks the conventions of `QS/Defs/AxisData.lean` and
`QS/Defs/Profile.lean` against the frozen data inside Lean; it is used by no statement. The components
`D_u, D_v, D_η` and the rows contain the other twelve constants of the profile and are checked by the script
`swarm/M171/check/convention_check.py` only. -/

@[expose] public section

namespace QS

open TStar

noncomputable section

theorem IsChartPoint.map_xi {φ : ChartRing →ₐ[ℂ] ℂ} {p : Coord → ℂ} (h : IsChartPoint φ p) (j : Fin 3) :
    φ (proj (xi j)) = (p (position j))⁻¹ := by
  have h1 := congrArg φ (coord_mul_proj_xi j)
  rw [map_mul, h, map_one] at h1
  exact eq_inv_of_mul_eq_one_right h1

/-- The value of a specialized table at a point of the chart. -/
theorem IsChartPoint.map_specialize {φ : ChartRing →ₐ[ℂ] ℂ} {p : Coord → ℂ} (h : IsChartPoint φ p)
    (k : Constants ℂ) (s : TermTable) :
    φ (proj (specialize k s)) = algebraMap ℚ ℂ s.scale * s.numerator
      (symbols (p .t) (p .c) (p .d) (p .a) (p .u) (p .v) (p .eta) (p .t)⁻¹ (p .c)⁻¹ (p .d)⁻¹ id k) := by
  have hx : ∀ i, φ (proj (x i)) = p i := h
  have hxi : ∀ j, φ (proj (xi j)) = (p (position j))⁻¹ := h.map_xi
  change (φ.toRingHom.comp proj.toRingHom) (_ * _) = _
  rw [map_mul, RingHom.map_rat_algebraMap, Witness.map_numerator]
  congr 2
  funext i
  fin_cases i <;> simp [symbols, hx, hxi, position]

/-- The value of a component of the derivation at a point of the chart. -/
theorem IsChartPoint.map_D_coord {φ : ChartRing →ₐ[ℂ] ℂ} {p : Coord → ℂ} (h : IsChartPoint φ p)
    (k : Constants ℂ) (i : Coord) :
    φ (D k (coord i)) = algebraMap ℚ ℂ (fieldTable i).scale * (fieldTable i).numerator
      (symbols (p .t) (p .c) (p .d) (p .a) (p .u) (p .v) (p .eta) (p .t)⁻¹ (p .c)⁻¹ (p .d)⁻¹ id k) := by
  rw [D, chartDerivation_coord, field, h.map_specialize]

end

end QS

namespace QS.AxisWitness

open NWitness TStar

noncomputable section

/-- Every profile of `B₁` around a point of the unit circle has `w(1, 0) = -4`. -/
theorem w_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ} (hs : circle s ∈ U) :
    w ((1 : ℝ), (0 : ℝ)) = -4 := by
  have hx := circle_mem_offAxis s
  have hW := hprof.W_eq _ hs
  have e : (Fh (1, 0), Gh (1, 0)) = ((1 : ℝ), (0 : ℝ)) := PhiFG_one_zero
  rw [fieldW_B1 hx, fieldF_B1 hx, fieldG_B1 hx, sz_circle, e, Wh_one_zero] at hW
  exact hW.symm

/-- `δ = 2i` for every profile of `B₁` around a point of the unit circle. -/
theorem dl_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ} (hs : circle s ∈ U) :
    (profileConstants h w).dl = 2 * Complex.I := by
  simp [profileConstants, w_B1 hprof hs]
  ring

/-- `h_F = 1` for every profile of `B₁` around a point of the unit circle. -/
theorem hF_const_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ}
    (hs : circle s ∈ U) : (profileConstants h w).hF = 1 := by
  simp [profileConstants, hF_B1 hprof hs]

/-- The components `t, c, d, a` of the bridge on the example: the frame quotient of `B₁` along the unit circle is
constant, and the frozen `D_t, D_c, D_d, D_a` vanish at it, at the constants of any profile of `B₁` around the
point `circle s`. -/
theorem bridge_tcda_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ}
    (hs : circle s ∈ U) {φ : ChartRing →ₐ[ℂ] ℂ}
    (hφ : IsChartPoint φ (frameQuotient (Bnu 1) circle inward (fun _ => ez) s)) :
    HasDerivAt (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.t)
        (φ (D (profileConstants h w) (coord Coord.t))) s ∧
      HasDerivAt (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.c)
        (φ (D (profileConstants h w) (coord Coord.c))) s ∧
      HasDerivAt (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.d)
        (φ (D (profileConstants h w) (coord Coord.d))) s ∧
      HasDerivAt (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.a)
        (φ (D (profileConstants h w) (coord Coord.a))) s := by
  obtain ⟨ht, hc, hd, ha, hu, hv, he⟩ := frameQuotient_B1 s
  have hdl := dl_B1 hprof hs
  have hhF := hF_const_B1 hprof hs
  have f12 : factors 12 = [11] := by decide +kernel
  have f26 : factors 26 = [1, 0] := by decide +kernel
  have f27 : factors 27 = [2, 0] := by decide +kernel
  have f28 : factors 28 = [3, 0] := by decide +kernel
  have f50 : factors 50 = [1, 1] := by decide +kernel
  have f51 : factors 51 = [2, 1] := by decide +kernel
  have f53 : factors 53 = [4, 1] := by decide +kernel
  have f75 : factors 75 = [2, 2] := by decide +kernel
  have f78 : factors 78 = [5, 2] := by decide +kernel
  have f100 : factors 100 = [3, 3] := by decide +kernel
  have f611 : factors 611 = [10, 0, 0] := by decide +kernel
  have f635 : factors 635 = [10, 1, 0] := by decide +kernel
  have f659 : factors 659 = [10, 2, 0] := by decide +kernel
  have vt : φ (D (profileConstants h w) (coord Coord.t)) = 0 := by
    rw [hφ.map_D_coord]
    simp [fieldTable, TermTable.numerator, Data.D_t, Data.D_t_terms0, f26, f27, f28, f611, symbols, ht, hc, hd,
      ha, hdl]
    ring
  have vc : φ (D (profileConstants h w) (coord Coord.c)) = 0 := by
    rw [hφ.map_D_coord]
    simp [fieldTable, TermTable.numerator, Data.D_c, Data.D_c_terms0, f50, f51, f53, f635, symbols, ht, hc, hd,
      hu, hdl]
    ring
  have vd : φ (D (profileConstants h w) (coord Coord.d)) = 0 := by
    rw [hφ.map_D_coord]
    simp [fieldTable, TermTable.numerator, Data.D_d, Data.D_d_terms0, f51, f75, f78, f659, symbols, ht, hc, hd,
      hv, hdl]
    ring
  have va : φ (D (profileConstants h w) (coord Coord.a)) = 0 := by
    rw [hφ.map_D_coord]
    simp [fieldTable, TermTable.numerator, Data.D_a, Data.D_a_terms0, f12, f100, f635, symbols, ht, hc, ha,
      hdl, hhF]
    linear_combination 2 * Complex.I_mul_I
  have ct : (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.t) = fun _ => 1 :=
    funext fun r => (frameQuotient_B1 r).1
  have cc : (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.c) = fun _ => -Complex.I / 2 :=
    funext fun r => (frameQuotient_B1 r).2.1
  have cd : (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.d) = fun _ => Complex.I / 2 :=
    funext fun r => (frameQuotient_B1 r).2.2.1
  have ca : (fun r => frameQuotient (Bnu 1) circle inward (fun _ => ez) r Coord.a) = fun _ => -Complex.I :=
    funext fun r => (frameQuotient_B1 r).2.2.2.1
  rw [vt, vc, vd, va, ct, cc, cd, ca]
  exact ⟨hasDerivAt_const s _, hasDerivAt_const s _, hasDerivAt_const s _, hasDerivAt_const s _⟩

end

end QS.AxisWitness
