module

public import QS.Proofs.NineRowsGenericFibreFamily
public import QS.Proofs.NineRowsGenericFibreHyper
public import QS.Proofs.NineRowsGenericFibreC3
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

/-! Every radial point specializes to the corrected closed fibre and has
a unit among a,u,v. The certified hyperplane minors exclude the other
projective coordinates from forming a point by themselves. -/

public section
namespace QS.NineRowsGenericFibreProof
open TStar TStar.Grading Cert
noncomputable section

variable {E : Type} [Field E]

theorem RadialModel.position_units {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) (j : Fin 3) :
    IsUnit (m.base (movingPosition d j)) := by
  letI := m.localBase
  let ρ := IsLocalRing.residue m.V
  let c := ρ.comp (m.base.comp MvPowerSeries.C)
  letI : CharZero (IsLocalRing.ResidueField m.V) := charZero_of_injective_ringHom c.injective
  rw [← IsLocalRing.residue_ne_zero_iff_isUnit,moving_residue]
  have hn : dirNat d j ≠ 0 := by cases d <;> fin_cases j <;> decide
  exact Nat.cast_ne_zero.mpr hn

theorem RadialModel.full_specialization {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) :
    ∃ v : ℕ → IsLocalRing.ResidueField m.V, (∀ j : Fin 5, v j = IsLocalRing.residue m.V (velocities m.y j)) ∧
      ∀ p ∈ d.full, Cert.eval v p.2 = 0 := by
  letI := m.localBase
  let V := m.V
  let K := IsLocalRing.ResidueField V
  let ρ := IsLocalRing.residue V
  let σ := m.base.comp MvPowerSeries.C
  letI : Algebra ℚ V := (σ.comp (algebraMap ℚ ℂ)).toAlgebra
  letI : CharZero K := charZero_of_injective_ringHom (ρ.comp σ).injective
  let p := m.base ∘ movingPosition d
  let z := m.base (MvPowerSeries.X 0)
  let h := m.y 4
  have hp : IsUnit (p 1*p 2) := (m.position_units 1).mul (m.position_units 2)
  obtain ⟨s,hinv⟩ := hp.exists_left_inv
  let y := familyParams σ k (velocities m.y) (p 1) (p 2) s z
  let x := rawInput σ k p m.y
  have h1 : p 0 = 1 := by change m.base 1 = 1; exact map_one _
  have htop (j : Fin 7) : x j = topSlot y j := by
    fin_cases j <;> first | exact h1 | rfl
  have hom : x 12 = 4+16*y 5*y 6*y 4 := params_omega _ _ _ _ _ _ _ hinv
  have hreg : correctedAt x y s h :=
    ⟨m.rows,fun l => divided_vanish l x y s h m.h_nonzero hinv htop hom m.rows⟩
  have htop' (j : Fin 7) : (ρ ∘ x) j = topSlot (ρ ∘ y) j := by
    rw [Function.comp_apply,htop]
    fin_cases j <;> simp [topSlot,Matrix.cons_val]
  have hom' : (ρ ∘ x) 12 = 4+16*(ρ ∘ y) 5*(ρ ∘ y) 6*(ρ ∘ y) 4 := by simp only [Function.comp_apply,hom,map_add,map_mul,map_ofNat]
  have hinv' : ρ s*((ρ ∘ y) 5*(ρ ∘ y) 6)=1 := by
    change ρ s*(ρ (p 1)*ρ (p 2))=1
    rw [← map_mul,← map_mul,hinv,map_one]
  let v := withH (ρ ∘ y) (ρ h)
  refine ⟨v,?_,corrected_state d _ _ _ _ htop' hom' (radial_residue_X V m.base 0)
    (moving_residue V m.base d 1) (moving_residue V m.base d 2) hinv' (corrected_map ρ hreg)⟩
  intro j; fin_cases j <;> rfl

theorem hyper_no_point {K : Type} [Field K] [CharZero K] (d : Direction) (x : ℕ → K)
    (hx : ∀ p ∈ d.full, Cert.eval x p.2 = 0) (h0 : x 0 = 0) (h1 : x 1 = 0) (h2 : x 2 = 0) :
    x 3 = 0 ∧ x 4 = 0 := by
  let y (j : ℕ) := x (j+1)
  have he : hyperPoint y = x := funext fun j => by
    cases j with
    | zero => simp [hyperPoint,y,h0,h1,h2]
    | succ j => simp [hyperPoint,y]
  have hy := hyper_of_full d y (he ▸ hx)
  have ht {m : ℕ} (hm : m ∈ Macaulay.columns [1,1,2,1] 10) := c3_hyper_vanish d y hy 10 (.inl rfl) hm
  have e := ht (by decide : 5*256^2 ∈ Macaulay.columns [1,1,2,1] 10)
  have h := ht (by decide : 10*256^3 ∈ Macaulay.columns [1,1,2,1] 10)
  rw [mono_fin _ (by decide : 5*256^2 < 256^4),Fin.prod_univ_four] at e
  rw [mono_fin _ (by decide : 10*256^3 < 256^4),Fin.prod_univ_four] at h
  norm_num [digit,y] at e h
  exact ⟨e,h⟩

theorem RadialModel.some_unit {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) :
    ∃ j : Fin 3, IsUnit (m.y (j.castLE (by decide : 3 ≤ 5))) := by
  let V := m.V
  let K := IsLocalRing.ResidueField V
  let ρ := IsLocalRing.residue V
  letI : CharZero K := charZero_of_injective_ringHom (ρ.comp (m.base.comp MvPowerSeries.C)).injective
  obtain ⟨v,hv,hfull⟩ := m.full_specialization
  by_contra! hall
  have hn (j : Fin 3) : ρ (m.y (j.castLE (by decide : 3 ≤ 5))) = 0 :=
    not_ne_iff.mp (mt (IsLocalRing.residue_ne_zero_iff_isUnit _).mp (hall j))
  have h0 : v 0=0 := (hv 0).trans (hn 0)
  have h1 : v 1=0 := (hv 1).trans (hn 1)
  have h2 : v 2=0 := (hv 2).trans (hn 2)
  obtain ⟨h3,h4⟩ := hyper_no_point d v hfull h0 h1 h2
  obtain ⟨j,hj⟩ := m.unit_coord
  have H : ρ (m.y j)=1 := hj ▸ map_one ρ
  fin_cases j
  · exact zero_ne_one ((hn 0).symm.trans H)
  · exact zero_ne_one ((hn 1).symm.trans H)
  · exact zero_ne_one ((hn 2).symm.trans H)
  · have hh := (hv 3).symm.trans h3
    change ρ ((m.y 3)^2) = 0 at hh
    change ρ (m.y 3) = 1 at H
    rw [map_pow,H,one_pow] at hh
    exact one_ne_zero hh
  · exact zero_ne_one (((hv 4).symm.trans h4).symm.trans H)

end
end QS.NineRowsGenericFibreProof
