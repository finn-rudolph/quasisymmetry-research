module

public import QS.Lib.VelocityTorus
public import QS.Lib.UniversalRowSpecialization
import QS.Lib.SpecializedRowWeights
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Evaluation of a homogeneous velocity family before and after base change. -/

public section
namespace QS.TStar.Grading

open MvPolynomial

theorem homogenizedAt_scale {F : Type*} [CommRing F] (C : ℚ →+* F) (i : Fin 24)
    (x : Fin 24 → F) (h : F) :
    homogenizedAt C i (fun j => h ^ velocityWeight j * x j) 1 h =
      h ^ nominalVelocity i * eval₂ C x (universalRow i) := by
  classical
  rw [homogenizedAt,eval₂_eq]
  change _ = _ * ∑ m ∈ (universalRow i).support, _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro m hm
  have hd : velocityDegree m ≤ nominalVelocity i :=
    (Finset.le_sup (f := Finsupp.weight velocityWeight) hm).trans (universalRow_velocity_le i)
  have he : m.prod (fun j n => (h ^ velocityWeight j * x j)^n) =
      h ^ velocityDegree m * m.prod (fun j n => x j^n) := by
    change (∏ j ∈ m.support, (h ^ velocityWeight j * x j) ^ m j) =
      h ^ (∑ j ∈ m.support, m j • velocityWeight j) * ∏ j ∈ m.support, x j ^ m j
    simp only [mul_pow,
      Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, ← pow_mul, nsmul_eq_mul, Nat.cast_id, Nat.mul_comm]
  rw [he,one_pow,mul_one]
  calc _ = (h ^ velocityDegree m * h^(nominalVelocity i - velocityDegree m)) *
      (C ((universalRow i).coeff m) * m.prod (fun j n => x j^n)) := by ring
       _ = _ := by rw [← pow_add,Nat.add_sub_of_le hd]; rfl

/- The torus unit formula at a field-valued position. The certificate's soundness
already holds over rational algebras, so no density argument is required. -/
-- Both alphabets have 24 coordinates, including the fourteen profile constants.
set_option maxHeartbeats 800000 in
theorem velocity_torus_over_field {F : Type*} [Field F] [CharZero F] (C : ℂ →+* F)
    (k : Constants ℂ) (q : Fin 3 → F) (hq : ∀ j, q j ≠ 0) (i : Fin 9)
    (hc : torusCompare i = true) (a u v e : F) :
    homogenizedAt (algebraMap ℚ F) (nineIndex i)
      (chartLetters C k q (fun j => (q j)⁻¹) a u v e) 1 0 =
    q 0 ^ unitExponent (nineIndex i) * q 1 * q 2 *
      aeval ![a,u,v,e,C (profileG k) / (16*q 0*q 1*q 2)] (boundaryForm i) := by
  let G := C (profileG k) / (16*q 0*q 1*q 2)
  let x : ℕ → F
    | 0 => a
    | 1 => u
    | 2 => v
    | 3 => e
    | 4 => G
    | 5 => q 0
    | 6 => q 1
    | 7 => q 2
    | 8 => (q 0)⁻¹
    | 9 => (q 1)⁻¹
    | 10 => (q 2)⁻¹
    | 11 => C k.dl
    | 12 => C k.hF
    | 13 => C k.hFF
    | 14 => C k.hFFF
    | 15 => C k.hFFFF
    | 16 => C k.omF
    | 17 => C k.omG
    | 18 => C k.lFF
    | 19 => C k.lFG
    | 20 => C k.lGG
    | 21 => C k.mFFF
    | 22 => C k.mFFG
    | 23 => C k.mFGG
    | 24 => C k.mGGG
    | _ => 0
  let vals := chartLetters C k q (fun j => (q j)⁻¹) a u v e
  have invs (j : Fin 3) : vals ((j.castAdd 4).castAdd 17)*vals (Fin.natAdd 7 (j.castAdd 14)) = 1 := by
    fin_cases j <;> exact mul_inv_cancel₀ (hq _)
  have hx : ∀ ij ∈ velocityPairs, x ij.1*x ij.2 = 1 := by
    intro ij hij
    simp only [velocityPairs,List.mem_cons,List.not_mem_nil,or_false] at hij
    rcases hij with rfl | rfl | rfl <;> exact mul_inv_cancel₀ (hq _)
  have hom : C k.omF = 4+16*G*q 0*q 1*q 2 := by
    simp only [G,profileG,map_sub,map_ofNat]
    field_simp [hq 0,hq 1,hq 2]
    <;> ring
  have he : vals = torusAlphabet (ringOps F) x := by
    simp only [vals, chartLetters, torusAlphabet, ringOps, x, map_ofNat, ← hom]
    funext j
    fin_cases j <;> rfl
  have hu : nineUnit (ringOps F) x (nineSeed i) = q 0 ^ unitExponent (nineIndex i)*q 1*q 2 := by
    have hd (j : Fin 9) : unitExponent (nineIndex j) = (![2,1,0] : Fin 3 → ℤ) (nineSeed j) := by
      fin_cases j <;> rfl
    rw [hd i]
    generalize nineSeed i = b
    fin_cases b <;> simp [nineUnit,ringOps,x,pow_two]
  change homogenizedAt _ _ vals 1 0 = _
  rw [homogenizedAt_nine_velocity vals invs, he, torusCompare_sound x hx i hc, hu]
  rfl

end QS.TStar.Grading
