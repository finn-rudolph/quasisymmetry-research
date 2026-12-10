module

public import QS.Lib.CurveResidue
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.FieldTheory.AlgebraicClosure

/-! Logarithmic derivatives and tests for a variable residue at a complex place. -/

public section
namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}

/-- An integral derivation tangent to the closed point preserves every valuation cutoff.
In particular all logarithmic derivatives are integral. -/
theorem regular_log_derivative (hp : IsPlace ν) (δ : Derivation ℂ F F)
    (hr : IsDRegular ν δ) (f : F) : 0 ≤ ν (δ f / f) := by
  by_cases hf : f = 0
  · simp [hf]
  obtain ⟨z,hz⟩ := hp.normalized
  have hh := (isDRegular_iff_hasShift_zero hz δ).mp hr f
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hf)
  simp only [WithTop.coe_zero,add_zero,← hn] at hh
  rw [div_eq_mul_inv,ν.map_mul,ν.map_inv,← hn]
  simpa using add_le_add_left hh (-((n : ℤ) : WithTop ℤ))

theorem place_const_nonneg (hp : IsPlace ν) (c : ℂ) : 0 ≤ ν (algebraMap ℂ F c) := by
  by_cases hc : c = 0
  · simp [hc]
  · exact (hp.trivial_on_const c hc).ge

/-- A bounded element at a complex place either has a complex residue or its singleton
residue family is algebraically independent. -/
theorem exists_const_residue_of_not_indep (hp : IsPlace ν) {x : F} (hx : 0 ≤ ν x)
    (hn : ¬ ResidueIndep ν ![x]) : ∃ c : ℂ, 0 < ν (x - algebraMap ℂ F c) := by
  let u : valRing ν := ⟨x,(mem_valRing _ _).mpr hx⟩
  let i := (resMap ν).comp (placeConstants hp)
  let := i.toAlgebra
  have ha : IsAlgebraic ℂ (resMap ν u) := by
    by_contra h
    apply hn
    have hg := (residueIndep_iff hp (fun _ : Fin 1 => u)).mpr
      ((algebraicIndependent_unique_type_iff (ι := Fin 1)).mpr h)
    convert hg using 1
    ext j
    exact Fin.cases rfl (fun q => q.elim0) j
  have hm : resMap ν u ∈ algebraicClosure ℂ (ResField ν) := mem_algebraicClosure_iff.mpr ha
  rw [IntermediateField.eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ (ResField ν))] at hm
  obtain ⟨c,hc⟩ := IntermediateField.mem_bot.mp hm
  refine ⟨c,(resMap_eq_zero_iff (u - placeConstants hp c)).mp ?_⟩
  rw [map_sub,sub_eq_zero]
  exact hc.symm

theorem ResidueIndep.singleton_val {x : F} (hx : ResidueIndep ν ![x]) : ν x = 0 := by
  simpa using hx.2 (MvPolynomial.X (0 : Fin 1)) (MvPolynomial.X_ne_zero _)

/-- The singleton test in the ordinary polynomial ring. -/
theorem ResidueIndep.val_aeval {x : F} (hx : ResidueIndep ν ![x]) (P : Polynomial ℂ)
    (hP : P ≠ 0) : ν (Polynomial.aeval x P) = 0 := by
  let Y : MvPolynomial (Fin 1) ℂ := MvPolynomial.X 0
  have he {A : Type} [CommRing A] [Algebra ℂ A] (a : A) :
      MvPolynomial.aeval ![a] (Polynomial.aeval Y P) = Polynomial.aeval a P := by
    rw [← Polynomial.aeval_algHom_apply]
    simp [Y]
  have hQ : Polynomial.aeval Y P ≠ 0 := by
    intro h
    have h' := he (Polynomial.X : Polynomial ℂ)
    rw [h,map_zero,Polynomial.aeval_X_left_apply] at h'
    exact hP h'.symm
  rw [← he x]
  exact hx.2 _ hQ

theorem val_natCast_at_place (hp : IsPlace ν) (n : ℕ) (hn : n ≠ 0) : ν (n : F) = 0 := by
  simpa only [map_natCast] using hp.trivial_on_const (n : ℂ) (Nat.cast_ne_zero.mpr hn)

theorem val_div_nonneg_of_le {y t : F} (ht : t ≠ 0) (hy : ν t ≤ ν y) : 0 ≤ ν (y/t) := by
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr ht)
  rw [div_eq_mul_inv,ν.map_mul,ν.map_inv,←hn]
  rw [← hn] at hy
  simpa using add_le_add_left hy (-((n : ℤ) : WithTop ℤ))

/-- Transcendence of the image in the residue field for the scalar structure induced
by the place. -/
theorem ResidueIndep.transcendental_residue (hp : IsPlace ν) (x : valRing ν)
    (hx : ResidueIndep ν ![(x : F)]) :
    let := ((resMap ν).comp (placeConstants hp)).toAlgebra
    Transcendental ℂ (resMap ν x) := by
  let := ((resMap ν).comp (placeConstants hp)).toAlgebra
  apply (algebraicIndependent_unique_type_iff (ι := Fin 1) (x := fun _ => resMap ν x)).mp
  apply (residueIndep_iff hp (fun _ : Fin 1 => x)).mp
  convert hx using 1
  ext i
  exact Fin.cases rfl (fun j => j.elim0) i

end QS.TStar
