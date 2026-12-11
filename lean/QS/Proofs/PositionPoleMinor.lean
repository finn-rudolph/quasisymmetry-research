module

public import QS.Proofs.PositionPoleModular
import Mathlib.Tactic

public section
namespace QS.TStar.PositionPole
open Matrix PositionPoleData Polynomial

theorem square_obstruction {F : Type*} [Field F] [CharZero F] (r : F)
    (ht : Transcendental ℚ r) (x : Fin 42 → F) (hx : x ≠ 0) (u : F)
    (hM : square r *ᵥ x = u • column r) (hb : x 13*x 25 = u*x 29) : False := by
  letI : Fact (Nat.Prime 1009) := ⟨by norm_num⟩
  let f := (Polynomial.aeval (R := ℤ) r).toRingHom
  let g := (Polynomial.aeval (R := ℤ) (2 : ZMod 1009)).toRingHom
  have fr : f X = r := Polynomial.aeval_X _
  have gr : g X = 2 := Polynomial.aeval_X _
  have htr : Transcendental ℤ r := fun h => ht (h.extendScalars (Int.cast_injective (α := ℚ)))
  have hf : Function.Injective f := transcendental_iff_injective.mp htr
  apply specialized_kernel_binomial f hf g (square X) (column X) 13 25 29 _ specialPoint _ specialPoint_binomial x hx u _ hb
  · rw [map_square,gr]
    intro h
    have eq := congrArg Matrix.det leftWitness_spec
    rw [Matrix.det_mul,h,mul_zero,Matrix.det_one] at eq
    exact zero_ne_one eq
  · rw [map_square,map_column,gr]; exact specialPoint_spec
  · rw [map_square,map_column,fr]; exact hM

end QS.TStar.PositionPole
