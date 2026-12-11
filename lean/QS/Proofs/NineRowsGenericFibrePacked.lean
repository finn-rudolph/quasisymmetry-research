module

public import QS.Proofs.NineRowsGenericFibreC1Rows
public import QS.Proofs.NineRowsGenericFibreAffine
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.Ring

/-! Termwise bihomogenization of the nine verified C1 numerators. Biases
in the position digits add a common power of z to each stored row. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar TStar.Grading Cert
noncomputable section

def packedVelocity (m : ℕ) := digit m 3 + digit m 4 + digit m 5 + 2*digit m 6
def packedState (m : ℕ) := digit m 0 + digit m 1 + digit m 2 + packedVelocity m

def rawVelocityWeight : ℕ → ℕ
  | 3 | 4 | 5 => 1
  | 6 => 2
  | _ => 0

def rawStateWeight (j : ℕ) := if j < 3 then 1 else rawVelocityWeight j

def velocityTarget (i : Fin 9) : ℕ := nominalVelocity (nineIndex i)
def positionBias (i : Fin 9) := 16*(i.val%3+1)
def stateTarget (i : Fin 9) : ℕ := velocityTarget i + (unitExponent (nineIndex i)).toNat + 2 + 3*positionBias i

def goodTerm (i : Fin 9) (m : ℕ) : Bool :=
  m < 256^21 && packedVelocity m ≤ velocityTarget i && packedState m ≤ stateTarget i

-- Check all digits of the bias-shifted C1 arrays before using natural subtraction.
set_option maxRecDepth 12000 in
set_option maxHeartbeats 1200000 in
private theorem packed_supp (i : Fin 9) : (storedRow i).all (fun t => goodTerm i t.2) = true := by
  fin_cases i <;> decide +kernel

theorem packed_bounds (i : Fin 9) (t : ℤ × ℕ) (ht : t ∈ storedRow i) :
    t.2 < 256^21 ∧ packedVelocity t.2 ≤ velocityTarget i ∧ packedState t.2 ≤ stateTarget i := by
  have h := List.all_eq_true.mp (packed_supp i) t ht
  simpa only [goodTerm,Bool.and_eq_true,decide_eq_true_eq,and_assoc] using h

private theorem velocity_sum (m : ℕ) : (∑ j : Fin 21, rawVelocityWeight j * digit m j) = packedVelocity m := by
  simp [Fin.sum_univ_succ,rawVelocityWeight,packedVelocity,add_assoc]

private theorem state_sum (m : ℕ) : (∑ j : Fin 21, rawStateWeight j * digit m j) = packedState m := by
  simp [Fin.sum_univ_succ,rawStateWeight,rawVelocityWeight,packedState,packedVelocity,add_assoc]

theorem scale_packed_mono {A : Type*} [CommMonoid A] (z h : A) (x : ℕ → A) {m : ℕ} (hm : m < 256^21) :
    mono (fun j => (z^rawStateWeight j * h^rawVelocityWeight j)*x j) m =
      (z^packedState m*h^packedVelocity m)*mono x m := by
  rw [mono_fin _ hm,mono_fin _ hm]
  simp only [mul_pow,← pow_mul,Finset.prod_mul_distrib,Finset.prod_pow_eq_pow_sum,velocity_sum,state_sum]

def familyRow {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h : A) : A :=
  ((storedRow i).map fun t => (t.1 : A)*mono x t.2*z^(stateTarget i-packedState t.2)*h^(velocityTarget i-packedVelocity t.2)).sum

/-- Multiplying affine coordinates by their two grading factors yields
exactly the declared common factors in the homogeneous radial family. -/
theorem familyRow_at_scaled {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h : A) :
    familyRow i (fun j => (z^rawStateWeight j * h^rawVelocityWeight j)*x j) z h =
      (z^stateTarget i*h^velocityTarget i)*Cert.eval x (storedRow i) := by
  unfold familyRow Cert.eval
  rw [← List.sum_map_mul_left]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨hb,hv,hs⟩ := packed_bounds i t ht
  rw [scale_packed_mono _ _ _ hb]
  have hz : z^packedState t.2 * z^(stateTarget i-packedState t.2) = z^stateTarget i := by rw [← pow_add,Nat.add_sub_of_le hs]
  have hh : h^packedVelocity t.2 * h^(velocityTarget i-packedVelocity t.2) = h^velocityTarget i := by rw [← pow_add,Nat.add_sub_of_le hv]
  rw [← hz,← hh]
  ring

theorem familyRow_map {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (i : Fin 9) (x : ℕ → A) (z h : A) : f (familyRow i x z h) = familyRow i (f ∘ x) (f z) (f h) := by
  simp [familyRow,map_list_sum,List.map_map,Function.comp_def,mono]

def familyTop {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z : A) := familyRow i x z 0

def familyTail {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h : A) : A :=
  ((storedRow i).map fun t => if packedVelocity t.2 < velocityTarget i then
    (t.1 : A)*mono x t.2*z^(stateTarget i-packedState t.2)*h^(velocityTarget i-packedVelocity t.2-1) else 0).sum

theorem familyRow_split {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h : A) :
    familyRow i x z h = familyTop i x z + h*familyTail i x z h := by
  unfold familyTop familyRow familyTail
  rw [← List.sum_map_mul_left,← List.sum_map_add]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨_,hle,_⟩ := packed_bounds i t ht
  split
  next hlt =>
    have ha : velocityTarget i-packedVelocity t.2 = (velocityTarget i-packedVelocity t.2-1)+1 := by omega
    have hb : velocityTarget i-packedVelocity t.2 ≠ 0 := by omega
    rw [zero_pow hb,mul_zero,zero_add,ha,pow_succ]
    simp only [Nat.add_sub_cancel]
    ring
  next hlt => simp [show velocityTarget i-packedVelocity t.2 = 0 by omega]

end
end QS.NineRowsGenericFibreProof
