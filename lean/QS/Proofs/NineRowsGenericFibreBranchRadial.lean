module

public import QS.Proofs.NineRowsGenericFibreBranchSemantics
public import QS.Proofs.NineRowsGenericFibreBranchLength
public import QS.Proofs.NineRowsGenericFibreFamilyEquations
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Recover the radial equations on the generic four-jet. Positions are
divided by z and the homogenizer is multiplied by z in the original chart. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank TStar TStar.Grading
noncomputable section

def positionRescale {A : Type} [CommMonoid A] (z : A) (x : ℕ → A) (j : ℕ) : A :=
  if j<3 then z*x j else x j

theorem position_scale_mono {A : Type} [CommMonoid A] (z : A) (x : ℕ → A) (m : ℕ) :
    mono (positionRescale z x) m = z^(digit m 0 + digit m 1 + digit m 2)*mono x m := by
  have he : (fun j => positionRescale z x (j+3)) = fun j => x (j+3) := by
    funext j; simp [positionRescale,show ¬ j+3<3 by omega]
  rw [mono_split_prefix _ 3,mono_split_prefix x 3,he,Fin.prod_univ_three,Fin.prod_univ_three]
  simp [positionRescale,mul_pow,pow_add]
  <;> ac_rfl

theorem radial_velocity_identity {A : Type} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h : A) :
    z^velocityTarget i * familyRow i (positionRescale z x) z h = z^stateTarget i * familyRow i x 1 (z*h) := by
  unfold familyRow
  rw [← List.sum_map_mul_left,← List.sum_map_mul_left]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨_,hv,hs⟩ := packed_bounds i t ht
  let m := t.2
  let P := digit m 0+digit m 1+digit m 2
  have hp : packedState m = P+packedVelocity m := rfl
  have hz : z^velocityTarget i * z^P * z^(stateTarget i-packedState m) =
      z^stateTarget i*z^(velocityTarget i-packedVelocity m) := by
    rw [← pow_add,← pow_add,← pow_add]
    congr 1
    change packedState m ≤ stateTarget i at hs
    change packedVelocity m ≤ velocityTarget i at hv
    omega
  simp only [one_pow,mul_one,mul_pow,position_scale_mono]
  calc
    _ = (z^velocityTarget i*z^P*z^(stateTarget i-packedState m))*((t.1:A)*mono x m*h^localH i m) := by dsimp only [P,m,localH]; ring
    _ = _ := by rw [hz]; dsimp only [m,localH]; ring

def branchParams {K : Type} [Field K] (σ : ℂ →+* K) (k : Constants ℂ) (p : Fin 3 → K) (z : K) : ℕ → K
  | 0 => p 0/z
  | 1 => p 1/z
  | 2 => p 2/z
  | n+3 => σ (profileAt k (n+8))

def slopeCoordinate (b : SlopeCentre) : Fin 5 := match b with | .u => 1 | .v => 2

def slopePoint {A : Type} [CommMonoid A] (b : SlopeCentre) (x : ℕ → A) (e zi : A) : Fin 5 → A :=
  ![branchTau x^4*x 0,branchLetters b x e 4,branchLetters b x e 5,branchTau x^4*e,zi*branchHom x]

theorem slopePoint_at_centre {A : Type} [CommMonoid A] (b : SlopeCentre) (x : ℕ → A) (e zi : A) :
    slopePoint b x e zi (slopeCoordinate b)=1 := by cases b <;> rfl

theorem slope_raw_slots {K A : Type} [Field K] [CommRing A] [Algebra K A]
    (σ : ℂ →+* K) (k : Constants ℂ) (hd : k.dl=1) (p : Fin 3 → K) (z : K) (hz : z≠0)
    (b : SlopeCentre) (x : ℕ → A) (e : A)
    (hx : ∀ j, x (j+3)=algebraMap K A (branchParams σ k p z j)) :
    familySlots ((algebraMap K A).comp σ) k (algebraMap K A ∘ p) (slopePoint b x e (algebraMap K A z⁻¹)) =
    positionRescale (algebraMap K A z) (branchLetters b x e) := by
  let α := algebraMap K A
  have hpos (a : K) : α a = α z*α (a/z) := by rw [← map_mul,mul_div_cancel₀ _ hz]
  funext j
  by_cases hj : j < 8
  · suffices ∀ r : Fin 8, familySlots (α.comp σ) k (α ∘ p) (slopePoint b x e (α (z⁻¹))) r =
        positionRescale (α z) (branchLetters b x e) r from this ⟨j,hj⟩
    intro r
    fin_cases r
    · exact (hpos (p 0)).trans (congrArg (α z*·) (hx 0).symm)
    · exact (hpos (p 1)).trans (congrArg (α z*·) (hx 1).symm)
    · exact (hpos (p 2)).trans (congrArg (α z*·) (hx 2).symm)
    · rfl
    · rfl
    · rfl
    · rfl
    · change α (σ (profileAt k 7))=1
      rw [show profileAt k 7=k.dl from rfl,hd,map_one,map_one]
  · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le (show 8≤j by omega)
    rw [Nat.add_comm]
    have he := hx (n+3)
    change x (n+3+3)=α (σ (profileAt k (n+8))) at he
    simpa [familySlots,positionRescale,branchLetters,show ¬n+8<7 by omega,show ¬n+8<3 by omega,
      Nat.add_assoc,α] using he.symm

def slopeJetMap {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) : JetRing K 4 →ₐ[K] BranchT b p :=
  Ideal.Quotient.mkₐ K _

def slopeJetPoint {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) (z : K) : Fin 5 → BranchT b p :=
  let π := slopeJetMap b p
  let α : K →+* BranchT b p := algebraMap K (BranchT (K := K) b p)
  slopePoint (A := BranchT b p) b (π ∘ mixedPoint p 4) (π (jetElement p 4 (branchPivot b))) (α (z⁻¹))

private theorem scalar_inv_cancel {K A : Type} [Field K] [CommRing A] (α : K →+* A) (z : K) (hz : z≠0) (t : A) :
    α z*(α (z⁻¹)*t)=t := by rw [← mul_assoc,← map_mul,mul_inv_cancel₀ hz,map_one,one_mul]

private theorem radial_zero_of_velocity {A : Type} [CommRing A] (i : Fin 9) (x : ℕ → A) (z h t : A)
    (hz : IsUnit z) (hh : z*h=t) (hr : familyRow i x 1 t=0) :
    familyRow i (positionRescale z x) z h=0 := by
  apply (hz.pow (velocityTarget i)).mul_right_eq_zero.mp
  rw [radial_velocity_identity,hh,hr,mul_zero]

theorem branch_generic_rows {K : Type} [Field K] [CharZero K] (σ : ℂ →+* K) (k : Constants ℂ) (hd : k.dl=1)
    (p : Fin 3 → K) (z : K) (hz : z≠0) (b : SlopeCentre) (hc : ∀ i, branchSourceCheck b i=true) :
    let P : ℕ → K := branchParams σ k p z
    let α : K →+* BranchT b P := algebraMap K (BranchT b P)
    let v := slopeJetPoint b P z
    ∀ i : Fin 9, familyRow i (familySlots (α.comp σ) k (α ∘ p) v) (α z) (v 4) = 0 := by
  dsimp only
  let P := branchParams σ k p z
  let T := BranchT b P
  let π := Ideal.Quotient.mk (jetIdeal P 4 (branchJets b))
  let x := mixedPoint P 4
  let y := π ∘ x
  let e := jetElement P 4 (branchPivot b)
  let α : K →+* T := algebraMap K (BranchT (K := K) b P)
  let v := slopePoint b y (π e) (α (z⁻¹))
  have hx (j : ℕ) : y (j+3)=α (P j) := by
    simp [y,x,Function.comp_apply,mixedPoint,show ¬j+3<3 by omega]
    <;> rfl
  have hβ : π ∘ branchLetters b x e = branchLetters b y (π e) := by
    funext j; obtain h|h := lt_or_ge j 8
    · suffices ∀ j : Fin 8, π (branchLetters b x e j) = branchLetters b y (π e) j from this ⟨j,h⟩
      intro j; cases b <;> fin_cases j <;> simp [branchLetters,branchTau,y,Function.comp_apply,map_pow,map_mul]
    · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le h
      rw [Nat.add_comm 8 n]; rfl
  have hhom : π (branchHom x) = branchHom y := by simp [branchHom,branchTau,y,Function.comp_apply]
  have hh : α z*v 4=branchHom y := scalar_inv_cancel α z hz (branchHom y)
  have hu : IsUnit (α z) := (isUnit_iff_ne_zero.mpr hz).map α
  intro i
  change familyRow i (familySlots (α.comp σ) k (α ∘ p) v) (α z) (v 4)=0
  rw [slope_raw_slots σ k hd p z hz b y (π e) hx]
  have h := Ideal.Quotient.eq_zero_iff_mem.mpr (branch_rows_mem P b i (hc i))
  change π (familyRow i (branchLetters b x e) 1 (branchHom x))=0 at h
  have him := (familyRow_map (A := JetRing K 4) (B := BranchT b P) π i (branchLetters b x e) 1 (branchHom x)).symm.trans h
  rw [map_one,hβ,hhom] at him
  exact radial_zero_of_velocity i _ _ _ _ hu hh him

end
end QS.NineRowsGenericFibreProof
