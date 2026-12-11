module

public import QS.Statements.GermCellII
import QS.Proofs.GermCellOrbit
import QS.Proofs.GermCellTransfer

namespace QS
open TStar GermCell HahnSeries

/-- X116's field-only conclusion. Each pole order is measured in the original
Laurent parameter, including infinite order for a vanishing spin or residual. -/
public theorem GermCellII.of_field (k : Constants ℂ) (hk : k.dl ≠ 0)
    {K : Type*} [Field K] [Algebra ℂ K] [IsAlgClosed K]
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K)
    (hd : ∀ f, ψ (TStar.D k f) = V * LaurentSeries.derivative K (ψ f))
    (ht : 0 < (ψ (coord .t)).orderTop) (hx : 0 ≤ (ψ (xMean k)).orderTop)
    (hl : (ψ (ell k)).orderTop < 0) :
    2 • (ψ (ell k)).orderTop + (ψ (coord .t)).orderTop = 0 ∧
    0 < (ψ (coord .t * ell k^2 + 1)).orderTop ∧ 0 ≤ (ψ (spin k)).orderTop := by
  let := charZero_of_injective_ringHom (algebraMap ℂ K).injective
  let := charZero_of_injective_ringHom (C : K →+* LaurentSeries K).injective
  let s := ofChart k ψ
  let params (i : ℕ) := algebraMap ℂ K (parameter k i)
  have hδ : params 0 ≠ 0 := (map_ne_zero _).mpr hk
  rw [map_add, map_mul, map_pow, map_one]
  exact classify_state s (ofChart_solves k ψ hd ht) params (fun _ => rfl) hδ rfl ht hx hl

public theorem GermCellII.proof : GermCellII := by
  intro k hk K _ _ _ ψ V hg _ hx hl
  exact GermCellII.of_field k (left_ne_zero_of_mul hk) ψ V hg.2.1 hg.2.2.2 hx hl

end QS
