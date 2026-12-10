module

public import QS.Lib.BoundaryChartPoints
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading
open Cert Cert.Place MvPolynomial

@[expose] def velocityPairs : Pairs := [(5,8),(6,9),(7,10)]

/-- Variables 0 through 4 are the normalized alphabet. Variables 5 through 10
are the position units and their inverses. The remaining slots are coefficients. -/
@[expose] def torusAlphabet {E : Type*} (o : TableOps E) (x : ℕ → E) : Fin 24 → E :=
  let om := o.add (o.rat 4) (o.mul (o.mul (o.mul (o.mul (o.rat 16) (x 4)) (x 5)) (x 6)) (x 7))
  let k : Constants E := ⟨x 11,x 12,x 13,x 14,x 15,om,x 17,x 18,x 19,x 20,x 21,x 22,x 23,x 24⟩
  symbols (x 5) (x 6) (x 7) (x 0) (x 1) (x 2) (x 3) (x 8) (x 9) (x 10) id k

@[expose] def nineUnit {E : Type*} (o : TableOps E) (x : ℕ → E) (b : Fin 3) : E :=
  o.mul (o.mul (![o.mul (x 5) (x 5), x 5, o.rat 1] b) (x 6)) (x 7)

theorem TableOps.Represents.torusAlphabet {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (t : o.Represents A) {f : ℕ → E} {x : ℕ → A} (h : ∀ j, t.rel (f j) (x j)) (i : Fin 24) :
    t.rel (torusAlphabet o f i) (torusAlphabet (ringOps A) x i) := by
  fin_cases i
  all_goals first | exact h _ | exact t.add (t.rat 4) (t.mul (t.mul (t.mul (t.mul (t.rat 16) (h 4)) (h 5)) (h 6)) (h 7))

theorem TableOps.Represents.nineUnit {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (t : o.Represents A) {f : ℕ → E} {x : ℕ → A} (h : ∀ j, t.rel (f j) (x j)) (b : Fin 3) :
    t.rel (nineUnit o f b) (nineUnit (ringOps A) x b) := by
  fin_cases b
  · exact t.mul (t.mul (t.mul (h _) (h _)) (h _)) (h _)
  · exact t.mul (t.mul (h _) (h _)) (h _)
  · exact t.mul (t.mul (t.rat 1) (h _)) (h _)

@[expose] noncomputable def torusCompare (i : Fin 9) : Bool :=
  let o := laurentOps velocityPairs
  samePoly (o.nine (torusAlphabet o cpVar) i)
    (o.mul (nineUnit o cpVar (nineSeed i)) (o.nine (unitAlphabet o (cpVar 0) (cpVar 1) (cpVar 2) (cpVar 3) (cpVar 4)) i))

theorem torusCompare_sound {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (hx : ∀ ij ∈ velocityPairs, x ij.1*x ij.2 = 1) (i : Fin 9) (he : torusCompare i = true) :
    velNine (torusAlphabet (ringOps A) x) i = nineUnit (ringOps A) x (nineSeed i) *
      aeval ![x 0,x 1,x 2,x 3,x 4] (boundaryForm i) := by
  rw [eval_boundaryForm]
  have hd : ∀ ij ∈ velocityPairs, ij.1 ≠ ij.2 := by simp [velocityPairs]
  let t := laurentRep x velocityPairs hd hx
  have h (j : ℕ) : t.rel (cpVar j) (x j) := by
    intro s hs
    cases Option.some.inj hs
    exact ⟨by change 0 < 1; decide, qeval_varPoly x j⟩
  exact samePoly_sound x (t.nine (t.torusAlphabet h) i)
    (t.mul (t.nineUnit h _) (t.nine (t.unitAlphabet (h 0) (h 1) (h 2) (h 3) (h 4)) i)) he

-- Comparing the two 24-slot alphabets unfolds the finite coordinate lookup tables.
set_option maxHeartbeats 800000 in
theorem torusFormula_of_checks (hcheck : ∀ i : Fin 9, torusCompare i = true)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (i : Fin 9) (a u v e : ℂ) :
    let G := profileG k / (16*q 0*q 1*q 2)
    let vals := chartLetters (RingHom.id ℂ) k q (fun j => (q j)⁻¹) a u v e
    homogenizedAt (algebraMap ℚ ℂ) (nineIndex i) vals 1 0 =
      q 0 ^ unitExponent (nineIndex i) * q 1 * q 2 * aeval ![a,u,v,e,G] (boundaryForm i) := by
  let G := profileG k / (16*q 0*q 1*q 2)
  let x : ℕ → ℂ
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
    | 11 => k.dl
    | 12 => k.hF
    | 13 => k.hFF
    | 14 => k.hFFF
    | 15 => k.hFFFF
    | 16 => k.omF
    | 17 => k.omG
    | 18 => k.lFF
    | 19 => k.lFG
    | 20 => k.lGG
    | 21 => k.mFFF
    | 22 => k.mFFG
    | 23 => k.mFGG
    | 24 => k.mGGG
    | _ => 0
  let vals := chartLetters (RingHom.id ℂ) k q (fun j => (q j)⁻¹) a u v e
  have invs (j : Fin 3) : vals ((j.castAdd 4).castAdd 17)*vals (Fin.natAdd 7 (j.castAdd 14)) = 1 := by
    fin_cases j
    · exact mul_inv_cancel₀ (hq 0)
    · exact mul_inv_cancel₀ (hq 1)
    · exact mul_inv_cancel₀ (hq 2)
  have hx : ∀ ij ∈ velocityPairs, x ij.1*x ij.2 = 1 := by
    intro ij hj
    simp only [velocityPairs, List.mem_cons, List.not_mem_nil, or_false] at hj
    rcases hj with rfl | rfl | rfl
    · exact mul_inv_cancel₀ (hq 0)
    · exact mul_inv_cancel₀ (hq 1)
    · exact mul_inv_cancel₀ (hq 2)
  have hom : k.omF = 4+16*G*q 0*q 1*q 2 := by
    unfold G profileG
    field_simp [hq 0,hq 1,hq 2]
    <;> ring
  have he : vals = torusAlphabet (ringOps ℂ) x := by
    simp only [vals, chartLetters, torusAlphabet, ringOps, x, map_ofNat, ← hom] <;> rfl
  have hu : nineUnit (ringOps ℂ) x (nineSeed i) = q 0 ^ unitExponent (nineIndex i)*q 1*q 2 := by
    have h (j : Fin 9) : unitExponent (nineIndex j) = (![2,1,0] : Fin 3 → ℤ) (nineSeed j) := by
      fin_cases j <;> rfl
    rw [h i]
    generalize nineSeed i = b
    fin_cases b <;> simp [nineUnit, ringOps, x, pow_two]
  change homogenizedAt _ _ vals 1 0 = _
  rw [homogenizedAt_nine_velocity vals invs, he, torusCompare_sound x hx i (hcheck i), hu]
  rfl

end QS.TStar.Grading
