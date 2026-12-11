module

public import QS.Statements.CollisionBoundaryOrders
import QS.Lib.CollisionLineFactors
import QS.Lib.SplitQuadraticNorm
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace QS

open TStar TStar.Grading PowerSeries

public theorem CollisionBoundaryOrders.proof : CollisionBoundaryOrders := by
  intro k hk hh C D h
  refine ⟨linePivot_unique k hk hh C D h, ?_⟩
  intro p hp
  let q : Fin 3 → ℂ := ![1,C,D]
  let r := lineLayer k q p 1
  let v := r.re + splitRoot PowerSeries.C k q PowerSeries.X * r.im
  obtain ⟨h5, h5r, h5v, h6⟩ := lineFactor_coefficients k hk hh C D h p hp
  have hprod := norm_split_quadratic r
  obtain ⟨lo, at10⟩ := coeff_product_at_bounds r.re v 5 5
    (fun i hi => (h5 i hi).1) (fun i hi => (h5 i hi).2)
  have e10 : coeff 10 r.norm = (81/16)*profileK k ^ 2 := by
    rw [hprod, show coeff 10 (r.re * v) = _ from at10, h5r, h5v]
    ring
  have l10 : ∀ n < 10, coeff n r.norm = 0 := hprod ▸ lo
  refine ⟨hprod, h5, h5r, h5v, l10, e10, ?_, ?_, ?_⟩
  · intro hK
    apply (order_le _ (e10 ▸ mul_ne_zero (by norm_num) (pow_ne_zero 2 hK))).antisymm
    exact nat_le_order _ _ l10
  · intro hK
    obtain ⟨hr, hv⟩ := h6 hK
    have l6 (n : ℕ) (hn : n < 6) : coeff n r.re = 0 ∧ coeff n v = 0 := by
      rcases (show n < 5 ∨ n = 5 by omega) with hlt | rfl
      · exact h5 n hlt
      · simp only [hK, mul_zero] at h5r h5v
        exact ⟨h5r, h5v⟩
    obtain ⟨l12, e12⟩ := coeff_product_at_bounds r.re v 6 6
      (fun i hi => (l6 i hi).1) (fun i hi => (l6 i hi).2)
    rw [← hprod] at l12 e12
    rw [hr, hv] at e12
    refine ⟨hr, hv, l12, e12, fun hne => ?_⟩
    exact (order_le _ (e12 ▸ hne)).antisymm (nat_le_order _ _ l12)
  · intro hg hK
    obtain ⟨hre, hs, him, hlast⟩ := lineFactor_axis k hk hh C D h p hp hg hK
    have hz : r.norm = 0 := by rw [hprod, show r.re = 0 from hre 1, zero_mul]
    exact ⟨hre, hs, hz, order_eq_top.mpr hz, him, hlast⟩

end QS
