module

public import QS.Proofs.NineRowsGenericFibreAxialMod
public import QS.Proofs.NineRowsGenericFibreOrdinaryRoot

/-! Apply the degree-21 split computation at the moving axial point.
The position changes by a multiple of z^100 in both scalar components. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

variable {E : Type} [Field E]

theorem axial_model_coeff {k : Constants ℂ} (m : RadialModel E k .d135) [Algebra ℚ m.V]
    (hd : k.dl=1) (ha : m.y 0=1) (hk : profileK k=0) (hg : profileG k=0)
    (r Z H v e : m.V) (hr : r≠0) (hz : m.base (MvPowerSeries.X 0)=r^2*Z) (hh : m.y 4=r^3*H)
    (i : Fin 9) (checks : rowCoefficientCheck .g135 i=true ∧ quadraticCheck .g135 i=true) :
    let σ := m.base.comp MvPowerSeries.C
    let q := m.base ∘ movingPosition .d135
    let y := rawInput σ k q m.y
    let z := m.base (MvPowerSeries.X 0)
    let x := collisionInput σ k z (m.y 4)
    let L := tangentInput y z
    let f := faceQuot r 18
    let K := axialCoeff x y z v e i
    tangentFactors (ringOps m.V) L 0*v=tangentFactors (ringOps m.V) L 1 →
    tangentFactors (ringOps m.V) L 0*e=tangentFactors (ringOps m.V) L 2 →
    (f K.1,f K.2)=(algebraMap ℚ _ (rowFactor .g135 i)*(afterH (rowResidual .g135 i).1).qeval (f ∘ x),
      algebraMap ℚ _ (rowFactor .g135 i)*(rowResidual .g135 i).2.qeval (f ∘ x)) := by
  let σ := m.base.comp MvPowerSeries.C
  let q := m.base ∘ movingPosition .d135
  let y := rawInput σ k q m.y
  let z := m.base (MvPowerSeries.X 0)
  let h := m.y 4
  let x := collisionInput σ k z h
  let L := tangentInput y z
  let P := faceQuot r 21
  let Q := m.V ⧸ faceIdeal r 21
  let B := HSplit Q (P H)
  let C := algebraMap m.V (HSplit m.V h)
  let C' := algebraMap Q B
  let f := C'.comp P
  let F := scaledTest r H h hh
  let X := F ∘ splitInput x
  dsimp only
  intro hv he
  have hC (a : m.V) : F (C a)=f a := scaled_base r H h hh a
  have hj : X 1=(⟨0,P (r^3)⟩ : B) := by
    change (⟨P 0,P (r^3*1)⟩ : B)=_; rw [map_zero,mul_one]
  have hX : X=collisionInput (f.comp σ) k (f z) (X 1) := by
    funext j; cases j with
    | zero => exact hC _
    | succ j => cases j with
      | zero => rfl
      | succ j => exact hC _
  have hpos (j : Fin 3) : f (q j)=(dirNat .d135 j:B) :=
    (congrArg C' (moving_mod_face m r Z 2 21 (by decide) (by decide) hz j)).trans (map_natCast C' _)
  have h₁ : f (q 1)=3 := hpos 1
  have h₂ : f (q 2)=5 := hpos 2
  have hG : X 6=0 := (hC _).trans ((congrArg (f.comp σ) hg).trans (map_zero _))
  have ht (j : Fin 3) : tangentFactors (ringOps B) (f ∘ L) j=tangentFactors (ringOps B) (tangentFixed (ringOps B) X) j := by
    apply tangent_fixed_congr
    · exact (hC _).symm
    · exact h₁
    · exact h₂
    all_goals exact (hC _).symm
  obtain ⟨hV,hE⟩ := tangent_fixed_value f L X v e hG ht hv he
  have hslots : ∀ j, j≠4 → j≠5 → j≠6 → F (C (y j))=fixedSlots X .g135 j := by
    intro j h4 h5 h6; rw [hC,hX]
    have ht := decoded_slots (f.comp σ) k hd .g135 (Or.inr hk) (f ∘ q) (f ∘ m.y) hpos
      ((congrArg f ha).trans (map_one f)) (f z) (X 1) j h4 h5 h6
    exact (congrFun (rawInput_hom f σ k q m.y) j).trans ht
  have hZ : X 0=(f r)^2*f Z := by
    change F (C z)=_; rw [hC,show z=r^2*Z from hz,map_mul,map_pow]
  have hH : X 1=(f r)^3*(⟨0,1⟩ : B) := by
    rw [hj]
    rw [show (f r)^3=C' (P (r^3)) from (map_pow f r 3).symm]
    change (⟨0,P (r^3)⟩ : B) = (⟨P (r^3),0⟩ : B)*⟨0,1⟩
    apply QuadraticAlgebra.ext <;> simp only [QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,mul_zero,zero_mul,mul_one,add_zero,zero_add]
  have hnil : (f r)^22=0 := by
    change (C' (P r))^22=0
    rw [← map_pow,show (P r)^22=0 from faceQuot_nil r 21,map_zero]
  apply scaled_coefficients x y z v e r H hr hh i _ _ _
  exact axial_finite_image F (splitInput x) (C ∘ y) (C v) (C e) i (f r) (f Z) ⟨0,1⟩ hZ hH hnil hG
    ((hC v).trans hV) ((hC e).trans hE) hslots checks

theorem axial_afterH {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (hg : x 6=0) (j : Fin 4) :
    (afterH (CollisionCase.g135.residual j).1).qeval x=(axialConstant j).qeval x := by
  let S := HSplit A (x 1)
  have h6 : splitInput x 6=0 := by simp [splitInput,hg]
  have he := (axial_components (splitInput x) h6 j).1
  rw [splitPoly_read] at he
  have hi := congrArg QuadraticAlgebra.im he
  change _=((⟨0,1⟩ : S)*(axialConstant j).qeval (splitInput x)).im at hi
  have hl := end_qeval x (axialConstant j)
  rw [splitEnd_apply] at hl
  simpa [S,QuadraticAlgebra.im_mul,mul_comm,← hl] using hi

end
end QS.NineRowsGenericFibreProof
