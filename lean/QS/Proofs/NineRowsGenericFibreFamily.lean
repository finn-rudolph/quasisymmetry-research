module

public import QS.Proofs.NineRowsGenericFibreDividedState
public import QS.Proofs.NineRowsGenericFibreSpecialize
import Mathlib.Tactic.FinCases

/-! Specializing the corrected C1 family in a general rational algebra.
The open model has a nonzero homogenizer. The identities remain valid in
residue algebras, where this element may be nilpotent. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def correctedAt {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (s h : A) : Prop :=
  (∀ i, familyRow i x (y 7) h = 0) ∧ ∀ l, dividedRow l x y s h = 0

theorem corrected_map {A B : Type} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (φ : A →+* B) {x y : ℕ → A} {s h : A} (hp : correctedAt x y s h) :
    correctedAt (φ ∘ x) (φ ∘ y) (φ s) (φ h) := by
  constructor
  · intro i
    exact (familyRow_map φ i x (y 7) h).symm.trans ((congrArg φ (hp.1 i)).trans (map_zero φ))
  · intro l
    exact (map_divided φ l x y s h).symm.trans ((congrArg φ (hp.2 l)).trans (map_zero φ))

theorem corrected_state {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (x y : ℕ → A) (s h : A)
    (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4)
    (hz : y 7=0) (hc : y 5 = (dirNat d 1 : A)) (hd : y 6 = (dirNat d 2 : A))
    (hinv : s*(y 5*y 6)=1) (hp : correctedAt x y s h) :
    ∀ p ∈ d.full, Cert.eval (withH y h) p.2 = 0 := by
  have hs' : s = algebraMap ℚ A (directionProd d)⁻¹ := by
    have he := dir_inv d (A := A)
    rw [← hc,← hd] at he
    calc
      s = s*(algebraMap ℚ A (directionProd d)⁻¹*(y 5*y 6)) := by rw [he,mul_one]
      _ = _ := by rw [mul_left_comm,hinv,mul_one]
  have hnormal : IsUnit (algebraMap ℚ A (correctionScale d)) :=
    (isUnit_iff_ne_zero.mpr (correctionScale_ne d)).map _
  have h9 (i : Fin 9) : Cert.eval (withH y h) (d.fullAt i) = 0 := by
    have h1 : familyRow i x 0 h = 0 := hz ▸ hp.1 i
    have he := normalized_state d i x y h hs hc hd
    rw [h1,mul_zero] at he
    have hw : (liftWeight i : ℚ) ≠ 0 := by fin_cases i <;> decide
    have hu : IsUnit (liftWeight i : A) := by simpa only [map_intCast] using (isUnit_iff_ne_zero.mpr hw).map (algebraMap ℚ A)
    exact (hnormal.mul hu).mul_right_eq_zero.mp he.symm
  have h5 (l : Fin 5) : Cert.eval (withH y h) (d.fullAt (9+l.val)) = 0 := by
    have he := divided_state d l x y h hs ho hz hc hd
    rw [← hs',hp.2 l] at he
    have hw : (liftHead l : ℚ) ≠ 0 := by fin_cases l <;> decide
    have hu : IsUnit (liftHead l : A) := by simpa only [map_intCast] using (isUnit_iff_ne_zero.mpr hw).map (algebraMap ℚ A)
    exact (hnormal.mul hu).mul_right_eq_zero.mp he.symm
  intro p hmem
  obtain ⟨j,hj,rfl⟩ := List.getElem_of_mem hmem
  have hget : d.full[j].2 = d.fullAt j := by simp [Direction.fullAt,List.getD,hj]
  rw [hget]
  by_cases hj9 : j < 9
  · exact h9 ⟨j,hj9⟩
  · have hj14 : j < 14 := d.full_length ▸ hj
    have he : j = 9+(j-9) := by omega
    exact (congrArg (fun n => Cert.eval (withH y h) (d.fullAt n)) he).trans (h5 ⟨j-9,by omega⟩)

def familyParams {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (v : Fin 5 → A) (c d s z : A) (j : ℕ) : A :=
  if hj : j<8 then ![v 0,v 1,v 2,v 3,algebraMap ℚ A (1/16)*(σ k.omF-4)*s,c,d,z] ⟨j,hj⟩ else 0

def velocities {A : Type} [CommRing A] (y : Fin 5 → A) : Fin 5 → A := ![y 0,y 1,y 2,y 3^2,y 4]

theorem params_omega {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (v : Fin 5 → A) (c d s z : A) (hinv : s*(c*d) = 1) :
    let y := familyParams σ k v c d s z
    σ k.omF = 4+16*y 5*y 6*y 4 := by
  change _ = 4+16*c*d*(algebraMap ℚ A (1/16)*(σ k.omF-4)*s)
  have he : (16 : A)*algebraMap ℚ A (1/16) = 1 := by
    have h := congrArg (algebraMap ℚ A) (by norm_num : (16:ℚ)*(1/16)=1)
    simpa only [map_mul,map_ofNat,map_one] using h
  calc
    _ = 4 + (16*algebraMap ℚ A (1/16))*(s*(c*d))*(σ k.omF-4) := by rw [he,hinv]; ring
    _ = _ := by ring

theorem moving_residue {E : Type} [Field E] (V : ValuationSubring E) (f : RadialBase →+* V)
    [IsLocalHom f] (d : Direction) (j : Fin 3) :
    IsLocalRing.residue V (f (movingPosition d j)) = (dirNat d j : IsLocalRing.ResidueField V) := by
  have h0 := radial_residue_X V f 0
  fin_cases j
  · cases d <;> simp [movingPosition,dirNat]
  · simp [movingPosition,map_add,map_mul,map_pow,h0]
  · simp [movingPosition,map_add,map_mul,map_pow,h0]

end
end QS.NineRowsGenericFibreProof
