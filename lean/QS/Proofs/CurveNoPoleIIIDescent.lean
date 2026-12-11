module

public import QS.Proofs.CurveNoPoleIIINormalize
import QS.Proofs.Places
import QS.Proofs.PlaceTwisted
import QS.Lib.LaurentRamification
import QS.Lib.PowerSeriesRamification
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Descent from q to p = qⁿ. The range of the ramification map is stable under
the curve derivative because Dp = -M/2 belongs to it. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open TStar LaurentSubstitution HahnSeries LaurentSeries
noncomputable section

structure IntegralChart (k : Constants ℂ) where
  φ : ChartRing →ₐ[ℂ] L
  V : L
  germ : IsGerm k φ V
  ht : φ (coord .t) = p^2
  integral : ∀ i < 3, 0 ≤ (inputsAt k φ i).orderTop
  unitX : ((inputsAt k φ 0).coeff 0) ≠ 0

namespace RamifiedChart
variable {k : Constants ℂ} (g : RamifiedChart k)

theorem speed : g.V * derivative ℂ (p^g.n) = -(ofPowerSeries ℤ ℂ (g.A 1))/2 := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let P := p^g.n
  have hn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  have e : g.V * derivative ℂ (P^2) = -(P^2*g.φ (ell k)) := by
    rw [← g.t_eq,← g.germ.2.1, ← map_mul,← map_neg]
    apply congrArg g.φ
    rw [ell]
    linear_combination -(D k (coord .t))*coord_t_mul_curv
  rw [← laurentDerivation_apply,Derivation.leibniz_pow] at e
  simp only [Nat.reduceSub,pow_one,nsmul_eq_mul,smul_eq_mul,laurentDerivation_apply] at e
  rw [g.scaled]
  apply mul_left_cancel₀ hn
  change P*(g.V*derivative ℂ P) = P*(-(P*g.φ (ell k))/2)
  linear_combination e/2

theorem descend (h : ∀ (i : Fin 3) d, ¬ g.n ∣ d → PowerSeries.coeff d (g.A i) = 0) :
    Nonempty (IntegralChart k) := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  choose A hA using fun i => PowerSeries.exists_subst_X_pow g.hn.ne' (g.A i) (h i)
  let T : L →ₐ[ℂ] L := {
    __ := ramify ℂ g.hn.ne'
    commutes' := fun c => by rw [constValue]; exact ramify_C _ _ }
  have Tp : T p = p^g.n := ramify_X g.hn.ne'
  let P := p^g.n
  have Pn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  have TP : P ∈ T.range := ⟨p,Tp⟩
  have liftA (i : Fin 3) : T (ofPowerSeries ℤ ℂ (A i)) = P*g.φ (coordinates k i) := by
    change ramify ℂ _ _ = _
    rw [ramify_integral,hA,g.scaled]
  let v := -(ofPowerSeries ℤ ℂ (A 1))/2
  have speedV : T v = g.V*derivative ℂ P := by
    dsimp only [v]
    rw [g.speed,map_div₀,map_neg,map_ofNat,liftA,g.scaled]
  have co (i : Fin 3) : g.φ (coordinates k i) ∈ T.range := by
    refine ⟨(ofPowerSeries ℤ ℂ (A i))/p,?_⟩
    change T (_/p) = _
    rw [map_div₀,liftA,Tp]
    change P*_ / P = _
    field_simp
  have hd {f : ChartRing} (hf : g.φ f ∈ T.range) : g.φ (D k f) ∈ T.range := by
    obtain ⟨y,hy⟩ := hf
    refine ⟨v*derivative ℂ y,?_⟩
    change T (v*derivative ℂ y) = _
    change T y = _ at hy
    rw [map_mul,speedV,g.germ.2.1,← hy]
    change _ = _*derivative ℂ (ramify ℂ _ y)
    rw [ramify_derivative]
    change g.V*derivative ℂ P*T (derivative ℂ y) = g.V*(T (derivative ℂ y)*derivative ℂ P)
    ring
  have hconst (z : ℂ) : g.φ (algebraMap ℂ ChartRing z) ∈ T.range := by
    rw [AlgHom.commutes]; exact T.range.algebraMap_mem z
  have inv {z : L} (h : z ∈ T.range) : z⁻¹ ∈ T.range := by
    obtain ⟨y,rfl⟩ := h; exact ⟨y⁻¹,map_inv₀ T y⟩
  have half {z : L} (h : z ∈ T.range) : z/2 ∈ T.range := by
    rw [div_eq_mul_inv]; exact T.range.mul_mem h (inv (T.range.natCast_mem 2))
  have t : g.φ (coord .t) ∈ T.range := g.t_eq ▸ T.range.pow_mem TP 2
  have a : g.φ (coord .a) ∈ T.range := by
    have he : g.φ (coord .a) = g.φ (xMean k) - g.φ (algebraMap ℂ ChartRing (k.dl/2))*g.φ (coord .t) := by
      rw [xMean,map_add,map_mul]; ring
    rw [he]; exact T.range.sub_mem (co 0) (T.range.mul_mem (hconst _) t)
  have cd : g.φ (coord .c) + g.φ (coord .d) ∈ T.range := by
    have he : g.φ (coord .c)+g.φ (coord .d) = g.φ (xMean k) - g.φ (ell k)/2 := by
      rw [xMean,ell_eq,map_add,map_add,map_mul,map_mul,map_mul,map_ofNat,map_sub,map_sub,
        g.φ.commutes,g.φ.commutes,constValue,constValue,map_div₀,map_ofNat]
      ring
    rw [he]; exact T.range.sub_mem (co 0) (half (co 1))
  have w : g.φ (coord .c)-g.φ (coord .d) ∈ T.range := (map_sub g.φ _ _) ▸ co 2
  have c : g.φ (coord .c) ∈ T.range := by
    convert half (T.range.add_mem cd w) using 1; ring
  have d : g.φ (coord .d) ∈ T.range := by
    convert half (T.range.sub_mem cd w) using 1; ring
  have sig : g.φ (sigma k) ∈ T.range := by
    simp only [sigma,map_add,map_mul,map_ofNat,map_sub]
    exact T.range.add_mem (T.range.mul_mem (hconst _) t) (T.range.mul_mem (T.range.natCast_mem 2) w)
  have cn := (Cert.isUnit_coord_c.map g.φ).ne_zero
  have dn := (Cert.isUnit_coord_d.map g.φ).ne_zero
  have u : g.φ (coord .u) ∈ T.range := by
    convert T.range.sub_mem (T.range.mul_mem (hd c) (inv c)) sig using 1
    rw [D_coord_c,map_mul,map_add]; field_simp; ring
  have y : g.φ (coord .v) ∈ T.range := by
    convert T.range.add_mem (T.range.mul_mem (hd d) (inv d)) sig using 1
    rw [D_coord_d,map_mul,map_sub]; field_simp; ring
  have eta : g.φ (coord .eta) ∈ T.range := by
    have he := congrArg g.φ (PlaceTwisted.proof k).2
    simp only [(D k).map_one_eq_zero,map_mul,map_ofNat,map_sub,jetR,jetS,map_add,mul_one,zero_add] at he
    convert half (T.range.sub_mem (T.range.add_mem (hd u) (T.range.mul_mem u u))
      (T.range.add_mem (hd y) (T.range.mul_mem y y))) using 1
    linear_combination he/2
  have hr (f : ChartRing) : g.φ f ∈ T.range := by
    obtain ⟨f,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
    induction f using MvPolynomial.induction_on with
    | C z => exact hconst z
    | add f j hf hj => simpa only [map_add] using T.range.add_mem hf hj
    | mul_X f j hf =>
      rw [map_mul,map_mul]; apply T.range.mul_mem hf
      rcases j with j|j
      · cases j <;> assumption
      · have hi (f z : ChartRing) (he : f*z = 1) (hf : g.φ f ∈ T.range) : g.φ z ∈ T.range := by
          have e : g.φ z = (g.φ f)⁻¹ := eq_inv_of_mul_eq_one_right (by rw [← map_mul,he,map_one])
          exact e ▸ inv hf
        fin_cases j
        · exact hi _ _ Cert.coord_t_mul_inv t
        · exact hi _ _ Cert.coord_c_mul_inv c
        · exact hi _ _ Cert.coord_d_mul_inv d
  let e := AlgEquiv.ofInjective T T.injective
  let φ := e.symm.toAlgHom.comp (g.φ.codRestrict T.range hr)
  have Tφ (f : ChartRing) : T (φ f) = g.φ f := congrArg Subtype.val (e.apply_symm_apply ⟨_,hr f⟩)
  have ht : φ (coord .t) = p^2 := T.injective (by change T _ = T _; rw [Tφ,g.t_eq,map_pow,Tp])
  have scale (i : Fin 3) : inputsAt k φ i.val = ofPowerSeries ℤ ℂ (A i) := by
    have he : inputsAt k φ i.val = p*φ (coordinates k i) := by fin_cases i <;> rfl
    apply T.injective; change T _ = T _; rw [he,map_mul,Tp,Tφ,liftA]
  have un : ((A 0).constantCoeff) ≠ 0 := by
    have he := congrArg PowerSeries.constantCoeff (hA 0)
    change MvPowerSeries.constantCoeff _ = _ at he
    rw [PowerSeries.constantCoeff_subst_of_constantCoeff_zero (show ((PowerSeries.X : PowerSeries ℂ)^g.n).constantCoeff=0 by simp [g.hn.ne'])] at he
    exact he ▸ g.unitX
  refine ⟨⟨φ,v,⟨?_,?_,?_,?_⟩,ht,?_,?_⟩⟩
  · intro f hf; apply T.injective; change T _ = T _; rw [Tφ,g.germ.1 f hf,map_zero]
  · intro f; apply T.injective
    change T _ = T _
    rw [Tφ,g.germ.2.1,← Tφ f,map_mul,speedV]
    change _*derivative ℂ (ramify ℂ _ _) = _
    rw [ramify_derivative]
    change g.V*(T (derivative ℂ (φ f))*derivative ℂ P) = g.V*derivative ℂ P*T (derivative ℂ (φ f))
    ring
  · intro hv
    have := T.map_zero ▸ congrArg T hv
    have htD : derivative ℂ P ≠ 0 := by
      dsimp [P]
      rw [← laurentDerivation_apply,Derivation.leibniz_pow,nsmul_eq_mul,smul_eq_mul,
        show laurentDerivation ℂ p = 1 by simp [p,laurentDerivation_apply,derivative_apply,hasseDeriv_single]]
      exact mul_ne_zero (Nat.cast_ne_zero.mpr g.hn.ne') (by simp [p_ne_zero])
    exact mul_ne_zero g.germ.2.2.1 htD (speedV ▸ this)
  · rw [ht,pow_two,orderTop_mul,show p.orderTop = (1:WithTop ℤ) from orderTop_single one_ne_zero]; decide
  · intro i hi
    rw [scale ⟨i,hi⟩]; exact RegularLead_nonneg ⟨_,rfl,rfl⟩
  · rw [show inputsAt k φ 0 = _ from scale 0]
    exact (show ((ofPowerSeries ℤ ℂ) (A 0)).coeff 0 = _ from (ofPowerSeries_apply_coeff (A 0) 0).trans (PowerSeries.coeff_zero_eq_constantCoeff_apply _)) ▸ un

end RamifiedChart
end
end QS.CurveNoPoleIIIProof
