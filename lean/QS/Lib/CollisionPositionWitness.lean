module

public import QS.Lib.CollisionJetEvaluation
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open MvPolynomial Cert Cert.Place

@[expose] def positionVariables {A : Type*} [One A] (v : Fin 6 → A) (n : ℕ) : A :=
  if h : 1 ≤ n ∧ n < 7 then v ⟨n-1,by omega⟩ else 1

@[expose] noncomputable def positionWitness (p : BoundaryPoly) : MvPolynomial (Fin 6) ℚ :=
  p.qeval (positionVariables X)

@[expose] noncomputable def posValue (q : Fin 3 → ℂ) (p : BoundaryPoly) : ℂ :=
  aeval ![q 0,q 1,q 2,(q 0)⁻¹,(q 1)⁻¹,(q 2)⁻¹] (positionWitness p)

private theorem qeval_map {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (p : BoundaryPoly) : f (p.qeval x) = p.qeval (f ∘ x) := by
  have hh : f.comp (algebraMap ℚ A) = algebraMap ℚ B := Subsingleton.elim _ _
  simp only [Poly.qeval,map_mul,← RingHom.comp_apply,hh]
  unfold Cert.eval
  simp [map_list_sum,Function.comp_def,List.map_map,mono,map_prod]

@[expose] def positionsOnly (p : BoundaryPoly) : Bool :=
  p.num.all fun t => t.2 < 256^7 && digit t.2 0 == 0

theorem positionWitness_value {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (p : BoundaryPoly) (hp : positionsOnly p) :
    p.qeval (jetLetters c k q z) = c (posValue q p) := by
  let v : Fin 6 → ℂ := ![q 0,q 1,q 2,(q 0)⁻¹,(q 1)⁻¹,(q 2)⁻¹]
  let φ := (aeval v : MvPolynomial (Fin 6) ℚ →ₐ[ℚ] ℂ).toRingHom
  change _ = (c.comp φ) (p.qeval _)
  rw [qeval_map,Poly.qeval,Poly.qeval]
  congr 1
  unfold Cert.eval
  congr 1
  apply List.map_congr_left
  intro t ht
  have H := List.all_eq_true.mp hp t ht
  simp only [Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at H
  obtain ⟨hn,h0⟩ := H
  rw [mono_fin _ hn,mono_fin _ hn]
  congr 1
  apply Finset.prod_congr rfl
  intro j _
  fin_cases j
  · simp [h0]
  all_goals change _ = c (φ (X _)) ^ _; simp [φ,v,jetLetters,Matrix.cons_val]

theorem positionsOnly_common :
    positionsOnly collision_d6 ∧ positionsOnly collision_d66 ∧ positionsOnly collision_d7 ∧
      positionsOnly collision_d8omega := by decide +kernel

theorem positionsOnly_rows (i : Fin 24) : positionsOnly (collision_d8 i) ∧
    positionsOnly (collision_d9 i) ∧ positionsOnly (collision_d99 i) := by revert i; decide +kernel

theorem collision_d7_witness : ∃ q : Fin 3 → ℂ, (∀ j, q j ≠ 0) ∧ posValue q collision_d7 ≠ 0 := by
  refine ⟨fun _ => 1,fun _ => one_ne_zero,?_⟩
  let v : Fin 6 → ℂ := ![1,1,1,1,1,1]
  let φ := (aeval v : MvPolynomial (Fin 6) ℚ →ₐ[ℚ] ℂ).toRingHom
  have he : φ ∘ positionVariables X = (fun _ => (1 : ℂ)) := by
    funext j
    simp only [Function.comp_apply,positionVariables]
    split
    next h => change aeval v (X _) = 1; rw [aeval_X]; generalize (⟨j-1,by omega⟩ : Fin 6) = u; fin_cases u <;> rfl
    next => exact map_one _
  have h : posValue (fun _ => 1) collision_d7 = φ (positionWitness collision_d7) := by simp [posValue,φ,v]
  rw [h,positionWitness,qeval_map,he]
  norm_num [collision_d7,Poly.qeval,Cert.eval,mono]

/-- Coefficients in the five-term centered polynomial. -/
@[expose] noncomputable def centeredCoefficient (k : Constants ℂ) (q : Fin 3 → ℂ) (i : Fin 24) : Fin 5 → ℂ :=
  let r : ℂ := collisionC i
  let g := profileG k
  let K := profileK k
  ![r*K/(q 0^2*q 1*q 2),r*(posValue q collision_d6*g + posValue q collision_d66*g^2),
    r*posValue q collision_d7*g*k.hF*k.omG,
    posValue q (collision_d8 i)*g*K + r*posValue q collision_d8omega*g^2*k.omG,
    posValue q (collision_d9 i)*g^2 + posValue q (collision_d99 i)*g^3]

theorem centeredShape_value {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (i : Fin 24) :
    (JetExpr.centeredShape i).value (jetLetters c k q z) =
      ∑ j : Fin 5, z^(5+j.val)*c (centeredCoefficient k q i j) := by
  obtain ⟨h6,h66,h7,h8w⟩ := positionsOnly_common
  obtain ⟨h8,h9,h99⟩ := positionsOnly_rows i
  have hrat : algebraMap ℚ R = c.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
  simp only [JetExpr.centeredShape,JetExpr.value_sum,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
    add_zero,JetExpr.value,JetExpr.value_pow,JetExpr.inverseDen,jetLetters,positionWitness_value _ _ _ _ _ h6,
    positionWitness_value _ _ _ _ _ h66,positionWitness_value _ _ _ _ _ h7,positionWitness_value _ _ _ _ _ h8w,
    positionWitness_value _ _ _ _ _ h8,positionWitness_value _ _ _ _ _ h9,positionWitness_value _ _ _ _ _ h99,
    Fin.sum_univ_succ,Fin.val_zero,Fin.val_succ,Fin.sum_univ_zero,centeredCoefficient,Matrix.cons_val,
    hrat,RingHom.comp_apply,eq_ratCast,div_eq_mul_inv,mul_inv_rev,inv_pow,map_mul,map_add,map_pow]
  norm_num [Matrix.cons_val,Fin.succ_zero_eq_one,Matrix.cons_val_succ,map_pow,map_mul,map_add] <;> ring
  rw [map_pow]; ring

end QS.TStar.Grading
