module

public import QS.Statements.ThreefoldDominance
import QS.Proofs.ThreefoldFibreReduction
import QS.Lib.PositionTangentBound
import QS.Proofs.VelocityBoundary
import Mathlib.SetTheory.Cardinal.Basic

namespace QS

open TStar

open ThreefoldFibreProof in
/-- M148 §§2–6 and M160 §3. Exclusion of a curve fibre over a position surface. -/
theorem no_threefold_over_position_surface (hv : VelocityBoundary)
    (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) : trdegMod I ≠ 3 := by
  intro h3
  have hdim := relative_trdeg_one I hb h3
  have hA := all_poles_in_a_chart hv k hk hs hr ht hb hdim
  have hrow : row k 0 ∈ I :=
    hr (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0,rfl⟩))
  obtain ⟨P⟩ := infinityPlace_nonempty I k hrow (hdim ▸ one_ne_zero)
  have ha := transcendental_at_a_chart P (hA P)
  obtain ⟨U,V,u₀,v₀,hu,hv'⟩ := affine_velocities_of_algebraic_sum k hk hs ht hb hA ha
    (algebraic_sum_of_all_inAChart k hr hA)
  exact affine_direction_excluded k hk hs ht hb ha U V u₀ v₀ hu hv'
    (line_directions k hr ha U V u₀ v₀ hu hv')

public theorem ThreefoldDominance.proof : ThreefoldDominance := by
  intro k hk I hI hs hr ht h3
  by_contra hn
  have hb := trdeg_positionField_le_two_of_not_dominant I hn
  apply no_threefold_over_position_surface VelocityBoundary.proof k hk I hs hr ht _ h3
  apply le_antisymm hb
  by_contra! hlt
  have h1 : Algebra.trdeg ℂ (positionField I) ≤ 1 :=
    (Cardinal.lt_natCast_add_one_iff (n := 1)).mp (by rwa [← Nat.cast_succ])
  have h2 := (trdegMod_le_twice_position_of_nineRows k I hs hr).trans (mul_le_mul_right h1 2)
  rw [h3, mul_one] at h2
  exact (by norm_num : ¬ (3 : Cardinal) ≤ 2) h2

end QS
