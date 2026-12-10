module

public import QS.Defs.AxisData
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.Deriv
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Invert the primitive of a nowhere-zero periodic speed, allowing either orientation. -/

public section

namespace QS

open scoped Topology
open Set

theorem exists_inverse_integral_periodic {a : ℝ → ℝ} {L : ℝ} (hL : 0 < L)
    (ha : Continuous a) (hp : Function.Periodic a L) (hne : ∀ t, a t ≠ 0) :
    ∃ θ : ℝ → ℝ, Function.Surjective θ ∧ ∀ s, HasDerivAt θ (a (θ s))⁻¹ s := by
  let A := fun t : ℝ => ∫ x in (0 : ℝ)..t, a x
  have hd (t : ℝ) : HasStrictDerivAt A (a t) t := ha.integral_hasStrictDerivAt 0 t
  have hA : Continuous A := continuous_iff_continuousAt.mpr fun t => (hd t).hasDerivAt.continuousAt
  have hinj : Function.Injective A := by
    have aux {x y : ℝ} (hxy : x < y) : A x ≠ A y := by
      intro he
      obtain ⟨t, _, ht⟩ := exists_deriv_eq_zero hxy hA.continuousOn he
      exact hne t ((hd t).hasDerivAt.deriv ▸ ht)
    intro x y he
    exact le_antisymm (le_of_not_gt fun h => aux h he.symm) (le_of_not_gt fun h => aux h he)
  have h0 : A 0 = 0 := by simp [A]
  have hD : A L ≠ 0 := fun he => hL.ne' (hinj (he.trans h0.symm))
  have in_range (k : ℤ) : (k : ℝ) * A L ∈ range A := by
    refine ⟨k • L, ?_⟩
    simpa only [zero_add, zsmul_eq_mul, A] using
      hp.intervalIntegral_add_zsmul_eq k 0 (fun _ _ => ha.intervalIntegrable _ _)
  have hsurj : Function.Surjective A := by
    intro y
    let k := ⌊y / A L⌋
    have hk : (k : ℝ) ≤ y / A L := Int.floor_le _
    have hk' : y / A L ≤ ((k + 1 : ℤ) : ℝ) := by exact_mod_cast (Int.lt_floor_add_one (y / A L)).le
    apply (isPreconnected_range hA).ordConnected.uIcc_subset (in_range k) (in_range (k + 1))
    rcases lt_or_gt_of_ne hD with h | h
    · exact mem_uIcc_of_ge ((div_le_iff_of_neg h).mp hk') ((le_div_iff_of_neg h).mp hk)
    · exact mem_uIcc_of_le ((le_div_iff₀ h).mp hk) ((div_le_iff₀ h).mp hk')
  let e := Equiv.ofBijective A ⟨hinj, hsurj⟩
  refine ⟨e.symm, e.symm.surjective, ?_⟩
  intro s
  have h : HasStrictDerivAt e.symm (a (e.symm s))⁻¹ (e (e.symm s)) :=
    (hd (e.symm s)).to_local_left_inverse (hne _) (Filter.Eventually.of_forall e.symm_apply_apply)
  simpa using h.hasDerivAt

/-- A normalized nonzero tangent field on a regular closed curve gives a complete unit-speed
parametrization with the same range. -/
theorem IsClosedCurve.exists_axisArc {γ : ℝ → E3} {L : ℝ} (hc : IsClosedCurve γ L)
    {B : E3 → E3} (hcont : Continuous (B ∘ γ)) (htan : ∀ t, B (γ t) ∈ tangentLine γ t)
    (hnorm : ∀ t, ‖B (γ t)‖ = 1) :
    ∃ σ : ℝ → E3, range σ = range γ ∧ IsAxisArc γ B σ univ := by
  let a := fun t => inner ℝ (deriv γ t) (B (γ t))
  have ha : Continuous a := hc.contDiff.continuous_deriv (by simp) |>.inner hcont
  have hperiod : Function.Periodic (deriv γ) L := by
    intro t
    rw [← deriv_comp_add_const γ L t, hc.periodic.funext]
  have hp : Function.Periodic a L := fun t => by simp only [a, hperiod t, hc.periodic t]
  have hvel (t : ℝ) : a t • B (γ t) = deriv γ t := by
    obtain ⟨c, hc'⟩ := Submodule.mem_span_singleton.mp (htan t)
    have hb : c ≠ 0 := by
      rintro rfl
      have h := hnorm t
      rw [← hc', zero_smul, norm_zero] at h
      exact zero_ne_one h
    have he : deriv γ t = c⁻¹ • B (γ t) := by rw [← hc', inv_smul_smul₀ hb]
    have hinner : a t = c⁻¹ := by
      simp [a, he, real_inner_smul_left, hnorm t]
    rw [hinner, ← he]
  have hne (t : ℝ) : a t ≠ 0 := fun he => hc.deriv_ne_zero t (by simpa [he] using (hvel t).symm)
  obtain ⟨θ, hsurj, hθ⟩ := exists_inverse_integral_periodic hc.period_pos ha hp hne
  refine ⟨γ ∘ θ, hsurj.range_comp γ, fun s _ => ⟨θ s, rfl⟩, fun s _ => ?_, fun s _ => hnorm _⟩
  have hd := ((hc.contDiff.differentiable one_ne_zero (θ s)).hasDerivAt).scomp s (hθ s)
  change HasDerivAt (γ ∘ θ) (B (γ (θ s))) s
  rw [← hvel (θ s), inv_smul_smul₀ (hne _)] at hd
  exact hd

end QS
