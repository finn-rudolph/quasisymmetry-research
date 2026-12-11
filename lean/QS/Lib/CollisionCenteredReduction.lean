module

public import QS.Lib.CollisionPositionWitness
import Mathlib.RingTheory.Ideal.Quotient.Defs
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading

abbrev Series := PowerSeries ℂ

@[expose] noncomputable def depthTenIdeal : Ideal Series := Ideal.span {PowerSeries.X ^ 10}
abbrev DepthTen := Series ⧸ depthTenIdeal

@[expose] noncomputable def depthTenMap : Series →+* DepthTen := Ideal.Quotient.mk _

private theorem depthTen_X : depthTenMap PowerSeries.X ^ 10 = 0 := by
  rw [← map_pow,depthTenMap,Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.subset_span (Set.mem_singleton _)

private theorem coeff_agree {v w : Series} (h : depthTenMap v = depthTenMap w) (n : ℕ) (hn : n < 10) :
    PowerSeries.coeff n v = PowerSeries.coeff n w := by
  have he : depthTenMap (v-w) = 0 := by rw [map_sub,h,sub_self]
  rw [depthTenMap,Ideal.Quotient.eq_zero_iff_mem,depthTenIdeal,Ideal.mem_span_singleton,
    PowerSeries.X_pow_dvd_iff] at he
  exact sub_eq_zero.mp (by simpa only [map_sub] using he n hn)

private theorem candidate_in_quotient (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (ha : AffineAt (depthTenMap.comp PowerSeries.C) k q (depthTenMap PowerSeries.X))
    (p : FirstCorrection Series) (hp : IsPivotCorrection PowerSeries.C k q PowerSeries.X p) :
    mapCorrection depthTenMap p = jetCandidate (depthTenMap.comp PowerSeries.C) k q (depthTenMap PowerSeries.X) := by
  let π := depthTenMap
  let c := π.comp PowerSeries.C
  let z := π PowerSeries.X
  have hJ := (formalPivotMatrix_unit hv k hk q hq).map π.mapMatrix
  rw [pivotMatrix_map] at hJ
  obtain ⟨p0,_,hu⟩ := existsUnique_of_pivot_unit c k q z hv hk hq hJ
  have hpc := (isPivot_iff_firstLayer _ hv k hk q hq _ p).mp hp
  have h0 : IsPivotCorrection c k q z (mapCorrection π p) := by
    apply (isPivot_iff_firstLayer _ hv k hk q hq _ _).mpr
    intro j im
    rw [← layerPart_map, hpc j im,map_zero]
  exact (hu _ h0).trans (hu _ (candidate_pivot c hv k hk q hq z ha (by rw [show z^10=0 from depthTen_X,zero_mul]))).symm

theorem centered_series_jet (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (ha : AffineAt (depthTenMap.comp PowerSeries.C) k q (depthTenMap PowerSeries.X))
    (p : FirstCorrection Series) (hp : IsPivotCorrection PowerSeries.C k q PowerSeries.X p) (i : Fin 24) :
    depthTenMap (centeredLayer k q p i) =
      depthTenMap (∑ j : Fin 5, PowerSeries.X^(5+j.val)*PowerSeries.C (centeredCoefficient k q i j)) := by
  let π := depthTenMap
  let c := π.comp PowerSeries.C
  let z := π PowerSeries.X
  have he := centered_candidate_shape c k q hq z ha (by rw [show z^10=0 from depthTen_X,zero_mul]) i
  rw [centeredShape_value] at he
  have hu := candidate_in_quotient hv k hk q hq ha p hp
  change π (layerPart PowerSeries.C k q PowerSeries.X p i false +
    PowerSeries.C (1/2)*splitRoot PowerSeries.C k q PowerSeries.X *
      layerPart PowerSeries.C k q PowerSeries.X p i true) = _
  simp only [map_sum,map_mul,map_add,map_pow,layerPart_map,splitRoot,show π = depthTenMap from rfl,hu]
  exact he

theorem centered_coeff_at {p : FirstCorrection Series} {k : Constants ℂ} {q : Fin 3 → ℂ}
    {i : Fin 24} (he : depthTenMap (centeredLayer k q p i) =
      depthTenMap (∑ j : Fin 5, PowerSeries.X^(5+j.val)*PowerSeries.C (centeredCoefficient k q i j))) :
    (∀ n < 5, PowerSeries.coeff n (centeredLayer k q p i) = 0) ∧
    ∀ j : Fin 5, PowerSeries.coeff (5+j.val) (centeredLayer k q p i) = centeredCoefficient k q i j := by
  have H n (hn : n < 10) := coeff_agree he n hn
  constructor
  · intro n hn
    rw [H n (by omega),map_sum]
    apply Finset.sum_eq_zero
    intro j _
    rw [PowerSeries.coeff_mul_C,PowerSeries.coeff_X_pow]
    simp [show 5+j.val ≠ n by omega,show n ≠ 5+j.val by omega]
  · intro j
    rw [H _ (by omega),map_sum]
    simp only [PowerSeries.coeff_mul_C,PowerSeries.coeff_X_pow]
    simp [ite_mul,← Fin.ext_iff]

end QS.TStar.Grading
