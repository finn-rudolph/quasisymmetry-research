module

public import QS.Proofs.NineRowsGenericFibreOrdinaryRoot
public import QS.Proofs.NineRowsGenericFibreAxialDivision
public import QS.Proofs.NineRowsGenericFibreCollisionCentre

/-! The remaining high-contact input is the second h layer on the moving
axis. The Jacobian and both cancellations are independent of its computation. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar TStar.Grading
noncomputable section

/-- M165 C7 and C8 on the high-contact branch. Lift the three pivot rows
on the moving base using the exact first layer at g=K=0 and match the four
remaining twice-divided constants and once-divided linear coefficients. -/
theorem deep_axial_lift (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (hg : profileG k=0)
    (hk : profileK k=0) (m : RadialModel k .d135) (ha : m.y 0=1) [Algebra ℚ m.V]
    (r Z H : m.V) (hr : r≠0) (hr₀ : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^2*Z) (hh : m.y 4=r^3*H) (hdeep : ¬m.y 4 ∣ r^6) :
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
        π (b (dividingRowId j))=s*(axialLinear j).qeval X) := sorry

theorem deep_axial_root (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (hg : profileG k=0)
    (hk : profileK k=0) (m : RadialModel k .d135) (ha : m.y 0=1) [Algebra ℚ m.V]
    (r Z H : m.V) (hr : r≠0) (hr₀ : IsLocalRing.residue m.V r=0)
    (hz : m.base (MvPowerSeries.X 0)=r^2*Z) (hh : m.y 4=r^3*H) (hdeep : ¬m.y 4 ∣ r^6) :
    let σ := m.base.comp MvPowerSeries.C
    ∃ u, hasAxialRoot (faceQuot r 18 ∘ weightedInput 2 3 r (collisionInput σ k Z H)) u := by
  obtain ⟨p,a,b,ho,he,hs,hp,hR⟩ := deep_axial_lift k hd hf hg hk m ha r Z H hr hr₀ hz hh hdeep
  let σ := m.base.comp MvPowerSeries.C
  letI := quotient_origin_cast σ
  have hJ := actual_pivot_unit p _ _ _ .d135 ho (moving_slot_origin m ha) (radial_residue_X m.V m.base 0)
    (collision_residues m ha).2.2.2
  exact axial_root_of_pivot p _ _ _ r 18 _ a b m.h_nonzero m.rows he hs hJ hp hR

end
end QS.NineRowsGenericFibreProof
