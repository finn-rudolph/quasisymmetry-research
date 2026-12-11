module

public import QS.Proofs.NineRowsGenericFibreFiniteLift
import Mathlib.Tactic.FinCases

/-! The ordinary norm and minor of the h-divided equations vanish to the
required order at every integral radial point, conditional only on the
finite C1 coefficient and quadratic comparisons. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

variable {E : Type} [Field E]

theorem moving_slot_origin {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) (ha : m.y 0=1)
    (j : ℕ) (hj : j<7) :
    IsLocalRing.residue m.V (rawInput (m.base.comp MvPowerSeries.C) k (m.base ∘ movingPosition d) m.y j)=originLetters d j := by
  letI := m.localBase
  let ρ := IsLocalRing.residue m.V
  have hp := moving_residue m.V m.base d
  obtain ⟨hu,hv,he,hh⟩ := collision_residues m ha
  suffices H : ∀ j : Fin 7, ρ (rawInput (m.base.comp MvPowerSeries.C) k (m.base ∘ movingPosition d) m.y j)=originLetters d j from H ⟨j,hj⟩
  intro j
  fin_cases j <;> first
    | exact hp 1
    | exact hp 2
    | exact hu
    | exact hv
    | exact he
    | exact (congrArg ρ ha).trans (map_one ρ)
    | change ρ (m.base 1)=1; rw [map_one,map_one]

theorem quotient_origin_cast {A : Type} [CommRing A] [Algebra ℚ A] [IsLocalRing A] (σ : ℂ →+* A) :
    CharZero (IsLocalRing.ResidueField A) := charZero_of_injective_ringHom ((IsLocalRing.residue A).comp σ).injective

-- Scalar towers involve the valuation ring, its two quotients, and the
-- two nested quadratic algebras used to read the divided coefficients.
set_option maxHeartbeats 1000000 in
theorem ordinary_residual_root {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) [Algebra ℚ m.V]
    (hd : k.dl=1) (ha : m.y 0=1) (c : CollisionCase) (hc : c.direction=d) (hK : c=.k135 ∨ profileK k=0)
    (checked : collisionRowsChecked c) (r Z H : m.V) (n : ℕ) (hn : n≤c.pOrder)
    (hz : m.base (MvPowerSeries.X 0)=r^c.wz*Z) (hh : m.y 4=r^c.wh*H) :
    let x := collisionInput (m.base.comp MvPowerSeries.C) k Z H
    hasResidualRoot (faceQuot r n ∘ weightedInput c.wz c.wh r x) c (faceQuot r n (m.y 1)) := by
  letI := m.localBase
  let σ := m.base.comp MvPowerSeries.C
  let q := m.base ∘ movingPosition d
  let z := m.base (MvPowerSeries.X 0)
  let h := m.y 4
  let y := rawInput σ k q m.y
  let x := collisionInput σ k z h
  let φ := faceQuot r n
  let ρ := IsLocalRing.residue m.V
  letI := quotient_origin_cast σ
  let X := φ ∘ x
  have hx : weightedInput c.wz c.wh r (collisionInput σ k Z H)=x := by
    funext j; cases j with | zero => exact hz.symm | succ j => cases j with | zero => exact hh.symm | succ _ => rfl
  dsimp only
  rw [hx]
  obtain ⟨s,hs⟩ := ((m.position_units 1).mul (m.position_units 2)).exists_left_inv
  change s*(q 1*q 2)=1 at hs
  let g := σ (profileG k)
  let U := movingU g s z
  let P := movingLift c x U
  let p := P.map (splitEnd h).toRingHom
  let D := dividedQuad P y z
  have hn100 : n<100 := hn.trans_lt (by cases c <;> decide)
  have hw : 0<c.wz := by cases c <;> decide
  have hpos (j : Fin 3) : φ (q j)=(dirNat c.direction j : m.V ⧸ faceIdeal r n) := by
    rw [hc]; exact moving_mod_face m r Z c.wz n hw hn100 hz j
  have hi : φ s=algebraMap ℚ _ (directionProd c.direction)⁻¹ := by
    apply moving_inverse_mod
    rw [← hpos,← hpos,← map_mul,← map_mul,hs,map_one]
  have hU : φ U=straightU c X := movingU_mod φ c x s hi
  have hz0 : ρ z=0 := radial_residue_X m.V m.base 0
  have hu0 : ρ U=0 := by simp only [U,movingU,map_mul,map_pow,hz0,zero_pow (by decide : 3≠0),mul_zero]
  have hres := (collision_residues m ha).2.2.2
  have hJ : IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det := by
    exact actual_pivot_unit p y z h d (movingLift_origin ρ c x U hu0 hres) (moving_slot_origin m ha) hz0 hres
  have hbase (i : Fin 9) : quadRow (P.map (splitBase h).toRingHom) y z 0 i=(0,0) := by
    change quadRow ((anchor h (boundaryPivot U) _).map (splitBase h).toRingHom) y z 0 i=(0,0)
    refine (congrArg (fun a : QuadPivot m.V => quadRow a y z 0 i)
      (anchor_base h (boundaryPivot U) (finitePivot c (splitInput x)))).trans ?_
    apply boundary_quad_zero y (boundaryG g s) U z _ ha _ (movingU_three g s z)
    · exact map_one m.base
    · exact adjusted_omega σ k (q 1) (q 2) s hs
  have he (i : Fin 9) : quadRow p y z h i=(h*(D i).1,h*(D i).2) := dividedQuad_exact P y z i (hbase i)
  have hmap (i : Fin 9) (hcheck : rowCoefficientCheck c i=true ∧ quadraticCheck c i=true) :
      (φ (D i).1,φ (D i).2)=(algebraMap ℚ _ (rowFactor c i)*(rowResidual c i).1.qeval X,
                              algebraMap ℚ _ (rowFactor c i)*(rowResidual c i).2.qeval X) := by
    exact (reduced_divided_input φ σ k hd c hK q m.y hpos ha z h U hU i).trans
      (fixed_row_mod_power c x r n hn Z H hz hh i hcheck)
  have hp := end_movingLift_mod φ c x U hU
  apply actual_divided_root h r z n y p D c X m.h_nonzero m.rows he hJ
    ⟨congrArg QuadPivot.s0 hp,congrArg QuadPivot.s1 hp⟩
  · intro j
    have ht := hmap (pivotRowId j) (checked.1 j)
    have hzero : rowResidual c (pivotRowId j)=(Cert.Place.Poly.zero,Cert.Place.Poly.zero) := by fin_cases j <;> rfl
    rw [hzero] at ht
    simpa only [Cert.Place.qeval_zero,mul_zero,Prod.mk.injEq] using ht
  · intro j hj
    let i := dividingRowId j
    have ht := hmap i (checked.2 j hj)
    have hrow : rowResidual c i=c.residual j := by fin_cases j <;> rfl
    rw [hrow] at ht
    exact ⟨_,row_factor_unit c i,(Prod.mk.inj ht).1,(Prod.mk.inj ht).2⟩

end
end QS.NineRowsGenericFibreProof
