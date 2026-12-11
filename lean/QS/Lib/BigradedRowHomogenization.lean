module

public import QS.Lib.BigradedProgramUnits
public import QS.Lib.BigradedProgramSemantics
import QS.Lib.SpecializedRowWeights
import QS.Lib.UniversalRowSpecialization
import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.Algebra.CharZero.Infinite
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading.RowProgram
open MvPolynomial

private theorem factor_nat {A : Type*} [CommRing A] (z h : Aˣ) (V S : ℤ) (hV : 0 ≤ V) (hS : 0 ≤ S) :
    scaleFactor z h V S = (h:A)^V.toNat * (z:A)^S.toNat := by
  simp only [scaleFactor,Units.val_mul,← Units.val_pow_eq_pow_val,← zpow_natCast,Int.toNat_of_nonneg hV,Int.toNat_of_nonneg hS]

private theorem factor_pow {A : Type*} [CommRing A] (z h : Aˣ) (V S : ℤ) (n : ℕ) :
    scaleFactor z h V S ^ n = scaleFactor z h (n • V) (n • S) := by
  induction n with
  | zero => simp [scaleFactor]
  | succ n ih => rw [pow_succ,ih,succ_nsmul,succ_nsmul,factor_add]

private theorem factor_weight {A : Type*} [CommRing A] (z h : Aˣ) (x : Fin 24 → A) (m : Mon) :
    m.prod (fun j n => (unscale z h x j)^n) = scaleFactor z h (-(m.weight (rowLetterWeight 0))) (-(m.weight (rowLetterWeight 1))) *
      m.prod (fun j n => x j^n) := by
  classical
  have H (s : Finset (Fin 24)) :
      (∏ j ∈ s, scaleFactor z h (m j • (-rowLetterWeight 0 j)) (m j • (-rowLetterWeight 1 j))) =
      scaleFactor z h (-(∑ j ∈ s, m j • rowLetterWeight 0 j)) (-(∑ j ∈ s, m j • rowLetterWeight 1 j)) := by
    induction s using Finset.induction_on with
    | empty => simp [scaleFactor]
    | insert j s hj ih =>
      simp only [Finset.prod_insert hj,Finset.sum_insert hj,neg_add_rev,factor_add,ih,nsmul_neg]
      ring
  rw [Finsupp.prod_fintype _ _ (fun _ => pow_zero _),Finsupp.prod_fintype _ _ (fun _ => pow_zero _)]
  simp only [unscale,mul_pow,factor_pow,Finset.prod_mul_distrib,Finsupp.weight_eq_sum,H]

private theorem weight_vel (m : Mon) : m.weight (rowLetterWeight 0) = (velocityDegree m : ℤ) := by
  rw [velocityDegree,Finsupp.weight_eq_sum,Finsupp.weight_eq_sum,Nat.cast_sum]
  apply Finset.sum_congr rfl
  intro j _
  change m j • (velocityWeight j : ℤ) = ((m j • velocityWeight j : ℕ) : ℤ)
  simp only [nsmul_eq_mul,Nat.cast_mul,smul_eq_mul]

private theorem unscaled_homogeneous {A : Type*} [CommRing A] [Algebra ℚ A] (z h : Aˣ) (x : Fin 24 → A)
    (i : Fin 24) :
    homogenizedAt (algebraMap ℚ A) i x ↑z ↑h = scaleFactor z h (nominalVelocity i)
      ((nominalVelocity i : ℤ)+unitExponent i+2) * aeval (unscale z h x) (universalRow i) := by
  classical
  conv_rhs => rw [(universalRow i).as_sum]
  simp only [homogenizedAt,map_sum,Finset.mul_sum,aeval_monomial,factor_weight,weight_vel,weight_state]
  apply Finset.sum_congr rfl
  intro m hm
  let N := nominalVelocity i
  let S := (N:ℤ) + unitExponent i + 2
  have hV : velocityDegree m ≤ N := (Finset.le_sup (f := Finsupp.weight velocityWeight) hm).trans (universalRow_velocity_le i)
  have hS : stateDegree m ≤ S := by
    have H := universalRow_weightBound i 1 m hm
    change 0 ≤ _ ∧ _ at H
    have hb : seedBound 1 (seedIndex i) + (i.val % 3 : ℕ) = S := by fin_cases i <;> rfl
    rw [hb,weight_state] at H
    exact sub_nonneg.mp H.1
  let a := (algebraMap ℚ A) ((universalRow i).coeff m)
  let v := m.prod fun j n => x j^n
  change a*v*(z:A)^(S-stateDegree m).toNat*(h:A)^(N-velocityDegree m) =
    scaleFactor z h N S * (a*(scaleFactor z h (-(velocityDegree m:ℤ)) (-(stateDegree m)) * v))
  have HF : scaleFactor z h N S * scaleFactor z h (-(velocityDegree m:ℤ)) (-(stateDegree m)) =
      (h:A)^(N-velocityDegree m) * (z:A)^(S-stateDegree m).toNat := by
    rw [← factor_add,← sub_eq_add_neg,← sub_eq_add_neg,factor_nat _ _ _ _ (by omega) (sub_nonneg.mpr hS)]
    rw [← Nat.cast_sub hV,Int.toNat_natCast]
  linear_combination -a*v*HF

theorem homogenizedAt_units {A : Type} [CommRing A] [Algebra ℚ A] (z h : Aˣ) (x : Fin 24 → A)
    (hx : ∀ j : Fin 3, x ((j.castAdd 4).castAdd 17) * x (Fin.natAdd 7 (j.castAdd 14)) = 1) (i : Fin 24) :
    homogenizedAt (algebraMap ℚ A) i x ↑z ↑h = (row i).ringEval x ↑z ↑h := by
  have hxr (j : Fin 3) : unscale z h x ((j.castAdd 4).castAdd 17) *
      unscale z h x (Fin.natAdd 7 (j.castAdd 14)) = 1 := by
    have H := hx j
    unfold unscale
    rw [mul_mul_mul_comm,H,mul_one,← factor_add]
    fin_cases j <;> simp [rowLetterWeight,velocityWeight,scaleFactor,Matrix.cons_val]
  have hv := evaluate_units (row i) (row_valid i) (ringRepresentation (.id A)) (fun j => show _ = x j from rfl)
    z h (show _ = (z:A) from rfl) (show _ = (h:A) from rfl)
  change (row i).evaluate (ringOps A) x ↑z ↑h = _ at hv
  have he : (row i).evaluate (ringOps A) x ↑z ↑h = _ := evaluate_rep (row i) (ringRepresentation (.id A))
    (fun i => show _ = x i from rfl) (show _ = (z:A) from rfl) (show _ = (h:A) from rfl)
  rw [unscaled_homogeneous,← original_row,aeval_laurentNormal _ hxr,← he,hv,(row_degree i).1,(row_degree i).2]

private theorem chart_map {R S : Type*} [CommRing R] [CommRing S]
    (f : R →+* S) (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (a u v e : R) :
    (fun j => f (chartLetters c k (c ∘ q) (fun l => c (q l)⁻¹) a u v e j)) =
    chartLetters (f.comp c) k ((f.comp c) ∘ q) (fun l => (f.comp c) (q l)⁻¹) (f a) (f u) (f v) (f e) := by
  funext j; fin_cases j <;> rfl

/-- An arbitrary complex algebra, including a nonreduced one, may evaluate
the two homogenizations in the source program. -/
theorem homogenizedAt_program {A : Type} [CommRing A] [Algebra ℚ A] (c : ℂ →+* A) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (i : Fin 24) (a u v e z h : A) :
    let x := chartLetters c k (c ∘ q) (fun j => c (q j)⁻¹) a u v e
    homogenizedAt (c.comp (algebraMap ℚ ℂ)) i x z h = (row i).ringEval x z h := by
  let P := MvPolynomial (Fin 6) ℂ
  let x {B : Type} [CommRing B] (f : ℂ →+* B) (p : Fin 6 → B) :=
    chartLetters f k (f ∘ q) (fun j => f (q j)⁻¹) (p 0) (p 1) (p 2) (p 3)
  let lhs {B : Type} [CommRing B] (f : ℂ →+* B) (p : Fin 6 → B) :=
    homogenizedAt (f.comp (algebraMap ℚ ℂ)) i (x f p) (p 4) (p 5)
  let rhs {B : Type} [CommRing B] [Algebra ℚ B] (f : ℂ →+* B) (p : Fin 6 → B) :=
    (row i).ringEval (x f p) (p 4) (p 5)
  have hl {B : Type} [CommRing B] (f : ℂ →+* B) (p : Fin 6 → B) :
      eval₂Hom f p (lhs C (X : Fin 6 → P)) = lhs f p := by
    let φ := eval₂Hom f p
    have hc : φ.comp C = f := RingHom.ext fun _ => eval₂_C .. 
    simp only [lhs,x,map_homogenizedAt,chart_map,show eval₂Hom f p = φ from rfl,← RingHom.comp_assoc,hc]
    simp [φ]
  have hr {B : Type} [CommRing B] [Algebra ℚ B] (f : ℂ →+* B) (p : Fin 6 → B) :
      eval₂Hom f p (rhs C (X : Fin 6 → P)) = rhs f p := by
    let φ := eval₂Hom f p
    have hc : φ.comp C = f := RingHom.ext fun _ => eval₂_C ..
    have hX : φ ∘ x C (X : Fin 6 → P) = x f p := by
      change (fun j => φ (chartLetters C k (C ∘ q) (fun l => C (q l)⁻¹) (X 0) (X 1) (X 2) (X 3) j)) = _
      rw [chart_map,hc]
      simp [φ,x]
    change φ ((row i).ringEval _ _ _) = _
    rw [map_ringEval,hX]
    simp [φ,rhs]
  have poly : lhs C (X : Fin 6 → P) = rhs C X := by
    apply MvPolynomial.funext_set (fun _ => ({0}ᶜ : Set ℂ)) (fun _ => (Set.finite_singleton (0 : ℂ)).infinite_compl)
    intro v hv
    change eval₂Hom (.id ℂ) v _ = eval₂Hom (.id ℂ) v _
    rw [hl,hr]
    let Z := Units.mk0 (v 4) (hv 4 (Set.mem_univ _))
    let H := Units.mk0 (v 5) (hv 5 (Set.mem_univ _))
    exact homogenizedAt_units Z H (x (.id ℂ) v) (fun j => by fin_cases j <;> exact mul_inv_cancel₀ (hq _)) i
  exact (hl c ![a,u,v,e,z,h]).symm.trans ((congrArg (eval₂Hom c ![a,u,v,e,z,h]) poly).trans (hr c _))

end QS.TStar.Grading.RowProgram
