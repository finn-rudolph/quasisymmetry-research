module

public import QS.Proofs.NineRowsGenericFibreCentres
public import QS.Proofs.NineRowsGenericFibreLocalMoments
public import QS.Proofs.NineRowsGenericFibreEdgeBridge
public import QS.Proofs.NineRowsGenericFibreCollisionCentre
public import QS.Lib.NineRowsGenericFibreBlowup
import QS.Lib.CertElimUniversal

/-! M165 C6–C8, the collision chart. The nonzero radial and homogenizing
parameters give a projective point of a weighted face over the residue field. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank TStar TStar.Grading
noncomputable section

theorem RadialModel.h_residue {k : Constants ℂ} {d : Direction} (m : RadialModel k d) :
    IsLocalRing.residue m.V (m.y 4) = 0 := by
  let R := IsLocalRing.ResidueField m.V
  letI : CharZero R := charZero_of_injective_ringHom ((IsLocalRing.residue m.V).comp (m.base.comp MvPowerSeries.C)).injective
  obtain ⟨v,hv,hfull⟩ := m.full_specialization
  have hexp {A : Type} [CommMonoid A] (x : ℕ → A) : mono x (10*256^4) = (x 4)^10 := by
    rw [mono_fin _ (by decide : 10*256^4 < 256^5),Fin.prod_univ_five]
    norm_num [digit]
  have hjet (b : Centre) : (closedImage d b ℚ 4)^10=0 := by
    let π := Ideal.Quotient.mk (jetIdeal (fun _ => (0:ℚ)) b.order (closedCertificate d b).generators)
    have h : closedImage d b ℚ 4 = π (jetX ℚ b.order 2) := by cases b <;> rfl
    have he : jetX ℚ b.order 2 ^ 10 = 0 := jetX_pow ℚ b.order 2 10 (by have := centre_order b; omega)
    rw [h,← map_pow,he,map_zero]
  have he : mono (allJetPoint d) (10*256^4) = 0 := by
    rw [hexp]
    funext j
    exact hjet (centreOf j)
  have hh := transfer_monomial d v hfull (by decide : 10*256^4 ∈ Macaulay.columns closedWeights 10) he
  rw [hexp] at hh
  exact (hv 4).symm.trans (eq_zero_of_pow_eq_zero hh)

def faceZWeight (k : Constants ℂ) : ℕ := if profileK k ≠ 0 then 4 else 2
def faceHWeight (k : Constants ℂ) : ℕ := if profileK k ≠ 0 then 5 else 3

/-- M165 C6–C8, quadratic presentation and divided rows, with the
precision needed by each of the two faces. The axial root is u/h. -/
theorem collision_divided_roots (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (d : Direction) (ha : d.admissible k)
    (m : RadialModel k d) (hc : m.y 0=1) (r Z H : m.V) (hr : r≠0) (hr0 : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^faceZWeight k*Z) (hh : m.y 4=r^faceHWeight k*H) :
    let σ := m.base.comp MvPowerSeries.C
    letI : Algebra ℚ m.V := (σ.comp (algebraMap ℚ ℂ)).toAlgebra
    let c := collisionPairCase k d
    let x := collisionInput σ k Z H
    (∀ n, ∃ u, hasResidualRoot (faceQuot r (scalarOrder c n) ∘ weightedInput c.wz c.wh r x) c u) ∧
      (axialCase k=true → ∃ u, hasAxialRoot (faceQuot r 18 ∘ weightedInput 2 3 r x) u) := sorry

/-- M165, Theorem 1, C6–C8 and X89 collision_certificate.py. The two
weighted initial equations after the three pivot rows have been eliminated.
At g=k=0 the second equation uses the minor divided by h. -/
theorem collision_pivot_faces (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (d : Direction) (ha : d.admissible k)
    (m : RadialModel k d) (hc : m.y 0=1) (r Z H : m.V) (hr : r ≠ 0) (hr0 : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^faceZWeight k*Z) (hh : m.y 4=r^faceHWeight k*H) :
    let ρ := IsLocalRing.residue m.V
    let σ := ρ.comp (m.base.comp MvPowerSeries.C)
    collisionFaces d (σ (profileG k)) (σ (profileK k)) (ρ Z) (ρ H) = (0,0) := by
  let σ := m.base.comp MvPowerSeries.C
  let ρ := IsLocalRing.residue m.V
  letI : Algebra ℚ m.V := (σ.comp (algebraMap ℚ ℂ)).toAlgebra
  letI : CharZero (IsLocalRing.ResidueField m.V) := charZero_of_injective_ringHom (ρ.comp σ).injective
  let c := collisionPairCase k d
  let x := collisionInput σ k Z H
  obtain ⟨h,ha'⟩ := collision_divided_roots k hd hf d ha m hc r Z H hr hr0 hz hh
  have hx : ρ ∘ x = collisionInput (ρ.comp σ) k (ρ Z) (ρ H) := by
    funext j; cases j with | zero => rfl | succ j => cases j <;> rfl
  apply faces_of_arrays (ρ.comp σ) k d ha (ρ Z) (ρ H)
  · rw [← hx]
    exact scalar_face_at_root ρ r hr hr0 c true x (h true)
  · rw [← hx]
    cases he : axialCase k with
    | false => exact scalar_face_at_root ρ r hr hr0 c false x (h false)
    | true =>
      obtain ⟨hk,hg⟩ := of_decide_eq_true he
      have hc' : collisionPairCase k d=.g135 := by
        have hd' : d=.d135 := by simpa [Direction.admissible,hk,hg] using ha
        simp [collisionPairCase,hk,hd']
      rw [hc']
      exact axial_face_at_root ρ r hr hr0 x (show σ (profileG k)=0 from (congrArg σ hg).trans (map_zero σ)) (ha' he)

theorem exclude_collision (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (d : Direction) (ha : d.admissible k)
    (m : RadialModel k d) (hc : m.y 0=1) : False := by
  let ρ := IsLocalRing.residue m.V
  let σ := ρ.comp (m.base.comp MvPowerSeries.C)
  letI : CharZero (IsLocalRing.ResidueField m.V) := charZero_of_injective_ringHom σ.injective
  have hz : m.base (MvPowerSeries.X 0) ≠ 0 := by
    intro H
    have he := m.base_injective (H.trans (map_zero m.base).symm)
    exact radial_parameter_ne 0 (by change algebraMap RadialBase RadialK _ = 0; rw [he,map_zero])
  have hw : 0 < faceZWeight k := by unfold faceZWeight; split <;> decide
  have hv : 0 < faceHWeight k := by unfold faceHWeight; split <;> decide
  obtain ⟨r,Z,H,hr,hr0,hz',hh,hZH⟩ := weighted_chart m.V _ _ hz m.h_nonzero _ _ hw hv
    (radial_residue_X m.V m.base 0) m.h_residue
  have hZH' : ρ Z≠0 ∨ ρ H≠0 := by rcases hZH with h|h <;> simp [h]
  exact admissible_faces_exclude σ d k ha (ρ Z) (ρ H) hZH' (collision_pivot_faces k hd hf d ha m hc r Z H hr hr0 hz' hh)

end
end QS.NineRowsGenericFibreProof
