module

public import QS.Proofs.NineRowsGenericFibreTop
public import QS.Proofs.NineRowsGenericFibreStateChecks
public import QS.Proofs.NineRowsGenericFibreCorrections
import QS.Lib.CertElimUniversal
import QS.Proofs.CertSumSound
import Mathlib.Tactic.FinCases

/-! The five C2 divided equations over the full moving-position base.
Their construction subtracts the exact velocity-top syzygy before dividing
termwise by the projective homogenizer. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

def rowMultiplier {A : Type} [CommRing A] [Algebra ℚ A] (i : Fin 9) (s : A) :=
  algebraMap ℚ A (packedTopScale i)⁻¹ * s^(positionBias i+1)

def boundaryInput {A : Type} [CommRing A] (y : ℕ → A) (j : ℕ) :=
  if j=4 then y 4*y 7^3 else y j

def dividedRow {A : Type} [CommRing A] [Algebra ℚ A] (l : Fin 5)
    (x y : ℕ → A) (s h : A) : A :=
  ((liftTerms l).map fun t => (Cert.eval (boundaryInput y) t.1 * rowMultiplier t.2 s) *
    familyTail t.2 x (y 7) h).sum

theorem normalized_boundary {A : Type} [CommRing A] [Algebra ℚ A] (i : Fin 9) (x y : ℕ → A) (s : A)
    (hinv : s*(y 5*y 6)=1) (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4) :
    rowMultiplier i s * familyTop i x (y 7) = Cert.eval (boundaryInput y) (packedBoundary i) := by
  obtain ⟨hn,he⟩ := packed_top_formula i x y hs ho
  rw [he,← mul_assoc]
  have hscalar : algebraMap ℚ A (packedTopScale i)⁻¹ * algebraMap ℚ A (packedTopScale i) = 1 := by
    rw [← map_mul,inv_mul_cancel₀ hn,map_one]
  rw [rowMultiplier,mul_mul_mul_comm,hscalar,← mul_pow,hinv,one_pow,one_mul,one_mul]
  rfl

theorem divided_identity {A : Type} [CommRing A] [Algebra ℚ A] (l : Fin 5)
    (x y : ℕ → A) (s h : A) (hinv : s*(y 5*y 6)=1)
    (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4) :
    h * dividedRow l x y s h = ((liftTerms l).map fun t =>
      (Cert.eval (boundaryInput y) t.1*rowMultiplier t.2 s)*familyRow t.2 x (y 7) h).sum := by
  let b := boundaryInput y
  have hsum := CertSumSound.proof _ (lift_check l) A b
  simp only [List.map_map,Function.comp_apply] at hsum
  unfold dividedRow
  rw [← List.sum_map_mul_left]
  rw [← zero_add (((liftTerms l).map _).sum),← hsum,← List.sum_map_add]
  congr 1
  apply List.map_congr_left
  intro t _
  dsimp only [Function.comp_apply]
  rw [familyRow_split,← normalized_boundary t.2 x y s hinv hs ho]
  ring

theorem divided_vanish {A : Type} [CommRing A] [Algebra ℚ A] [NoZeroDivisors A] (l : Fin 5)
    (x y : ℕ → A) (s h : A) (hh : h ≠ 0) (hinv : s*(y 5*y 6)=1)
    (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4)
    (hr : ∀ i, familyRow i x (y 7) h = 0) : dividedRow l x y s h = 0 := by
  apply (mul_eq_zero.mp _).resolve_left hh
  rw [divided_identity l x y s h hinv hs ho]
  simp [hr]

theorem familyTail_map {A B : Type} [CommRing A] [CommRing B] (φ : A →+* B) (i : Fin 9)
    (x : ℕ → A) (z h : A) : φ (familyTail i x z h) = familyTail i (φ ∘ x) (φ z) (φ h) := by
  simp [familyTail,map_list_sum,List.map_map,Function.comp_def,apply_ite φ,mono]

theorem map_divided {A B : Type} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (φ : A →+* B) (l : Fin 5) (x y : ℕ → A) (s h : A) :
    φ (dividedRow l x y s h) = dividedRow l (φ ∘ x) (φ ∘ y) (φ s) (φ h) := by
  have hq (q : ℚ) : φ (algebraMap ℚ A q) = algebraMap ℚ B q :=
    DFunLike.congr_fun (Subsingleton.elim (φ.comp (algebraMap ℚ A)) (algebraMap ℚ B)) q
  have hb : φ ∘ boundaryInput y = boundaryInput (φ ∘ y) := by
    funext j; by_cases hj : j=4 <;> simp [boundaryInput,hj,Function.comp_def]
  have hval (p : CPoly) : φ (Cert.eval (boundaryInput y) p) = Cert.eval (boundaryInput (φ ∘ y)) p := by
    rw [← hb]; simp [Cert.eval,mono,map_list_sum,List.map_map,Function.comp_def]
  simp only [dividedRow,map_list_sum,List.map_map]
  congr 1
  apply List.map_congr_left
  intro p _
  simp only [Function.comp_apply,map_mul,familyTail_map,rowMultiplier,map_pow,hq,hval]

def directionProd (d : Direction) : ℚ := (dirNat d 1 : ℚ)*dirNat d 2
def stateNormalizer (d : Direction) (i : Fin 9) : ℚ :=
  (packedTopScale i)⁻¹ * (directionProd d)⁻¹^(positionBias i+1)*stateRatio d i

def correctionScale (d : Direction) : ℚ := stateNormalizer d 0 / liftWeight 0

set_option maxRecDepth 16000 in
-- Each comparison reads the first nonzero coefficient of the packed C1 state and boundary arrays.
set_option maxHeartbeats 1500000 in
theorem stateNormalizers (d : Direction) (i : Fin 9) :
    stateNormalizer d i = correctionScale d * liftWeight i := by
  cases d <;> fin_cases i <;> decide +kernel

theorem correctionScale_ne (d : Direction) : correctionScale d ≠ 0 := by cases d <;> decide +kernel

theorem layer_coeffs (l : Fin 5) (t : CPoly × Fin 9) (ht : t ∈ liftTerms l) :
    ∀ v ∈ t.1, v.2 < 256^5 := by
  have hb : (liftTerms l).all (fun s => s.1.all (fun v => decide (v.2 < 256^5))) = true := by
    fin_cases l <;> decide +kernel
  intro v hv
  exact of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp hb t ht) v hv)

theorem layer_at_zero {A : Type} [CommRing A] (y v : ℕ → A) (hz : y 7 = 0)
    (hv : ∀ j : Fin 4, y j = v j) (p : CPoly) (hp : ∀ t ∈ p, t.2 < 256^5) :
    Cert.eval (boundaryInput y) p = Cert.eval v (atGZero p) := by
  have h (l : CPoly) (hl : ∀ t ∈ l, t.2 < 256^5) :
      Cert.eval (boundaryInput y) l = Cert.eval v (atGZero l) := by
    induction l with
    | nil => rfl
    | cons t ts ih =>
      have htail := ih (fun r hr => hl r (.tail _ hr))
      unfold atGZero
      rw [List.filter_cons]; split
      next hm =>
        rw [eval_cons,eval_cons,htail]
        congr 2
        have hm' : t.2 < 256^4 := of_decide_eq_true hm
        rw [mono_fin _ hm',mono_fin _ hm']
        apply Finset.prod_congr rfl
        intro j _
        simp only [boundaryInput,show j.val ≠ 4 by omega,ite_false,hv]
      next hm =>
        rw [eval_cons,htail]
        have hb := hl t List.mem_cons_self
        have hd : digit t.2 4 ≠ 0 := by
          have hm' : ¬t.2 < 256^4 := by simpa using hm
          unfold digit
          rw [Nat.mod_eq_of_lt (by omega : t.2 / 256^4 < 256)]
          omega
        rw [mono_fin _ hb,Fin.prod_univ_five]
        simp [boundaryInput,hz,zero_pow hd,atGZero]
  exact h p hp

end
end QS.NineRowsGenericFibreProof
