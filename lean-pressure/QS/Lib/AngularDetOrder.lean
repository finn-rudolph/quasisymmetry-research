module

public import QS.Lib.AngularDetKrylov
public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
# The first factor of the angular determinant has flux order exactly `4n` (X155 §3)

Source: `swarm/X155/determinant.md` §3 (last paragraph) and `swarm/X155/REVIEW.md` §3, graph `776ed0e6`.
Work in formal power series `ℝ⟦ξ⟧` in the transverse variable `ξ = ψ - ψ_0` (the Taylor series along the
transverse `X` curve). If `Ŝ = ξ^n Ŝ'` and `m = ξ^n m'` with `(Ŝ'(0), m'(0)) ≠ 0`, and at `ξ = 0`
`B_0 < 0 < β J`, `f ≠ 0`, then the first factor is `ξ^(4n)` times a series with nonzero constant term.
This is the statement "removing a common transverse power `a` of `m, Ŝ` gives order `4a`", with the explicit
leading coefficient `-256 B^6 Δ^5 (β B f^2 Ŝ'^2 - J m'^2)^2` at `ξ = 0`.
-/

public section

namespace QS.AngularDet

open PowerSeries

/-- The constant coefficient of the first factor is the first factor of the constant coefficients. -/
theorem constantCoeff_firstFactor (β a B J f S m : ℝ⟦X⟧) :
    constantCoeff (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      (shiftedKrylov (fastBlock (constantCoeff β) (constantCoeff a) (constantCoeff B) (constantCoeff J))
        (firstRow (constantCoeff β) (constantCoeff a) (constantCoeff B) (constantCoeff J)
          (constantCoeff f) (constantCoeff S) (constantCoeff m)) 3).det := by
  rw [firstFactor_firstRow, firstFactor_firstRow]
  simp only [fastDelta, map_neg, map_mul, map_sub, map_pow, map_ofNat]

/-- **Flux order of the first factor:** exactly `4n` when `Ŝ` and `m` have the common factor `ξ^n` and
`(Ŝ', m')` does not vanish at `ξ = 0`. -/
theorem firstFactor_order {β a B J f S' m' : ℝ⟦X⟧} (n : ℕ)
    (hB : constantCoeff B < 0) (hβJ : 0 < constantCoeff β * constantCoeff J) (hf : constantCoeff f ≠ 0)
    (h0 : constantCoeff S' ≠ 0 ∨ constantCoeff m' ≠ 0) :
    ∃ u : ℝ⟦X⟧, (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f (X ^ n * S') (X ^ n * m')) 3).det =
      X ^ (4 * n) * u ∧ constantCoeff u ≠ 0 := by
  refine ⟨(shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S' m') 3).det, ?_, ?_⟩
  · rw [firstFactor_firstRow_homog, pow_mul]
    ring
  · rw [constantCoeff_firstFactor, Ne, firstFactor_firstRow_eq_zero_iff hB hβJ hf]
    tauto

end QS.AngularDet
