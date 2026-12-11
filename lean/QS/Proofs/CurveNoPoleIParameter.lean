module

public import QS.Proofs.CurveNoPoleIGerm
import QS.Lib.LaurentPrimitive
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! Straightening the curvature variable while preserving every order and
every bounded constant coefficient. -/

public section
namespace QS.CurveNoPoleIProof
open TStar HahnSeries LaurentSeries LaurentSubstitution

private theorem order_pow {f : Series} (hf : f ≠ 0) (n : ℕ) :
    (f^n).order = (n : ℤ)*f.order := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, order_mul (pow_ne_zero _ hf) hf,ih,Nat.cast_succ,add_mul,one_mul]

private theorem order_inv {f : Series} (hf : f ≠ 0) : f⁻¹.order = -f.order := by
  have H := order_mul (inv_ne_zero hf) hf
  rw [inv_mul_cancel₀ hf,order_one] at H
  omega

private theorem order_zpow {f : Series} (hf : f ≠ 0) (n : ℤ) : (f^n).order = n*f.order := by
  cases n with
  | ofNat n => simpa only [Int.ofNat_eq_natCast,zpow_natCast] using order_pow hf n
  | negSucc n =>
    rw [zpow_negSucc, order_inv (pow_ne_zero _ hf), order_pow hf]
    rw [Int.negSucc_eq]
    push_cast
    ring

theorem parameter_order : parameter.order = 1 := order_single (by simp)

private theorem order_preserved (L : Series →+* Series) (q : Series)
    (hq : q.order = 1) (hn : q ≠ 0) (hL : L q = parameter)
    (hl : ∀ f a, RegularLead f a → RegularLead (L f) a) (f : Series) :
    (L f).orderTop = f.orderTop := by
  by_cases hf : f = 0
  · simp [hf]
  have hf' := (map_ne_zero L).mpr hf
  rw [← order_eq_orderTop_of_ne_zero hf',← order_eq_orderTop_of_ne_zero hf, WithTop.coe_inj]
  let e := f.order
  let u := q^(-e)*f
  have hu : u ≠ 0 := mul_ne_zero (zpow_ne_zero _ hn) hf
  have ho : u.order = 0 := by
    rw [show u = _ from rfl,order_mul (zpow_ne_zero _ hn) hf,order_zpow hn,hq,mul_one,neg_add_cancel]
  have hot : u.orderTop = 0 := by rw [← order_eq_orderTop_of_ne_zero hu,ho,WithTop.coe_zero]
  have hz := leadingCoeff_ne_zero.mpr hu
  rw [leadingCoeff_at_order u (e := 0) hot] at hz
  have hl' := hl _ _ (regularLead_of_order u hot.ge)
  have ho' : (L u).orderTop = 0 := le_antisymm
    (orderTop_le_of_coeff_ne_zero (hl'.coeff_eq ▸ hz)) (RegularLead_nonneg hl')
  rw [← order_eq_orderTop_of_ne_zero ((map_ne_zero L).mpr hu),WithTop.coe_eq_zero] at ho'
  change (L (q ^ (-e) * f)).order = 0 at ho'
  rw [map_mul, map_zpow₀, hL, order_mul (zpow_ne_zero _ parameter_ne) hf',order_zpow parameter_ne,
    parameter_order,mul_one] at ho'
  change (L f).order = e
  omega

/-- Write t as an exact power of the new Laurent parameter. This works both
for bounded spin and when c-d has a pole. -/
theorem straighten {k : Constants ℂ} {ψ : ChartRing →ₐ[ℂ] Series} {V : Series}
    (hg : IsGerm k ψ V) (n : ℕ) (hn : 0 < n) (ht : (ψ (coord .t)).orderTop = ((n : ℤ) : WithTop ℤ)) :
    ∃ (φ : ChartRing →ₐ[ℂ] Series) (B : Series), IsGerm k φ B ∧
      φ (coord .t) = parameter ^ n ∧
      (∀ f, (φ f).orderTop = (ψ f).orderTop) ∧
      ∀ f a, RegularLead (ψ f) a → RegularLead (φ f) a := by
  let t := ψ (coord .t)
  obtain ⟨c,hc⟩ := IsAlgClosed.exists_pow_nat_eq t.leadingCoeff hn
  have ht' : t ≠ 0 := orderTop_ne_top.mp (ht ▸ WithTop.coe_ne_top)
  have hcn : c ≠ 0 := fun h => leadingCoeff_ne_zero.mpr ht' (by simp [← hc,h,hn.ne'])
  obtain ⟨P,h0,h1,hp⟩ := parameter_root t n hn.ne' ht c hc
  let q := ofPowerSeries ℤ ℂ P
  have hq1 : q.coeff 1 ≠ 0 := by rw [show q.coeff 1 = c from (ofPowerSeries_apply_coeff P 1).trans h1]; exact hcn
  have ho : q.orderTop = ((1 : ℤ) : WithTop ℤ) := by
    refine le_antisymm (orderTop_le_of_coeff_ne_zero hq1) (le_orderTop_iff_forall.mpr ?_)
    intro j hj
    have hh := WithTop.coe_lt_coe.mp hj
    rcases show j < 0 ∨ j = 0 by omega with h | rfl
    · exact coeff_ofPowerSeries_of_neg P h
    · exact (ofPowerSeries_apply_coeff P 0).trans ((PowerSeries.coeff_zero_eq_constantCoeff_apply _).trans h0)
  have hq := orderTop_ne_top.mp (ho ▸ WithTop.coe_ne_top)
  obtain ⟨L,v,hv,he,hC,hl,hd⟩ := at_parameter P h0 (h1 ▸ hcn)
  have hord := order_preserved L q (WithTop.coe_injective ((order_eq_orderTop_of_ne_zero hq).trans ho)) hq he hl
  let φ : ChartRing →ₐ[ℂ] Series := {
    __ := L.comp ψ.toRingHom
    commutes' := fun r => by
      change L (ψ (algebraMap ℂ ChartRing r)) = _
      rw [AlgHom.commutes,HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C,hC] }
  refine ⟨φ,L V / v,⟨fun f hf => by change L (ψ f) = 0; rw [hg.1 f hf,map_zero],?_,
    div_ne_zero ((map_ne_zero L).mpr hg.2.2.1) hv,(hord _).symm ▸ hg.2.2.2⟩,?_,
    fun f => hord (ψ f),fun _ _ h => hl _ _ h⟩
  · intro f
    change L (ψ (D k f)) = L V / v * derivative ℂ (L (ψ f))
    rw [hg.2.1,map_mul,hd]
    field_simp
  · change L t = _
    rw [← hp,map_pow,he]
    rfl

end QS.CurveNoPoleIProof
