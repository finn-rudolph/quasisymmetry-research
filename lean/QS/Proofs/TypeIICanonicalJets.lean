module

public import QS.Proofs.TypeIINormalizedField
public import QS.Proofs.TypeIIJetTransfer
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open ChartWords ChartCalc ChartCalc.QuadraticJet HahnSeries LaurentSeries
open PowerSeries (coeff)

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

noncomputable def assignment (k : Constants ℂ) (S : PowerSeries K) (P : Fin 24 → PowerSeries K) (n : ℕ) : K :=
  if h : n < 14 then
    ![coeff 1 (P 1),coeff 2 (P 1),coeff 1 (P 2),coeff 2 (P 2),coeff 1 (P 3),coeff 2 (P 3),
      coeff 1 (P 4),coeff 2 (P 4),coeff 1 (P 5),coeff 2 (P 5),coeff 1 (P 6),coeff 2 (P 6),coeff 1 S,coeff 2 S] ⟨n,h⟩
  else (leading k : Fin 24 → K) ⟨(n-4)%24,Nat.mod_lt _ (by decide)⟩

private theorem inv_models (x : ℕ → K) (P Q : PowerSeries K) (i : ℕ)
    (h₁ : x i = coeff 1 P) (h₂ : x (i+1) = coeff 2 P)
    (hp : coeff 0 P = 1/2) (hq : coeff 0 Q = 2) (hm : P*Q=1) :
    Models x (reciprocalJet i) Q := by
  have eq (j : ℕ) := congrArg (PowerSeries.coeff j) hm
  have a := eq 1
  have b := eq 2
  simp only [PowerSeries.coeff_mul,Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
    PowerSeries.coeff_one] at a b
  norm_num [Finset.sum_range_succ,hp,hq,-PowerSeries.coeff_zero_eq_constantCoeff] at a b
  simp only [Models,reciprocalJet,Expr.value,times_value,plus_value,h₁,h₂]
  push_cast
  refine ⟨hq.symm,?_,?_⟩
  · linear_combination -2*a
  · linear_combination -2*b + 4*coeff 1 P*a

theorem canonical_models (k : Constants ℂ) (P : Fin 24 → PowerSeries K) (S : PowerSeries K)
    (h0 : ∀ i, PowerSeries.constantCoeff (P i) = leading k i)
    (hconst : ∀ i : Fin 24, i = 0 ∨ i = 7 ∨ 10 ≤ i.val → P i = PowerSeries.C (leading k i))
    (hci : P 1 * P 8 = 1) (hdi : P 2 * P 9 = 1) :
    ∀ i, Models (assignment k S P) (alphabet i) (P i) := by
  let x := assignment k S P
  have p0 (i : Fin 24) := (PowerSeries.coeff_zero_eq_constantCoeff_apply _).trans (h0 i)
  have ci := inv_models x (P 1) (P 8) 0 rfl rfl (by exact p0 1) (by exact p0 8) hci
  have di := inv_models x (P 2) (P 9) 2 rfl rfl (by exact p0 2) (by exact p0 9) hdi
  intro i
  by_cases hi : i = 0 ∨ i = 7 ∨ 10 ≤ i.val
  · rw [hconst i hi]
    fin_cases i <;> first
      | (apply models_constant)
      | (norm_num [alphabet,Models,Jet.constant,Expr.value,assignment,leading,symbols,PowerSeries.coeff_C] at *)
  · fin_cases i <;> first
      | exact ci
      | exact di
      | (norm_num [Models,alphabet,regularJet,Expr.value,assignment,
          PowerSeries.coeff_zero_eq_constantCoeff_apply,h0,leading,symbols] at *)

theorem canonical_row (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (W : LaurentSeries K) (hg : IsGerm k φ W) (ht : φ (coord .t) = single (2 : ℤ) (-1/4))
    (hw : 0 ≤ W.orderTop) (hw0 : W.coeff 0 = 1) (hx : 0 ≤ (φ (xMean k)).orderTop)
    (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    (φ (TStar.row k 1)).coeff (-4) = -60*W.coeff 1 ∧
    (W.coeff 1 = 0 → -(φ (TStar.row k 1)).coeff (-3)/12 =
      2*(φ (xMean k)).coeff 0 ^ 2 - algebraMap ℂ K k.hF) := by
  let p := par K
  have pn : p ≠ 0 := par_ne_zero
  let x := StationaryRows.inputs k φ
  let L := LaurentSeries K
  let ι := ofPowerSeries ℤ K
  let I : Algebra ℚ L := inferInstance
  let : CharZero L := charZero_of_injective_algebraMap (algebraMap K L).injective
  have algEq : (DivisionRing.toRatAlgebra : Algebra ℚ L) = I := Subsingleton.elim _ _
  choose P hp h0 using normalized_leads k φ W hg ht hw hw0 hx hy
  change ∀ i, ι (P i) = p^weightOf i*x i at hp
  obtain ⟨S,hs,hs0⟩ := regularLead_of_order W hw
  let X := assignment k S P
  have speedM : Models X speed S := by
    refine ⟨?_,rfl,rfl⟩
    simpa [speed,Expr.value,PowerSeries.coeff_zero_eq_constantCoeff_apply,hw0] using hs0.symm
  have invs (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
    apply Eq.symm; apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have ht0 : p^(-2 : ℤ)*φ (coord .t) = -1/4 := by
    rw [t_canonical ht,zpow_neg]; push_cast; field_simp <;> rfl
  have ht7 : p^(2 : ℤ)*φ (proj (xi 0)) = -4 := by
    rw [invs]; change _ * (φ (coord .t))⁻¹ = _
    rw [t_canonical ht]; push_cast; field_simp <;> rfl
  have eq0 (i : Fin 24) (hi : i = 0 ∨ i = 7 ∨ 10 ≤ i.val) : P i = PowerSeries.C (leading k i) := by
    apply ofPowerSeries_injective (Γ := ℤ)
    rw [hp,ofPowerSeries_C]
    rcases hi with rfl | rfl | hi
    · change p^(-2 : ℤ)*φ (coord .t) = HahnSeries.C (-1/4 : K)
      rw [ht0,map_div₀,map_neg,map_one,map_ofNat]
    · change p^(2 : ℤ)*φ (proj (xi 0)) = HahnSeries.C (-4 : K)
      rw [ht7,map_neg,map_ofNat]
    · fin_cases i <;> norm_num at hi <;>
        simp [x,StationaryRows.inputs,Cert.chartSymbols,symbols,weightOf,leading,
          HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C]
  have mulInv (i j : Fin 24) (he : weightOf i + weightOf j = 0) (hh : x i*x j=1) :
      P i * P j = 1 := by
    apply ofPowerSeries_injective (Γ := ℤ)
    rw [map_mul,map_one,hp,hp,mul_mul_mul_comm,← zpow_add₀ pn,he,hh,zpow_zero,mul_one]
  have hci : P 1*P 8 = 1 := mulInv 1 8 rfl (by change φ (coord .c)*φ (proj (xi 1))=1; rw [← map_mul,Cert.coord_c_mul_inv,map_one])
  have hdi : P 2*P 9 = 1 := mulInv 2 9 rfl (by change φ (coord .d)*φ (proj (xi 2))=1; rw [← map_mul,Cert.coord_d_mul_inv,map_one])
  have hm := canonical_models k P S h0 eq0 hci hdi
  have hfield (i : Fin 6) :
      derivN S (weightOf ⟨i,i.isLt.trans (by decide)⟩) (P ⟨i,i.isLt.trans (by decide)⟩) =
        normRow (words (fieldTable (coordOf i))) (height i) P := by
    let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
    have hj : height i = weightOf j + 1 := by fin_cases i <;> rfl
    have hjx : x j = φ (coord (coordOf i)) := by fin_cases i <;> rfl
    have hb := field_bounds (⟨i,i.isLt.trans (by decide)⟩ : Fin 7)
    apply ofPowerSeries_injective (Γ := ℤ)
    rw [normalized_eq _ _ hb _ _ hp]
    change ι (derivN S (weightOf j) (P j)) = _
    rw [derivN,map_mul,map_sub,map_mul,map_mul,map_intCast,hp,← derivative_ofPowerSeries,
      show ι PowerSeries.X = p from PowerSeries.coe_X,hs,hp,← zpow_scaled_derivative rfl,hj]
    have f := StationaryRows.field_at k φ (coordOf i)
    rw [algEq] at f
    rw [hjx,show val x (words (fieldTable (coordOf i))) = φ (D k (coord (coordOf i))) from
      f,hg.2.1]; ring
  obtain ⟨E,F⟩ := transfer hm speedM hfield
  have roweq := normalized_eq _ _ row_bounds _ _ hp
  have f := StationaryRows.words_at k φ Data.R1_W12
  rw [algEq] at f
  rw [show val x row = φ (TStar.row k 1) from f] at roweq
  have readCoeff (i : ℕ) : coeff i (normRow row 5 P) = (φ (TStar.row k 1)).coeff ((i : ℤ)-5) := by
    rw [← ofPowerSeries_apply_coeff (Γ := ℤ), roweq, ← RatFunc.single_zpow, coeff_single_mul,one_mul]
  have w1 : X 12 = W.coeff 1 := by change coeff 1 S = _; rw [← hs]; exact (ofPowerSeries_apply_coeff S 1).symm
  have a1 : X 4 = (φ (xMean k)).coeff 0 := by
    change coeff 1 (P 3) = _
    rw [← ofPowerSeries_apply_coeff (Γ := ℤ),hp]
    change ((par K)^(1 : ℤ)*φ (coord .a)).coeff 1 = _
    rw [zpow_one,par,coeff_single_mul,sub_self,one_mul,xMean,map_add,map_mul,AlgHom.commutes,
      ht,coeff_add,HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C,C_apply,
      single_mul_single,zero_add,coeff_single_of_ne (by decide : (0 : ℤ) ≠ 2),add_zero]
  change coeff 1 (normRow row 5 P) = -60*X 12 at E
  rw [readCoeff,w1] at E
  refine ⟨E,fun h => ?_⟩
  have e := F (w1.trans h)
  change -coeff 2 (normRow row 5 P)/12 = 2*(X 4)^2-X 15 at e
  rw [readCoeff,a1] at e
  exact e

end QS.TStar.TypeIIJets
