module

public import QS.Proofs.CurveNoPoleINormalize
public import QS.Lib.LaurentRamification
import QS.Proofs.PlaceTwisted
import QS.Proofs.Places
import QS.Lib.PowerSeriesRamification
import QS.Lib.LaurentParameter
import QS.Proofs.GermCellOrbit
import QS.Lib.CertCurveReciprocal
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Descend a type-I germ through a finite ramification once x, ℓ and the
scaled spin have the required support. The velocity coordinates then descend
by the field equations. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries LaurentSeries LaurentSubstitution
noncomputable section

def ram {m : ℕ} (hm : 0 < m) : Series →ₐ[ℂ] Series := {
  __ := ramify ℂ hm.ne'
  commutes' := fun r => by
    rw [HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C]
    exact ramify_C hm.ne' _ }

theorem ram_parameter {m : ℕ} (hm : 0 < m) : ram hm parameter = parameter^m := ramify_X hm.ne'

theorem ram_coeff {m : ℕ} (hm : 0 < m) (f : Series) (j : ℤ) :
    (ram hm f).coeff ((m:ℤ)*j) = f.coeff j := ramify_coeff hm.ne' f j

private theorem deriv_parameter_pow (n : ℕ) :
    derivative ℂ (parameter^n) = (n : Series) * parameter^(n-1) := by
  change laurentDerivation ℂ _ = _
  rw [Derivation.leibniz_pow,nsmul_eq_mul,smul_eq_mul,laurentDerivation_apply,
    show derivative ℂ parameter = 1 from Place.curve_parameter_derivative,mul_one]

/-- Derivatives and the three bounded coordinates suffice to descend the whole
chart map. Inverses exist in the image of the lower Laurent field. -/
theorem descend_map {m : ℕ} (hm : 0 < m) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series)
    (B B' : Series) (hg : IsGerm k φ B)
    (hb : ram hm B' = B*derivative ℂ (parameter^m))
    (ht : φ (coord .t) ∈ (ram hm).range) (hx : φ (xMean k) ∈ (ram hm).range)
    (hl : φ (ell k) ∈ (ram hm).range) (hw : φ (coord .c - coord .d) ∈ (ram hm).range) :
    ∃ ψ : ChartRing →ₐ[ℂ] Series, (∀ f, ram hm (ψ f) = φ f) ∧
      ∀ f, ψ (D k f) = B' * derivative ℂ (ψ f) := by
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  let T := ram hm
  let R := T.range
  have flow (f : Series) : T (B'*derivative ℂ f) = B * derivative ℂ (T f) := by
    rw [map_mul,show T B' = _ from hb,show derivative ℂ (T f) = T (derivative ℂ f)*derivative ℂ (parameter^m) from ramify_derivative hm.ne' f]
    ring
  have Dmem (z : ChartRing) (hz : φ z ∈ R) : φ (D k z) ∈ R := by
    obtain ⟨f,hf⟩ := hz
    change T f = φ z at hf
    refine ⟨B'*derivative ℂ f,?_⟩
    change T (B'*derivative ℂ f) = _
    rw [flow,hf,hg.2.1]
  have inv (y : Series) (hy : y ∈ R) : y⁻¹ ∈ R := by
    obtain ⟨f,rfl⟩ := hy
    exact ⟨f⁻¹,map_inv₀ T f⟩
  have rat (n : ℕ) : (n : Series) ∈ R := R.natCast_mem n
  have div (x y : Series) (hx : x ∈ R) (hy : y ∈ R) : x/y ∈ R := by
    rw [div_eq_mul_inv]; exact R.mul_mem hx (inv _ hy)
  have kc (a : ℂ) : φ (algebraMap ℂ ChartRing a) ∈ R := by rw [AlgHom.commutes]; exact R.algebraMap_mem a
  have ha : φ (coord .a) ∈ R := by
    rw [show φ (coord .a) = φ (xMean k) - φ (algebraMap ℂ ChartRing (k.dl/2)) * φ (coord .t) by
      rw [xMean,map_add,map_mul,add_sub_cancel_right]]
    exact R.sub_mem hx (R.mul_mem (kc _) ht)
  let hs := GermCell.ofChart_solves k φ hg.2.1 hg.2.2.2
  have sum := hs.sum_cd
  change φ (coord .c) + φ (coord .d) = φ (xMean k) - φ (ell k)/2 at sum
  have hsum : φ (coord .c)+φ (coord .d) ∈ R := sum ▸ R.sub_mem hx (div _ _ hl (rat 2))
  rw [map_sub] at hw
  have hc : φ (coord .c) ∈ R := by
    convert div _ _ (R.add_mem hsum hw) (rat 2) using 1
    ring
  have hd : φ (coord .d) ∈ R := by
    convert div _ _ (R.sub_mem hsum hw) (rat 2) using 1
    ring
  have hsig : φ (sigma k) ∈ R := by
    simp only [sigma,map_add,map_mul,map_sub,map_ofNat]
    exact R.add_mem (R.mul_mem (kc _) ht) (R.mul_mem (rat 2) hw)
  have hu : φ (coord .u) ∈ R := by
    have he := congrArg φ (D_coord_c k)
    rw [map_mul,map_add] at he
    convert R.sub_mem (div _ _ (Dmem _ hc) hc) hsig using 1
    rw [he,mul_div_cancel_left₀ _ (isUnit_coord_c.map φ).ne_zero,add_sub_cancel_right]
  have hv : φ (coord .v) ∈ R := by
    have he := congrArg φ (D_coord_d k)
    rw [map_mul,map_sub] at he
    convert R.add_mem (div _ _ (Dmem _ hd) hd) hsig using 1
    rw [he,mul_div_cancel_left₀ _ (isUnit_coord_d.map φ).ne_zero,sub_add_cancel]
  have he : φ (coord .eta) ∈ R := by
    have H := congrArg φ (PlaceTwisted.proof k).2
    change φ (2*coord .eta) = φ (D k (jetR k 1) + coord .u * jetR k 1 -
      (D k (jetS k 1) + coord .v * jetS k 1)) at H
    simp only [jetR_one,jetS_one,map_sub,map_mul,map_add,map_ofNat] at H
    convert div _ _ (R.sub_mem (R.add_mem (Dmem _ hu) (R.mul_mem hu hu))
      (R.add_mem (Dmem _ hv) (R.mul_mem hv hv))) (rat 2) using 1
    linear_combination H/2
  have cMem (i : Coord) : φ (coord i) ∈ R := by cases i <;> assumption
  have hi (i : Fin 3) : φ (proj (xi i)) ∈ R := by
    rw [show φ (proj (xi i)) = (φ (coord (position i)))⁻¹ from
      eq_inv_of_mul_eq_one_right (by rw [← map_mul,coord_mul_inv,map_one])]
    exact inv _ (cMem _)
  have hr (z : ChartRing) : φ z ∈ R := by
    obtain ⟨A,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations z
    induction A using MvPolynomial.induction_on with
    | C c => exact kc c
    | add p q hp hq => simpa only [map_add] using R.add_mem hp hq
    | mul_X p j hp =>
      rw [map_mul,map_mul]
      exact R.mul_mem hp (by cases j with | inl i => exact cMem i | inr i => exact hi i)
  let e := AlgEquiv.ofInjective T T.injective
  let ψ := e.symm.toAlgHom.comp (φ.codRestrict R hr)
  have hψ (f : ChartRing) : T (ψ f) = φ f := congrArg Subtype.val (e.apply_symm_apply ⟨φ f,hr f⟩)
  refine ⟨ψ,hψ,fun f => T.injective ?_⟩
  change T (ψ (D k f)) = T (B' * derivative ℂ (ψ f))
  rw [hψ,flow,hψ,hg.2.1]

def expanded (ch : FiniteChart) (m : ℕ) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series) :
    Fin 3 → Series :=
  ![φ (xMean k),φ (ell k),parameter^(m*ch.spinPower)*φ (coord .c - coord .d)]

theorem descend {ch : FiniteChart} {m : ℕ} (hm : 0 < m) (k : Constants ℂ)
    (φ : ChartRing →ₐ[ℂ] Series) (B : Series) (hg : IsGerm k φ B) (hδ : k.dl ≠ 0)
    (ht : φ (coord .t) = parameter^(m*ch.degree)) (P : Fin 3 → Series)
    (hP : ∀ i, ram hm (P i) = expanded ch m k φ i) (hI : ch.Initial P)
    (hW : match ch with
      | .wallFourThirds => (P 2).coeff 0 ≠ 0
      | .wallTwo => (P 2).coeff 0 ≠ 0 ∧ (P 2).coeff 0 ^ 2 ≠ 1
      | _ => True) :
    ∃ ψ B', Canonical ch k ψ B' := by
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  let T := ram hm
  have hvar : T parameter = parameter^m := ram_parameter hm
  have hdeg : 0 < ch.degree := by cases ch <;> decide
  have hm' : (m : Series) ≠ 0 := by exact_mod_cast hm.ne'
  have hd' : (ch.degree : Series) ≠ 0 := by exact_mod_cast hdeg.ne'
  have tp : T (parameter^ch.degree) = φ (coord .t) := by rw [map_pow,hvar,← pow_mul,ht]
  have xp : T (P 0) = φ (xMean k) := hP 0
  have lp : T (P 1) = φ (ell k) := hP 1
  have wp : T (P 2) = parameter^(m*ch.spinPower)*φ (coord .c - coord .d) := hP 2
  have wdiv : T (P 2/parameter^ch.spinPower) = φ (coord .c - coord .d) := by
    rw [map_div₀,map_pow,hvar,← pow_mul,wp,mul_div_cancel_left₀ _ (pow_ne_zero _ parameter_ne)]
  let B' := -P 1 * parameter/(ch.degree : Series)
  have speed := time_parameter k φ B hg (Nat.mul_pos hm hdeg) ht
  have hpred : parameter^m = parameter*parameter^(m-1) := by
    conv_lhs => rw [← Nat.succ_pred_eq_of_pos hm]
    rw [pow_succ',Nat.pred_eq_sub_one]
  have hb : T B' = B*derivative ℂ (parameter^m) := by
    rw [deriv_parameter_pow]
    simp only [B',map_div₀,map_mul,map_neg,map_natCast,lp,hvar,speed,Nat.cast_mul,hpred]
    field_simp
  obtain ⟨ψ,hψ,hd⟩ := descend_map hm k φ B B' hg hb ⟨_,tp⟩ ⟨_,xp⟩ ⟨_,lp⟩ ⟨_,wdiv⟩
  have ht' : ψ (coord .t) = parameter^ch.degree := T.injective ((hψ _).trans tp.symm)
  have H : coefficients ch k ψ = P := by
    funext i
    apply T.injective
    fin_cases i
    · exact (hψ (xMean k)).trans xp.symm
    · exact (hψ (ell k)).trans lp.symm
    · change T (parameter^ch.spinPower*ψ (coord .c - coord .d)) = T (P 2)
      rw [map_mul,map_pow,hvar,← pow_mul,show T (ψ _) = _ from hψ _,wp]
  have hBu : B' ≠ 0 := by
    intro hz
    rw [hz,map_zero,deriv_parameter_pow] at hb
    exact (mul_ne_zero hg.2.2.1 (mul_ne_zero hm' (pow_ne_zero _ parameter_ne))) hb.symm
  refine ⟨ψ,B',⟨⟨fun f hf => T.injective ?_,hd,hBu,?_⟩,ht',H ▸ hI,hδ,?_⟩⟩
  · change T (ψ _) = T 0
    rw [map_zero,show T (ψ f) = _ from hψ _,hg.1 f hf]
  · rw [ht',parameter_power_order]
    exact WithTop.coe_pos.mpr (by exact_mod_cast hdeg)
  · cases ch <;> first | trivial | simpa only [H] using hW

/-- Coefficient support on the m-lattice is exactly the existence of a Laurent
series downstairs, for any integral series. -/
theorem exists_unramified {m : ℕ} (hm : 0 < m) (f : Series) (hf : 0 ≤ f.orderTop)
    (hs : ∀ j : ℕ, ¬m ∣ j → f.coeff (j : ℤ) = 0) : ∃ g, ram hm g = f := by
  obtain ⟨P,hP,_⟩ := regularLead_of_order f hf
  obtain ⟨Q,hQ⟩ := PowerSeries.exists_subst_X_pow hm.ne' P (fun j hj => by
    exact (ofPowerSeries_apply_coeff (Γ := ℤ) P j).symm.trans (hP ▸ hs j hj))
  exact ⟨ofPowerSeries ℤ ℂ Q, by change ramify ℂ hm.ne' _ = _; rw [ramify_integral,hQ,hP]⟩

end
end QS.CurveNoPoleIProof
