module

public import QS.Proofs.PositionPoleMinor
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

public section
namespace QS.TStar.PositionPole
open Matrix PositionPoleData Polynomial

@[expose] def zeroSquare {A : Type*} [CommRing A] (r : A) : Matrix (Fin 8) (Fin 8) A :=
  fun i j => intValue r (((zeroCoeffs[i.val]?.getD [])[j.val]?).getD [])

private theorem map_zeroSquare {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (r : R) :
    f.mapMatrix (zeroSquare r) = zeroSquare (f r) := by
  ext i j; exact map_intValue f r _

private def invZero : Matrix (Fin 8) (Fin 8) (ZMod 1009) :=
  fun i j => (((zeroInverse[i.val]?.getD [])[j.val]?).getD 0 : ℕ)

private theorem zero_inverse_spec : invZero * zeroSquare (2 : ZMod 1009) = 1 := by decide +kernel

theorem zero_square_obstruction {F : Type*} [Field F] [CharZero F] (r : F)
    (ht : Transcendental ℚ r) (x : Fin 8 → F) (hx : x ≠ 0)
    (eq : zeroSquare r *ᵥ x = 0) : False := by
  letI : Fact (Nat.Prime 1009) := ⟨by norm_num⟩
  let f := (Polynomial.aeval (R := ℤ) r).toRingHom
  let g := (Polynomial.aeval (R := ℤ) (2 : ZMod 1009)).toRingHom
  let M := zeroSquare (X : Polynomial ℤ)
  have fr : f X = r := Polynomial.aeval_X _
  have gr : g X = 2 := Polynomial.aeval_X _
  have htr : Transcendental ℤ r := fun h => ht (h.extendScalars (Int.cast_injective (α := ℚ)))
  have hf : Function.Injective f := transcendental_iff_injective.mp htr
  have det : (zeroSquare r).det ≠ 0 := by
    intro hz
    have hf0 : f M.det = 0 := by rw [f.map_det,map_zeroSquare,fr,hz]
    have hg0 : g M.det=0 := by rw [hf (hf0.trans (map_zero f).symm), map_zero]
    rw [g.map_det,map_zeroSquare,gr] at hg0
    have z := congrArg Matrix.det zero_inverse_spec
    rw [Matrix.det_mul,hg0,mul_zero,Matrix.det_one] at z
    exact zero_ne_one z
  obtain ⟨U,hU⟩ := (zeroSquare r).isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr det)
  apply hx
  have e := congrArg ((↑U⁻¹ : Matrix (Fin 8) (Fin 8) F) *ᵥ ·) eq
  simpa only [←hU,mulVec_mulVec,Units.inv_mul,one_mulVec,mulVec_zero] using e

end QS.TStar.PositionPole
