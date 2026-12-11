module

public import QS.Proofs.TypeIIIntegralSupport
import QS.Lib.LaurentRamification
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open LaurentSubstitution HahnSeries LaurentSeries

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

/-- A ramified solution in the straightened curvature parameter descends to a
solution over K((p)). Both bounded residues are preserved by descent. -/
theorem descend_chart (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (B : LaurentSeries K) (hg : IsGerm k φ B) (n : ℕ) (hn : 0 < n)
    (ht : φ (coord .t) = (-1/4)*((par K)^n)^2)
    (hW : RegularLead (B*derivative K ((par K)^n)) 1) (a b : K)
    (hx : RegularLead (φ (xMean k)) a) (hy : RegularLead (φ (coord .c - coord .d)) b) :
    ∃ (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (W : LaurentSeries K),
      IsGerm k ψ W ∧ ψ (coord .t) = single (2 : ℤ) (-1/4) ∧
      RegularLead W 1 ∧ RegularLead (ψ (xMean k)) a ∧ RegularLead (ψ (coord .c - coord .d)) b := by
  let p := (par K)^n
  have hp : p ≠ 0 := pow_ne_zero n par_ne_zero
  obtain ⟨P,S,hS,hS0,hP,h0,hfield⟩ := ramified_system k φ B hg n hn ht hW
    (RegularLead_nonneg hx) (RegularLead_nonneg hy)
  obtain ⟨hc,hi,hj⟩ := normalized_relations k φ p hp ht P hP
  have h := integral_support k n hn P S hS0 h0 hc hi hj hfield
  choose Q hQ using fun i => PowerSeries.exists_subst_X_pow hn.ne' (P i) (fun d hd => (h d hd).1 i)
  obtain ⟨V,hV⟩ := PowerSeries.exists_subst_X_pow hn.ne' S (fun d hd => (h d hd).2)
  let T : LaurentSeries K →ₐ[ℂ] LaurentSeries K := {
    __ := ramify K hn.ne'
    commutes' := fun r => by
      rw [HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C]
      exact ramify_C hn.ne' _ }
  have Tvar : T (par K) = p := ramify_X hn.ne'
  have hW' : T (ofPowerSeries ℤ K V) = B*derivative K p := by
    change ramify K _ _ = _
    rw [ramify_integral,hV,hS]
  have letter (i : Fin 24) : StationaryRows.inputs k φ i ∈ T.range := by
    refine ⟨(par K)^(-weightOf i)*ofPowerSeries ℤ K (Q i),?_⟩
    change T (_*_) = _
    rw [map_mul,map_zpow₀,Tvar,show T (ofPowerSeries ℤ K (Q i)) = ofPowerSeries ℤ K (P i) by
      change ramify K _ _ = _; rw [ramify_integral,hQ],hP]
    rw [zpow_neg,inv_mul_cancel_left₀ (zpow_ne_zero _ hp)]
  have hr (f : ChartRing) : φ f ∈ T.range := by
    obtain ⟨A,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
    induction A using MvPolynomial.induction_on with
    | C a =>
      change φ (algebraMap ℂ ChartRing a) ∈ T.range
      rw [AlgHom.commutes]
      exact T.range.algebraMap_mem a
    | add u v hu hv => simpa only [map_add] using T.range.add_mem hu hv
    | mul_X u j hu =>
      rw [map_mul,map_mul]
      apply T.range.mul_mem hu
      rcases j with i | i
      · cases i <;> first | exact letter 0 | exact letter 1 | exact letter 2 | exact letter 3
                          | exact letter 4 | exact letter 5 | exact letter 6
      · fin_cases i <;> first | exact letter 7 | exact letter 8 | exact letter 9
  let e := AlgEquiv.ofInjective T T.injective
  let ψ := e.symm.toAlgHom.comp (φ.codRestrict T.range hr)
  have Tψ (f : ChartRing) : T (ψ f) = φ f := congrArg Subtype.val (e.apply_symm_apply ⟨φ f,hr f⟩)
  let W := ofPowerSeries ℤ K V
  have LW : RegularLead W 1 := ramify_reflect_regular hn.ne' (hW' ▸ hW)
  have ht' : ψ (coord .t) = single (2 : ℤ) (-1/4) := by
    apply T.injective
    change T _ = T _
    rw [Tψ,ht,show (single (2 : ℤ) (-1/4) : LaurentSeries K) = (-1/4)*(par K)^2 from t_canonical rfl,
      map_mul,map_div₀,map_neg,map_one,map_ofNat,map_pow,Tvar]
  refine ⟨ψ,W,⟨?_,?_,?_,?_⟩,ht',LW,
    ramify_reflect_regular hn.ne' ((Tψ _) ▸ hx),ramify_reflect_regular hn.ne' ((Tψ _) ▸ hy)⟩
  · intro f hf
    apply T.injective
    change T _ = T _
    rw [Tψ,hg.1 f hf,map_zero]
  · intro f
    apply T.injective
    change T _ = T _
    rw [Tψ,hg.2.1,← Tψ f,map_mul,hW']
    have eq := ramify_derivative hn.ne' (ψ f)
    change derivative K (T (ψ f)) = T (derivative K (ψ f))*derivative K p at eq
    rw [eq]; ring
  · intro hz
    have he := LW.coeff_eq
    simp [hz] at he
  · rw [ht',orderTop_single (by norm_num)]
    exact WithTop.coe_pos.mpr (by decide)

end QS.TStar.TypeIIJets
