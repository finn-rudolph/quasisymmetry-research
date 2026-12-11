module

public import QS.Proofs.NineRowsGenericFibreAxialModel
public import QS.Proofs.NineRowsGenericFibreAxialDivision
public import QS.Proofs.NineRowsGenericFibreCollisionCentre

/-! The explicit second h layer on the moving axis gives a common root
after both divisions. The tangent and scaled comparisons apply to the actual C1 rows. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar TStar.Grading
noncomputable section

variable {E : Type} [Field E]

/-- M165 C7 and C8 on the high-contact branch. Lift the three pivot rows
on the moving base using the exact first layer at g=K=0 and match the four
remaining twice-divided constants and once-divided linear coefficients. -/
theorem deep_axial_lift (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (hg : profileG k=0)
    (hk : profileK k=0) (m : RadialModel E k .d135) (ha : m.y 0=1) [Algebra ℚ m.V]
    (r Z H : m.V) (hr : r≠0) (hr₀ : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^2*Z) (hh : m.y 4=r^3*H) (hdeep : ¬m.y 4 ∣ r^6)
    (checked : collisionRowsChecked .g135) :
    let σ := m.base.comp MvPowerSeries.C
    let z := m.base (MvPowerSeries.X 0)
    let h := m.y 4
    let y := rawInput σ k (m.base ∘ movingPosition .d135) m.y
    let π := faceQuot r 18
    let X := π ∘ weightedInput 2 3 r (collisionInput σ k Z H)
    ∃ (p : QuadPivot m.V) (a b : Fin 9 → m.V),
      p.map (IsLocalRing.residue m.V)=originPivot _ ∧
      (∀ i, quadRow p y z h i=(h^2*a i,h*b i)) ∧
      (h^2 ∣ p.s0 ∧ h ∣ p.s1) ∧
      (∀ j, π (a (pivotRowId j))=0 ∧ π (b (pivotRowId j))=0) ∧
      (∀ j, ∃ s, IsUnit s ∧ π (a (dividingRowId j))=s*(axialConstant j).qeval X ∧
        π (b (dividingRowId j))=s*(axialLinear j).qeval X) := by
  let σ := m.base.comp MvPowerSeries.C
  let q := m.base ∘ movingPosition .d135
  let y := rawInput σ k q m.y
  let z := m.base (MvPowerSeries.X 0)
  let h := m.y 4
  let x := collisionInput σ k z h
  let L := tangentInput y z
  let T := tangentFactors (ringOps m.V) L
  let π := faceQuot r 18
  have h40 : IsUnit (algebraMap ℚ m.V 40) := (isUnit_iff_ne_zero.mpr (by norm_num : (40:ℚ)≠0)).map _
  have ht : IsUnit (T 0) := h40.mul ((m.position_units 1).mul (m.position_units 2))
  obtain ⟨a₀,hi⟩ := ht.exists_left_inv
  let v := a₀*T 1
  let e := a₀*T 2
  have hvel (j : Fin 3) : T 0*(a₀*T j)=T j := by rw [← mul_assoc,mul_comm (T 0),hi,one_mul]
  let P := layeredPivot x v e
  let p := P.map (splitEnd h).toRingHom
  let A (i : Fin 9) := (axialCoeff x y z v e i).1
  let B (i : Fin 9) := (axialCoeff x y z v e i).2
  have hy0 : y 0=1 := map_one m.base
  have hy7 : y 7=1 := (congrArg σ hd).trans (map_one σ)
  have hF : k.omF=4 := sub_eq_zero.mp hg
  have hy12 : y 12=4 := (congrArg σ hF).trans (map_ofNat σ 4)
  have hK : k.lFG=(-2)*k.omG := by
    change 2*k.lFG+k.omF*k.omG=0 at hk
    rw [hF] at hk; linear_combination (1/2:ℂ)*hk
  have hy15 : y 15=(-2)*y 13 := (congrArg σ hK).trans (by simp only [map_mul,map_neg,map_ofNat]; rfl)
  have hres : IsLocalRing.residue m.V h=0 := (collision_residues m ha).2.2.2
  have heq : weightedInput 2 3 r (collisionInput σ k Z H)=x := by
    funext j; cases j with | zero => exact hz.symm | succ j => cases j with | zero => exact hh.symm | succ _ => rfl
  have hzero : (π ∘ x) 6=0 := (congrArg (π.comp σ) hg).trans (map_zero _)
  dsimp only
  refine ⟨p,A,B,layered_origin _ x v e hres,(fun i => layered_row_exact x y z v e hy0 ha hy7 hy12 hy15 ht (hvel 1) (hvel 2) i),
    layered_s x v e,?_,?_⟩
  · intro j
    have H := axial_model_coeff m hd ha hk hg r Z H v e hr hz hh (pivotRowId j) (checked.1 j) (hvel 1) (hvel 2)
    have hrow : rowResidual .g135 (pivotRowId j)=(Cert.Place.Poly.zero,Cert.Place.Poly.zero) := by fin_cases j <;> rfl
    rw [hrow] at H
    have hzA (X : ℕ → m.V ⧸ faceIdeal r 18) : (afterH Cert.Place.Poly.zero).qeval X=0 := Cert.Place.qeval_empty _ rfl
    simpa only [hzA,Cert.Place.qeval_zero,mul_zero,Prod.mk.injEq] using H
  · intro j
    let i := dividingRowId j
    have H := axial_model_coeff m hd ha hk hg r Z H v e hr hz hh i (checked.2 j (Or.inl (by decide))) (hvel 1) (hvel 2)
    have hrow : rowResidual .g135 i=CollisionCase.g135.residual j := by fin_cases j <;> rfl
    change (π (A i),π (B i))=(_,_) at H
    rw [hrow,axial_afterH (π ∘ x) hzero j,← (axial_components (π ∘ x) hzero j).2.symm] at H
    rw [heq]
    exact ⟨_,row_factor_unit .g135 i,(Prod.mk.inj H).1,(Prod.mk.inj H).2⟩

theorem deep_axial_root (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (hg : profileG k=0)
    (hk : profileK k=0) (m : RadialModel E k .d135) (ha : m.y 0=1) [Algebra ℚ m.V]
    (r Z H : m.V) (hr : r≠0) (hr₀ : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^2*Z) (hh : m.y 4=r^3*H) (hdeep : ¬m.y 4 ∣ r^6)
    (checked : collisionRowsChecked .g135) :
    let σ := m.base.comp MvPowerSeries.C
    ∃ u, hasAxialRoot (faceQuot r 18 ∘ weightedInput 2 3 r (collisionInput σ k Z H)) u := by
  letI := m.localBase
  obtain ⟨p,a,b,ho,he,hs,hp,hR⟩ := deep_axial_lift k hd hf hg hk m ha r Z H hr hr₀ hz hh hdeep checked
  let σ := m.base.comp MvPowerSeries.C
  letI := quotient_origin_cast σ
  have hJ := actual_pivot_unit p _ _ _ .d135 ho (moving_slot_origin m ha) (radial_residue_X m.V m.base 0)
    (collision_residues m ha).2.2.2
  exact axial_root_of_pivot p _ _ _ r 18 _ a b m.h_nonzero m.rows he hs hJ hp hR

end
end QS.NineRowsGenericFibreProof
