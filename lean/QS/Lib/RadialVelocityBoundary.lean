module

public import QS.Statements.VelocityBoundary
import QS.Lib.BoundaryChartPoints
import QS.Lib.SpecializedRowWeights
import QS.Lib.LaurentRowWeights
import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.Algebra.CharZero.Infinite
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! At h=0, radial substitution acts on the normalized velocity forms by
G ↦ G z³. We first evaluate on the punctured complex z-line, then base change the
polynomial identity. This includes z=0 and algebras with nilpotents. -/

public section
namespace QS.TStar.Grading

open MvPolynomial

private def positionExponent : Fin 24 → ℤ :=
  ![-1,-1,-1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

private theorem weight_positionExponent (m : Mon) : m.weight positionExponent =
    (velocityDegree m : ℤ) - stateDegree m := by
  simp [Finsupp.weight_eq_sum,positionExponent,Fin.sum_univ_succ,stateDegree]
  ring

private theorem radialDepth_nonneg (i : Fin 24) (m : Mon) (hm : m ∈ (universalRow i).support) :
    0 ≤ radialDepth i m := by
  have h := universalRow_weightBound i 1 m hm
  change 0 ≤ _ ∧ _ at h
  rw [weight_state] at h
  have hb : seedBound 1 (seedIndex i) + (i.val % 3 : ℕ) =
      (nominalVelocity i : ℤ) + unitExponent i + 2 := by fin_cases i <;> rfl
  rw [hb] at h
  exact h.1

private theorem radial_scale_top (i : Fin 24) (x : Fin 24 → ℂ) (z : ℂ) (hz : z ≠ 0) :
    homogenizedAt (algebraMap ℚ ℂ) i x z 0 = z ^ (unitExponent i + 2) *
      homogenizedAt (algebraMap ℚ ℂ) i (fun j => z ^ positionExponent j * x j) 1 0 := by
  classical
  unfold homogenizedAt
  simp only [one_pow,mul_one,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro m hm
  by_cases he : velocityDegree m = nominalVelocity i
  · have hpow : m.prod (fun j n => (z ^ positionExponent j * x j)^n) =
        z ^ m.weight positionExponent * m.prod (fun j n => x j^n) := by
      change (∏ j ∈ m.support, (z ^ positionExponent j * x j)^m j) =
        z ^ (∑ j ∈ m.support, m j • positionExponent j) * ∏ j ∈ m.support, x j^m j
      simp only [show ∀ j, (z ^ positionExponent j * x j)^m j =
          z ^ ((m j : ℤ)*positionExponent j) * x j^m j from fun j => by
            rw [mul_pow,← zpow_natCast (z ^ positionExponent j),← zpow_mul,Int.mul_comm]]
      rw [Finset.prod_mul_distrib]
      congr 1
      induction m.support using Finset.induction_on with
      | empty => simp
      | insert j S hj ih => simp only [Finset.prod_insert hj,Finset.sum_insert hj,ih,zpow_add₀ hz,nsmul_eq_mul]
    have hdepth : (radialDepth i m).toNat = (radialDepth i m : ℤ) := Int.toNat_of_nonneg (radialDepth_nonneg i m hm)
    have e : unitExponent i + 2 + m.weight positionExponent = radialDepth i m := by
      rw [weight_positionExponent,he,radialDepth]; ring
    rw [hpow,← zpow_natCast,hdepth,← e,zpow_add₀ hz]
    ring
  · have hle : velocityDegree m ≤ nominalVelocity i :=
      (Finset.le_sup (f := Finsupp.weight velocityWeight) hm).trans (universalRow_velocity_le i)
    simp [zero_pow (show nominalVelocity i - velocityDegree m ≠ 0 by omega)]

private theorem complex_radial_top (hv : QS.VelocityBoundary) (k : Constants ℂ)
    (hk : k.dl * k.hF ≠ 0) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (i : Fin 9) (a u v e z : ℂ) (hz : z ≠ 0) :
    homogenizedAt (algebraMap ℚ ℂ) (nineIndex i)
      (chartLetters (RingHom.id ℂ) k q (fun j => (q j)⁻¹) a u v e) z 0 =
    q 0 ^ unitExponent (nineIndex i) * q 1 * q 2 *
      aeval ![a,u,v,e,profileG k / (16*q 0*q 1*q 2) * z^3] (boundaryForm i) := by
  let r (j : Fin 3) := q j / z
  have hr j : r j ≠ 0 := div_ne_zero (hq _) hz
  rw [radial_scale_top _ _ _ hz]
  have ha : (fun j => z ^ positionExponent j *
      chartLetters (RingHom.id ℂ) k q (fun l => (q l)⁻¹) a u v e j) =
      chartLetters (RingHom.id ℂ) k r (fun l => (r l)⁻¹) a u v e := by
    funext j
    fin_cases j <;> simp [positionExponent,chartLetters,r,symbols,div_eq_mul_inv,mul_comm]
  rw [ha,hv.2.2.1 k hk r hr i a u v e]
  have hg : profileG k / (16*r 0*r 1*r 2) = profileG k / (16*q 0*q 1*q 2) * z^3 := by
    dsimp [r]; field_simp <;> ring
  rw [hg,← mul_assoc]
  congr 1
  rw [zpow_add₀ hz,div_zpow]
  dsimp [r]
  field_simp [zpow_ne_zero _ hz] <;> ring

private theorem mapped_chartLetters {R S : Type*} [CommRing R] [CommRing S]
    (f : R →+* S) (C : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (a u v e : R) :
    (fun j => f (chartLetters C k (C ∘ q) (fun l => C (q l)⁻¹) a u v e j)) =
    chartLetters (f.comp C) k ((f.comp C) ∘ q) (fun l => (f.comp C) (q l)⁻¹) (f a) (f u) (f v) (f e) := by
  funext j
  fin_cases j <;> rfl

/-- The identity over the full radial line, with coefficients in any complex algebra. -/
theorem radial_top_formula {A : Type} [CommRing A] [Algebra ℚ A]
    (C : ℂ →+* A) (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (i : Fin 9) (a u v e z : A) :
    homogenizedAt (C.comp (algebraMap ℚ ℂ)) (nineIndex i)
      (chartLetters C k (C ∘ q) (fun j => C (q j)⁻¹) a u v e) z 0 =
    C (q 0 ^ unitExponent (nineIndex i) * q 1 * q 2) *
      aeval ![a,u,v,e,C (profileG k / (16*q 0*q 1*q 2)) * z^3] (boundaryForm i) := by
  let P := MvPolynomial (Fin 5) ℂ
  let lhs {T : Type} [CommRing T] (c : ℂ →+* T) (v : Fin 5 → T) :=
    homogenizedAt (c.comp (algebraMap ℚ ℂ)) (nineIndex i)
      (chartLetters c k (c ∘ q) (fun j => c (q j)⁻¹) (v 0) (v 1) (v 2) (v 3)) (v 4) 0
  let rhs {T : Type} [CommRing T] (c : ℂ →+* T) (v : Fin 5 → T) :=
    c (q 0 ^ unitExponent (nineIndex i) * q 1 * q 2) *
      eval₂ (c.comp (algebraMap ℚ ℂ)) ![v 0,v 1,v 2,v 3,c (profileG k/(16*q 0*q 1*q 2))*(v 4)^3] (boundaryForm i)
  have hl {T : Type} [CommRing T] (c : ℂ →+* T) (v : Fin 5 → T) :
      eval₂Hom c v (lhs MvPolynomial.C (X : Fin 5 → P)) = lhs c v := by
    let f := eval₂Hom c v
    have hc : f.comp MvPolynomial.C = c := RingHom.ext fun r => eval₂_C _ _ r
    simp only [lhs,map_homogenizedAt,mapped_chartLetters,show eval₂Hom c v = f from rfl,
      ← RingHom.comp_assoc,hc,map_zero,coe_eval₂Hom,eval₂_X]
    simp [f]
  have hr {T : Type} [CommRing T] (c : ℂ →+* T) (v : Fin 5 → T) :
      eval₂Hom c v (rhs MvPolynomial.C (X : Fin 5 → P)) = rhs c v := by
    let f := eval₂Hom c v
    have hc : f.comp MvPolynomial.C = c := RingHom.ext fun r => eval₂_C _ _ r
    change f _ = _
    simp only [rhs,map_mul,hom_eval₂,← RingHom.comp_assoc,hc,show ∀ r, f (MvPolynomial.C r) = c r from eval₂_C _ _]
    congr 2
    funext j
    fin_cases j <;> simp [f,Matrix.cons_val,map_pow]
  have poly : lhs MvPolynomial.C (X : Fin 5 → P) = rhs MvPolynomial.C X := by
    apply MvPolynomial.funext_set (fun _ => ({0}ᶜ : Set ℂ)) (fun _ => (Set.finite_singleton (0 : ℂ)).infinite_compl)
    intro x hx
    change eval₂Hom (.id ℂ) x _ = eval₂Hom (.id ℂ) x _
    rw [hl,hr]
    exact complex_radial_top hv k hk q hq i _ _ _ _ _ (hx 4 (Set.mem_univ _))
  let v' : Fin 5 → A := ![a,u,v,e,z]
  have H := congrArg (eval₂Hom C v') poly
  rw [hl,hr] at H
  change lhs C v' = _
  convert H using 2
  rw [aeval_def]
  congr 1
  exact Subsingleton.elim _ _

end QS.TStar.Grading
