module

public import QS.Lib.ThreefoldFibreAxisResidue
import QS.Lib.ThreefoldFibreAxisExceptional
import QS.Lib.ThreefoldFibreAxisCheckExceptional
import QS.Proofs.VelocityBoundary
import QS.Lib.VelocityBoundaryRoots
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! If the nonpolar slope is one, specialize at a pole of a. A bounded
polar velocity divided by a gives an impossible isolated direction.
If it is unbounded, the straight-chart quadratic term gives 58=0. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

-- Clearing the three unit position factors and differentiating through the embedded scalar field.
set_option maxHeartbeats 700000 in
private theorem exceptional_face_slope (k : Constants ℂ) (P : InfinityPlace I) (s : Bool)
    (hP : if s then ConicCentre P 1 0 else ConicCentre P 0 1) :
    ∀ D : Derivation ℂ (positionField I) (positionField I), D (positionParam I 0)=0 →
      D (positionParam I 1*positionParam I 2)=positionParam I 1*positionParam I 2 →
      InfinityPlace.slope k I ≠ 1 := by
  intro D ht hn hs
  let B := positionField I
  let p := positionParam I
  letI : CharZero B := Algebra.charZero_of_charZero ℂ B
  have h : algebraMap ℂ B (profileG k)=12*p 0*(p 1*p 2) := by
    change 4*(algebraMap ℂ B (profileG k)/(16*p 0*p 1*p 2))/3=1 at hs
    have hp (i : Fin 3) : p i ≠ 0 := position_nonzero i
    field_simp [hp] at hs
    linear_combination hs / 4
  have H := congrArg D h
  rw [D.map_algebraMap,D.leibniz (12*p 0),D.leibniz 12,smul_eq_mul,smul_eq_mul,smul_eq_mul,smul_eq_mul,
    show D 12=0 from D.map_natCast 12,show D (p 0)=0 from ht,show D (p 1*p 2)=p 1*p 2 from hn] at H
  simp only [mul_zero,add_zero,zero_mul,zero_add] at H
  have hn0 (i : Fin 3) : p i ≠ 0 := position_nonzero i
  exact (mul_ne_zero (mul_ne_zero (by norm_num : (12:B) ≠ 0) (hn0 0)) (mul_ne_zero (hn0 1) (hn0 2))) H.symm

private theorem slope_ne_one (k : Constants ℂ) (P : InfinityPlace I) (s : Bool)
    (hP : if s then ConicCentre P 1 0 else ConicCentre P 0 1) : InfinityPlace.slope k I ≠ 1 := by
  cases s
  all_goals
    obtain ⟨D,dt,dc,dd⟩ := hP.2
    apply exceptional_face_slope k P _ hP D dt
    rw [D.leibniz,smul_eq_mul,smul_eq_mul,dc,dd]
    push_cast
    ring

private theorem direction_at_pole (k : Constants ℂ) (hr : nineRowIdeal k ≤ I)
    (P : InfinityPlace I) (h : P.ring) (hh : P.residue h=0) (w : Fin 3 → P.ring)
    (hw : ∀ j, (w j:Closure I)=(h:Closure I)*velocity I j) (w0 : w 0=1)
    (s : Bool) (wn : P.residue (w (axisIndex s))=1) : InfinityPlace.slope k I=1 := by
  let B := positionField I
  let K := IsLocalRing.ResidueField P.ring
  let f := P.residueBase
  let ρ := P.residue
  let G := f (faceG k I)
  letI : CharZero B := Algebra.charZero_of_charZero ℂ B
  letI : CharZero K := charZero_of_injective_ringHom f.injective
  obtain ⟨e,_,H⟩ := P.boundary_rows VelocityBoundary.proof k hr h hh w hw
  have hrows (i : Fin 9) : MvPolynomial.aeval ![1,ρ (w 1),ρ (w 2),ρ e,G] (boundaryForm i)=0 := by
    let v := ![ρ (w 0),ρ (w 1),ρ (w 2),ρ e,G]
    have hrow : MvPolynomial.eval₂ (algebraMap ℚ K) v (boundaryForm i)=0 :=
      (congrArg (fun m : ℚ →+* K => MvPolynomial.eval₂ m v (boundaryForm i))
        (Subsingleton.elim _ _)).trans (H i)
    simp only [v,w0,map_one] at hrow
    exact hrow
  have hs : f (InfinityPlace.slope k I) = 4*G/3 := by rw [InfinityPlace.slope,map_div₀,map_mul,map_ofNat,map_ofNat]
  apply f.injective
  rw [hs,map_one]
  rcases velocity_face_roots VelocityBoundary.proof _ _ _ _ hrows with ⟨hu,hv⟩ | ⟨hu,hv⟩
  · cases s
    · change ρ (w 1)=1 at wn; exact (zero_ne_one (hu.symm.trans wn)).elim
    · change ρ (w 2)=1 at wn; exact hv.symm.trans wn
  · cases s
    · change ρ (w 1)=1 at wn; exact hu.symm.trans wn
    · change ρ (w 2)=1 at wn; exact (zero_ne_one (hv.symm.trans wn)).elim

variable {k : Constants ℂ} {s : Bool} {δ : Derivation ℂ (FunctionField I) (FunctionField I)}
namespace AxisModel
variable (M : AxisModel I k s δ)

-- The two valuations and the relative algebraic closure use three distinct field embeddings.
set_option maxHeartbeats 1100000 in
theorem exceptional_excluded (P : InfinityPlace I) (hP : if s then ConicCentre P 1 0 else ConicCentre P 0 1)
    (hk : k.dl ≠ 0) (hs : IsDStable k I) (hδ : ∀ g, δ (toFF I g)=toFF I (D k g)) (hr : nineRowIdeal k ≤ I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2) (hu : M.U=1) : False := by
  let B := positionField I
  let E := FunctionField I
  let F := ParameterCurve (positionParam I 0)
  have hnn : M.n ≠ 0 := fun h => position_nonzero (axisIndex s) (M.hn.symm.trans (congrArg Subtype.val h))
  have hu' : -2*(M.θ M.n/M.n)=1 := by
    rw [M.hl,mul_div_cancel_right₀ _ hnn]
    exact Subtype.val_injective (p := fun z => z ∈ F) hu
  obtain ⟨c,hc⟩ := exceptional_of_axis_slope _ _ (time_transcendental ht) M.n M.hn hnn M.θ M.θt hu'
  have ha := exceptional_axis_transcendental k hk hs ht hb P s hP
    (IntermediateField.mem_bot.mpr ⟨c,congrArg Subtype.val hc⟩)
  obtain ⟨V,hB,hN⟩ := exists_pole (incl I) _ ha
  let Q : InfinityPlace I := ⟨V,hB,0,hN⟩
  let v := velocity I (freeIndex s)
  let a := velocity I 0
  change a ∉ V at hN
  have an : a ≠ 0 := fun h => hN (h ▸ V.zero_mem)
  have hin := V.inv_mem_nonunits_iff.mpr (Or.inr hN)
  let h : Q.ring := ⟨_,V.nonunits_subset hin⟩
  have hh : Q.residue h=0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp hin)
  have h1 : (h:Closure I)*a=1 := inv_mul_cancel₀ an
  by_cases hz : (h:Closure I)*v ∈ V
  · let z : Q.ring := ⟨_,hz⟩
    let n : Q.ring := 1+h*Q.baseMap M.u₀
    have nq : Q.residue n=1 := by simp only [n,map_add,map_one,map_mul,hh,zero_mul,add_zero]
    have hn : (n:Closure I)=(h:Closure I)*velocity I (axisIndex s) := by
      have H := M.velocity_eq
      change planeVelocity I (axisIndex s)=(M.U:E)*planeVelocity I 0+M.u₀ at H
      rw [hu] at H
      change (1:Closure I)+(h:Closure I)*incl I (M.u₀:E)=(h:Closure I)*incl I _
      rw [H,map_add,map_mul,show incl I (((1:B):E))=1 from map_one _,one_mul,mul_add,h1]
    let w : Fin 3 → Q.ring := if s then ![1,z,n] else ![1,n,z]
    apply slope_ne_one k P s hP
    apply direction_at_pole k hr Q h hh w _ (by cases s <;> rfl) s (by cases s <;> exact nq)
    intro i
    cases s <;> fin_cases i <;> first | exact h1.symm | exact hn | rfl
  · have v' : (h:Closure I)*v ≠ 0 := fun e => hz (e ▸ V.zero_mem)
    have nn := V.inv_mem_nonunits_iff.mpr (Or.inr hz)
    let q : Q.ring := ⟨_,V.nonunits_subset nn⟩
    let x := q*h
    have qe : Q.residue q=0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp nn)
    have qn : q ≠ 0 := fun e => (inv_ne_zero v') (congrArg Subtype.val e)
    have qx : (q:Closure I)=(x:Closure I)*a := by change _ = ((q:Closure I)*h)*a; rw [mul_assoc,h1,mul_one]
    have xv : (x:Closure I)*v=1 := by change (((h:Closure I)*v)⁻¹*h)*v=1; rw [mul_assoc,inv_mul_cancel₀ v']
    have H := M.initial_equation Q hδ hr .exceptional (axis_exceptional_check s) q 1 h x q qe qn (mul_one _) rfl
      qx xv (fun _ => ⟨hu,hh⟩)
    rw [M.head_exceptional,map_one,one_pow,mul_one] at H
    letI : CharZero B := Algebra.charZero_of_charZero ℂ B
    letI : CharZero (IsLocalRing.ResidueField Q.ring) := charZero_of_injective_ringHom Q.residueBase.injective
    have hp (i : Fin 3) := (map_ne_zero Q.residueBase).mpr (position_nonzero (I := I) i)
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (pow_ne_zero _ (hp 0)) (hp 1)) (hp 2)) (by norm_num)) H

end AxisModel
end
end QS.ThreefoldFibreProof
