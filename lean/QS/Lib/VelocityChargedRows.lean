module

public import QS.Lib.VelocityRowEvaluation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading
open MvPolynomial Finsupp

private theorem nat_velocity_weight (m : Mon) : weight velocityLetter m = (velocityDegree m : ℤ) := by
  rw [velocityDegree, weight_eq_sum, weight_eq_sum, Nat.cast_sum]
  apply Finset.sum_congr rfl
  intro i _
  change m i • (velocityWeight i : ℤ) = ((m i • velocityWeight i : ℕ) : ℤ)
  simp only [nsmul_eq_mul, Nat.cast_mul, smul_eq_mul]

theorem homogenizedAt_velocity_layer {A : Type*} [CommRing A] [Algebra ℚ A] (i : Fin 24) (v : Fin 24 → A) :
    homogenizedAt (algebraMap ℚ A) i v 1 0 = velocityLayerValue v (nominalVelocity i) (universalRow i) := by
  classical
  unfold homogenizedAt velocityLayerValue
  rw [weightedHomogeneousComponent_apply, map_sum, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro m hm
  have hb : velocityDegree m ≤ nominalVelocity i := by
    apply (Finset.le_sup (f := weight velocityWeight) hm).trans (universalRow_velocity_le i)
  rw [nat_velocity_weight]
  by_cases e : velocityDegree m = nominalVelocity i
  · simp [e, aeval_monomial]
  · have hp : nominalVelocity i - velocityDegree m ≠ 0 := by omega
    simp [e, zero_pow hp]

noncomputable abbrev vCharged (m : ℤ) (p : Universal) := universalD p + (m : Universal)*(letter 3-2*letter 1)*p

private theorem vconnection (m : ℤ) :
    velocityBound 1 ((m : Universal)*(letter 3-2*letter 1)) ∧
    weightedHomogeneousComponent velocityLetter 1 ((m : Universal)*(letter 3-2*letter 1)) =
      (m : Universal)*letter 3 := by
  have h1 : ((m : Universal)*letter 3).IsWeightedHomogeneous velocityLetter 1 := by
    have ha : (letter 3).IsWeightedHomogeneous velocityLetter 1 := isWeightedHomogeneous_X ℚ velocityLetter 3
    simpa only [map_intCast] using ha.C_mul (m : ℚ)
  have h0 : (C ((m : ℚ)*2)*letter 1).IsWeightedHomogeneous velocityLetter 0 :=
    (isWeightedHomogeneous_X ℚ velocityLetter 1).C_mul _
  rw [show (m : Universal)*(letter 3-2*letter 1) = (m : Universal)*letter 3-C ((m : ℚ)*2)*letter 1 by
    simp only [map_mul, map_intCast, map_ofNat]; ring]
  constructor
  · have hh {p : Universal} {n : ℤ} (h : p.IsWeightedHomogeneous velocityLetter n) :
        velocityBound n p := fun _ ha => by rw [h (MvPolynomial.mem_support_iff.mp ha), sub_self]; exact (allowedDepths 0).zero_mem
    simpa only [sub_eq_add_neg] using (hh h1).add (((hh h0).mono (show (1 : ℤ)-0 ∈ allowedDepths 0 by change 0 ≤ _ ∧ ((0 : Fin 3) = 1 → _ ≠ 1); decide)).neg)
  · rw [map_sub, h1.weightedHomogeneousComponent_same, h0.weightedHomogeneousComponent_ne _ (by decide), sub_zero]

theorem velocityLayerValue_charged {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) {p : Universal} {n : ℤ} (hp : velocityBound n p) (m : ℤ) :
    velocityLayerValue v (n+1) (vCharged m p) = (velocityLayerValue (velocityJet v) n p).snd +
      (m : A)*v 3*velocityLayerValue v n p := by
  have ⟨hc,he⟩ := vconnection m
  change aeval v (weightedHomogeneousComponent velocityLetter (n+1) (_ + _)) = _
  rw [map_add, map_add]
  change velocityLayerValue v (n+1) (universalD p) + _ = _
  rw [velocityLayerValue_D v hp, add_comm n 1, component_mul_at_bound _ _ _ _ _
    (fun a ha => sub_nonneg.mp (hc a ha).1) (fun a ha => sub_nonneg.mp (hp a ha).1), he]
  simp [velocityLayerValue, letter]

@[expose] def nineSeed (i : Fin 9) : Fin 3 := ⟨i.val/3, by omega⟩
@[expose] def nineDegree (b : Fin 3) : ℕ := ![4,5,5] b
@[expose] def nineCharge (b : Fin 3) : ℤ := ![0,1,-1] b

@[expose] def velSeed {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (b : Fin 3) : A :=
  velocityTableValue v (nineDegree b) (rowTable b.castSucc)

@[expose] def velFirst {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (b : Fin 3) : A :=
  (velSeed (velocityJet v) b).snd + nineCharge b * v 3 * velSeed v b

@[expose] def velSecond {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (b : Fin 3) : A :=
  (velFirst (velocityJet v) b).snd + nineCharge b * v 3 * velFirst v b

@[expose] def velNine {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 9) : A :=
  ![velSeed v (nineSeed i), velFirst v (nineSeed i), velSecond v (nineSeed i)] ⟨i.val%3, by omega⟩

universe u

theorem homogenizedAt_nine_velocity {A : Type u} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A)
    (hv : ∀ j : Fin 3, v ((j.castAdd 4).castAdd 17)*v (Fin.natAdd 7 (j.castAdd 14)) = 1) (i : Fin 9) :
    homogenizedAt (algebraMap ℚ A) (nineIndex i) v 1 0 = velNine v i := by
  rw [homogenizedAt_velocity_layer]
  unfold velocityLayerValue universalRow
  rw [aeval_component_normal v hv]
  let r (b : Fin 3) := (rowTable b.castSucc).eval letter
  have h0 (b : Fin 3) : velocityBound (nineDegree b) (r b) := by
    fin_cases b
    · exact lowerSeed_weightBound 0 0
    · exact lowerSeed_weightBound 1 0
    · exact lowerSeed_weightBound 2 0
  have h1 (b : Fin 3) : velocityBound ((nineDegree b : ℤ)+1) (vCharged (nineCharge b) (r b)) := by
    exact charged_iterate_weightBound 0 (nineCharge b) _ _ (h0 b) 1
  have z (u : Fin 24 → A) (b : Fin 3) : velocityLayerValue u (nineDegree b) (r b) = velSeed u b :=
    velocityLayerValue_table _ _ _
  have f {B : Type u} [CommRing B] [Algebra ℚ B] (u : Fin 24 → B) (b : Fin 3) :
      velocityLayerValue u ((nineDegree b : ℤ)+1) (vCharged (nineCharge b) (r b)) = velFirst u b := by
    rw [velocityLayerValue_charged u (h0 b)]
    change _ + _ = _
    unfold r
    rw [velocityLayerValue_table, velocityLayerValue_table]
    rfl
  have s (b : Fin 3) : velocityLayerValue v (((nineDegree b : ℤ)+1)+1)
      (vCharged (nineCharge b) (vCharged (nineCharge b) (r b))) = velSecond v b := by
    rw [velocityLayerValue_charged v (h1 b), f, f]; rfl
  fin_cases i
  · exact z v 0
  · exact f v 0
  · exact s 0
  · exact z v 1
  · exact f v 1
  · exact s 1
  · exact z v 2
  · exact f v 2
  · exact s 2

end QS.TStar.Grading
