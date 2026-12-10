module

public import QS.Statements.PlaceLeaf_witness
import QS.Lib.LaurentDerivative

public section

namespace QS

open TStar HahnSeries

private theorem derivative_transversal :
    IsTransversal (addVal ℤ ℂ) (LaurentSeries.derivative ℂ) (-1) := by
  constructor
  · intro f hn hfin
    simp only [addVal_apply] at *
    obtain ⟨n, he⟩ := WithTop.ne_top_iff_exists.mp hfin
    have hord : f.orderTop = (n : WithTop ℤ) := he.symm
    have h0 : n ≠ 0 := by rintro rfl; exact hn (by simpa using hord)
    rw [hord, ← WithTop.coe_add]
    apply orderTop_eq_of_le
    · apply (mem_support _ _).mpr
      simpa [zsmul_eq_mul] using mul_ne_zero (Int.cast_ne_zero.mpr h0 : (n : ℂ) ≠ 0)
        (coeff_orderTop_ne hord)
    · intro i hi
      by_contra! hl
      have h := coeff_eq_zero_of_lt_orderTop (x := f) (i := i + 1)
        (hord ▸ WithTop.coe_lt_coe.mpr (by omega))
      exact ((mem_support _ _).mp hi) (by simp [h])
  · intro g hunit
    simp only [addVal_apply] at *
    apply lt_of_lt_of_le (b := (0 : WithTop ℤ)) (by decide)
    apply le_orderTop_iff_forall.mpr
    intro i hi
    have hneg : i < 0 := WithTop.coe_lt_coe.mp hi
    rcases eq_or_lt_of_le (show i + 1 ≤ 0 by omega) with h | h
    · simp [h]
    · have hz := coeff_eq_zero_of_lt_orderTop (x := g) (i := i + 1)
          (hunit ▸ WithTop.coe_lt_coe.mpr h)
      simp [hz]

theorem PlaceLeaf_witness.proof : PlaceLeaf_witness := by
  refine ⟨?_, ?_, laurentDerivation ℂ, laurentDerivation_apply, ?_⟩
  · intro c hc
    simp [HahnSeries.algebraMap_apply' ℤ, ofPowerSeries_C, C_apply, hc]
  · simp
  · exact derivative_transversal

end QS
