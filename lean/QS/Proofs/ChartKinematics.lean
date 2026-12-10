module

public import QS.Statements.ChartIdentities
import QS.Proofs.Places
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The position coordinates and slope of a frame quotient, from the level-two equations. -/

public section

namespace QS

open TStar

variable {K Kb g Q Qb : ℝ → ℂ} {k : Constants ℂ} {s : ℝ} {gb : ℂ}
    {φ : ChartRing →ₐ[ℂ] ℂ}

theorem curveChartPoint_hasDerivAt_tcda
    (hφ : IsChartPoint φ (curveChartPoint K Kb g Q Qb s))
    (hK : HasDerivAt K (g s - 2 * Kb s * Q s) s)
    (hKb : HasDerivAt Kb (gb - 2 * K s * Qb s) s)
    (hg : HasDerivAt g (k.hF * K s - 2 * gb * Q s) s)
    (hQ : DifferentiableAt ℝ Q s) (hQb : DifferentiableAt ℝ Qb s)
    (hδ : K s * gb - Kb s * g s = k.dl)
    (h1 : K s ≠ 0) (h2 : Kb s ≠ 0) (h3 : Q s ≠ 0) (h4 : Qb s ≠ 0)
    (i : Coord) (hi : i = .t ∨ i = .c ∨ i = .d ∨ i = .a) :
    HasDerivAt (fun r => curveChartPoint K Kb g Q Qb r i) (φ (D k (coord i))) s := by
  have he (j : Coord) := hφ j
  rcases hi with rfl | rfl | rfl | rfl
  · rw [D_coord_t]
    convert (hasDerivAt_const s (1 : ℂ)).div (hK.mul hKb) (mul_ne_zero h1 h2) using 1 <;> try rfl
    simp only [map_mul, map_sub, map_add, map_ofNat, AlgHom.commutes, Algebra.algebraMap_self_apply, Pi.mul_apply, he, curveChartPoint, chartPoint]
    rw [← hδ]
    field_simp
    ring
  · rw [D_coord_c, sigma]
    convert (hQ.hasDerivAt.mul hKb).div hK h1 using 1 <;> try rfl
    simp only [map_mul, map_sub, map_add, map_ofNat, AlgHom.commutes, Algebra.algebraMap_self_apply, Pi.mul_apply, he, curveChartPoint, chartPoint]
    rw [← hδ]
    field_simp
    ring
  · rw [D_coord_d, sigma]
    convert (hQb.hasDerivAt.mul hK).div hKb h2 using 1 <;> try rfl
    simp only [map_mul, map_sub, map_add, map_ofNat, AlgHom.commutes, Algebra.algebraMap_self_apply, Pi.mul_apply, he, curveChartPoint, chartPoint]
    rw [← hδ]
    field_simp
    ring
  · rw [D_coord_a]
    convert hg.div hK h1 using 1 <;> try rfl
    simp only [map_mul, map_sub, map_pow, map_ofNat, AlgHom.commutes, Algebra.algebraMap_self_apply, he, curveChartPoint, chartPoint]
    rw [← hδ]
    field_simp
    ring

end QS
