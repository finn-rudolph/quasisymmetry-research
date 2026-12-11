module

public import QS.Proofs.TypeIIRamifiedChart
public import QS.Proofs.TypeIINormalizedField
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open HahnSeries LaurentSeries ChartWords

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

/-- Euler differentiation in the parameter τ^n. -/
noncomputable abbrev eulerN (n : ℕ) (P : PowerSeries K) : PowerSeries K :=
  PowerSeries.C (n : K)⁻¹ * (PowerSeries.X * PowerSeries.derivative P)

private theorem ramified_euler (n : ℕ) (hn : 0 < n) (B : LaurentSeries K) :
    let p := (par K)^n
    let W := B*derivative K p
    p*B = W*HahnSeries.C (n : K)⁻¹*par K := by
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K _).injective
  dsimp only
  have hd : derivative K (par K) = 1 := by simp [par,derivative_apply,hasseDeriv_single]
  rw [← laurentDerivation_apply,Derivation.leibniz_pow,smul_eq_mul,nsmul_eq_mul,
    laurentDerivation_apply,hd,mul_one,map_inv₀,map_natCast]
  have h : (n : LaurentSeries K) ≠ 0 := by exact_mod_cast hn.ne'
  conv_lhs => rw [← Nat.sub_add_cancel hn (m := 1),pow_succ]
  field_simp

theorem parameter_derivative (n : ℕ) (hn : 0 < n) (B : LaurentSeries K)
    (m : ℤ) (f : LaurentSeries K) :
    let p := (par K)^n
    let W := B*derivative K p
    p^(m+1)*B*derivative K f =
      W*(HahnSeries.C (n : K)⁻¹*(par K*derivative K (p^m*f)) - (m : LaurentSeries K)*(p^m*f)) := by
  let p := (par K)^n
  let W := B*derivative K p
  have hp : p ≠ 0 := pow_ne_zero n par_ne_zero
  have h := ramified_euler n hn B
  change p*B = W*C (n : K)⁻¹*par K at h
  dsimp only
  change p^(m+1)*B*derivative K f = _
  rw [mul_sub,← mul_assoc W,← mul_assoc (W*C (n : K)⁻¹),← h,laurentDerivative_mul]
  change _ = p*B*(p^m*derivative K f+f*derivative K (p^m)) - W*(_*(p^m*f))
  rw [← laurentDerivation_apply (p^m),Derivation.leibniz_zpow, zsmul_eq_mul,smul_eq_mul,
    laurentDerivation_apply,zpow_add₀ hp,zpow_one,show p^m = p*p^(m-1) from by
      calc
        p^m = p^((1 : ℤ)+(m-1)) := by congr 1 <;> omega
        _ = p*p^(m-1) := by rw [zpow_add₀ hp,zpow_one]]
  dsimp only [W]
  ring

/-- Normalized integral coordinates and all seven regular-singular equations
at τ^n. The input W is the speed of τ^n in the original vector field. -/
theorem ramified_system (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (B : LaurentSeries K) (hg : IsGerm k φ B) (n : ℕ) (hn : 0 < n)
    (ht : φ (coord .t) = (-1/4)*((par K)^n)^2)
    (hW : RegularLead (B*derivative K ((par K)^n)) 1)
    (hx : 0 ≤ (φ (xMean k)).orderTop) (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    ∃ (P : Fin 24 → PowerSeries K) (S : PowerSeries K),
      ofPowerSeries ℤ K S = B*derivative K ((par K)^n) ∧ S.constantCoeff = 1 ∧
      (∀ i, ofPowerSeries ℤ K (P i) = ((par K)^n)^weightOf i*StationaryRows.inputs k φ i) ∧
      (∀ i, (P i).constantCoeff = leading k i) ∧
      ∀ i : Fin 7,
        let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
        S*(eulerN n (P j)-(weightOf j : PowerSeries K)*P j) =
          scaled (words (fieldTable (coordOf i))) weightOf (fun _ => 0) (height i) 0
            (PowerSeries.X^n) 1 P := by
  let p := (par K)^n
  let W := B*derivative K p
  have hp : p ≠ 0 := pow_ne_zero n par_ne_zero
  have hpX : ofPowerSeries ℤ K (PowerSeries.X^n) = p := by rw [map_pow,ofPowerSeries_X]
  have Lp : RegularLead p 0 := ⟨_,hpX,by simp [zero_pow hn.ne']⟩
  have hE (g : LaurentSeries K) (a : K) (hg : RegularLead g a) : RegularLead (p*B*derivative K g) 0 := by
    have H := ramified_euler n hn B
    change p*B = W*C (n : K)⁻¹*par K at H
    rw [H,mul_assoc (W*C (n : K)⁻¹)]
    simpa only [mul_zero] using (hW.mul (regularLead_const (n : K)⁻¹)).mul hg.euler
  choose P hP h0 using parameter_leads k φ B p W hg hp Lp ht rfl hW hE hx hy
  obtain ⟨S,hS,hS0⟩ := hW
  refine ⟨P,S,hS,hS0,hP,h0,?_⟩
  intro i
  let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
  let x := StationaryRows.inputs k φ
  let L := LaurentSeries K
  let I : Algebra ℚ L := inferInstance
  let : CharZero L := charZero_of_injective_algebraMap (algebraMap K L).injective
  have algEq : (DivisionRing.toRatAlgebra : Algebra ℚ L) = I := Subsingleton.elim _ _
  have hj : height i = weightOf j + 1 := by fin_cases i <;> rfl
  have hjx : x j = φ (coord (coordOf i)) := by fin_cases i <;> rfl
  apply ofPowerSeries_injective (Γ := ℤ)
  rw [scaled_parameter_eq _ hpX hp _ _ (field_bounds i) _ _ hP]
  change ofPowerSeries ℤ K (S*(eulerN n (P j)-(weightOf j : PowerSeries K)*P j)) = _
  simp only [eulerN,map_mul,map_sub,map_intCast,ofPowerSeries_C,← derivative_ofPowerSeries,ofPowerSeries_X,hS,hP]
  change W*(C (n : K)⁻¹*(par K*derivative K (p^(weightOf j)*x j)) -
    (weightOf j : L)*(p^(weightOf j)*x j)) = _
  rw [← parameter_derivative n hn B (weightOf j) (x j)]
  have he := StationaryRows.field_at k φ (coordOf i)
  rw [algEq] at he
  rw [hjx,show val x (words (fieldTable (coordOf i))) = φ (D k (coord (coordOf i))) from he,hg.2.1,hj]
  ring

end QS.TStar.TypeIIJets
