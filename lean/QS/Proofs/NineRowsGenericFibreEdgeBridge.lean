module

public import QS.Proofs.NineRowsGenericFibreNormChecks
public import QS.Proofs.NineRowsGenericFibreAxialScalar
public import QS.Lib.NineRowsGenericFibreFaceQuotient

/-! Interpreting the checked finite norm and minor scans at an actual
quadratic root in the quotient by the next power of the radial element. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def hasResidualRoot {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (u : A) : Prop :=
  u*u=(c.pivot 4).qeval x+(c.pivot 5).qeval x*u ∧
    ∀ j, (c.residual j).1.qeval x+(c.residual j).2.qeval x*u=0

def hasAxialRoot {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (u : A) : Prop :=
  ∀ j, (axialConstant j).qeval x+(axialLinear j).qeval x*u=0

theorem scalar_face_weight (c : CollisionCase) (n : Bool) (t : ℤ × ℕ) (ht : t ∈ (facePoly c n false).num) :
    faceWeight c.wz c.wh t.2=scalarOrder c n := by
  have h : ((facePoly c n false).num.all fun s => faceWeight c.wz c.wh s.2 == scalarOrder c n)=true := by
    cases c <;> cases n <;> decide +kernel
  exact beq_iff_eq.mp (List.all_eq_true.mp h t ht)

theorem scalar_face_at_root {A B : Type} [CommRing A] [IsDomain A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (ρ : A →+* B) (r : A) (hr : r≠0) (hρ : ρ r=0) (c : CollisionCase) (n : Bool) (x : ℕ → A)
    (hu : ∃ u, hasResidualRoot (faceQuot r (scalarOrder c n) ∘ weightedInput c.wz c.wh r x) c u) :
    (facePoly c n false).qeval (ρ ∘ x)=0 := by
  let α := faceQuot r (scalarOrder c n)
  let X := α ∘ weightedInput c.wz c.wh r x
  obtain ⟨u,hq,hv⟩ := hu
  have H := matchesPoly_sound X (scalarProgram_read X c n (faceQuot_cut r c.wz c.wh _ x)) (scalar_checked c n)
  apply homogeneous_face_zero ρ r hr hρ c.wz c.wh (scalarOrder c n) x _ (scalar_face_weight c n)
  exact H.symm.trans (scalar_zero_of_root c n _ _ u _ _ hq hv)

theorem axial_face_at_root {A B : Type} [CommRing A] [IsDomain A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (ρ : A →+* B) (r : A) (hr : r≠0) (hρ : ρ r=0) (x : ℕ → A) (hx : x 6=0)
    (hu : ∃ u, hasAxialRoot (faceQuot r 18 ∘ weightedInput 2 3 r x) u) :
    edgeMinorAxial.qeval (ρ ∘ x)=0 := by
  let X := faceQuot r 18 ∘ weightedInput 2 3 r x
  obtain ⟨u,hu⟩ := hu
  have H := matchesPoly_sound X (axialProgram_read X (faceQuot_cut r 2 3 18 x)) axial_scalar_check
  rw [← axial_edge_read _ (show (ρ ∘ x) 6=0 from (congrArg ρ hx).trans (map_zero ρ))]
  have hw : (axialEdge.num.all fun t => faceWeight 2 3 t.2 == 18)=true := by decide +kernel
  apply homogeneous_face_zero ρ r hr hρ 2 3 18 x _ (fun t ht => beq_iff_eq.mp (List.all_eq_true.mp hw t ht))
  exact H.symm.trans (axial_scalar_zero u _ _ hu)

def axialCase (k : Constants ℂ) : Bool := decide (profileK k=0 ∧ profileG k=0)

theorem faces_of_arrays {B : Type} [Field B] [CharZero B] (σ : ℂ →+* B) (k : Constants ℂ)
    (d : Direction) (ha : d.admissible k) (Z H : B) :
    let c := collisionPairCase k d
    let x := collisionInput σ k Z H
    (facePoly c true false).qeval x=0 → (facePoly c false (axialCase k)).qeval x=0 →
    collisionFaces d (σ (profileG k)) (σ (profileK k)) Z H=(0,0) := by
  classical
  dsimp only
  intro hp hq
  let c := collisionPairCase k d
  let x := collisionInput σ k Z H
  have hax : axialCase k=true → c=.g135 ∧ false=false := by
    intro e
    obtain ⟨hk,hg⟩ := of_decide_eq_true e
    have hd : d=.d135 := by simpa [Direction.admissible,hk,hg] using ha
    simp [c,collisionPairCase,hk,hd]
  have h (n a : Bool) (ha' : a=true → c=.g135 ∧ n=false)
      (hh : (facePoly c n a).qeval x=0) : edgeValue x c n a=0 := by
    rw [face_poly_value x c n a ha'] at hh
    have hn : (if n then c.normScale else c.minorScale) ≠ 0 := by
      cases n <;> first | exact (collision_positive c).2.2.2 | exact (collision_positive c).2.2.1
    exact (mul_eq_zero.mp hh).resolve_left ((map_ne_zero _).mpr hn)
  have hP := h true false (by intro hf; cases hf) hp
  have hQ := h false (axialCase k) hax hq
  have hpair : (edgeValue x c true false,edgeValue x c false (axialCase k))=(0,0) := Prod.ext hP hQ
  have hgx : x 6=σ (profileG k) := rfl
  have hkx : x 9=σ (profileK k) := rfl
  by_cases hk : profileK k=0
  · by_cases hg : profileG k=0
    · have hd : d=.d135 := by simpa [Direction.admissible,hk,hg] using ha
      subst d
      simpa [collisionFaces,edgeValue,c,collisionPairCase,hk,hg,hgx,hkx,axialCase,x,collisionInput,profileLetter,CollisionCase.direction]
        using hpair
    · cases d <;>
        simpa [collisionFaces,edgeValue,c,collisionPairCase,hk,hg,(map_ne_zero σ).mpr hg,hgx,hkx,axialCase,x,
          collisionInput,profileLetter,CollisionCase.direction] using hpair
  · simpa [collisionFaces,edgeValue,c,collisionPairCase,hk,(map_ne_zero σ).mpr hk,hgx,hkx,axialCase,x,
      collisionInput,profileLetter] using hpair

end
end QS.NineRowsGenericFibreProof
