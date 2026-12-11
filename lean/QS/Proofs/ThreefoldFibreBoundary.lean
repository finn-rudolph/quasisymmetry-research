module

public import QS.Lib.ThreefoldFibreConicFlow
import QS.Lib.VelocityBoundaryRoots
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! M148 Prop. 1. The differential on the boundary, the two conic
equations and the logarithmic obstruction give the three conic sections. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

/-- M148 Prop. 1(i–ii). On the generic boundary component the field hD is
regular and tangent to its defining prime. Its residue field is algebraic
over the function field of the position surface. -/
theorem conic_chart_has_flow (k : Constants ℂ) (hs : IsDStable k I)
    (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (h : P.ring) (x : Fin 3 → P.ring) (e : P.ring)
    (hh : P.residue h = 0) (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (he : (e : Closure I) = (h : Closure I)^2*incl I (toFF I (coord .eta)))
    (ha : P.residue (x 0) = 0) (hunit : ∃ j, x j = 1) : P.HasConicFlow x e :=
  conic_flow k hs ht hb hdim P h x e hh hx he ha hunit

private theorem negate_centre (P : InfinityPlace I) (u v : ℤ) (H : ConicCentre P u v) :
    ConicCentre P (-u) (-v) := by
  obtain ⟨⟨h,x,hh,hx,ha,hu,hv⟩,D,ht,hc,hd⟩ := H
  refine ⟨⟨-h,fun j => -x j,by simp [hh],fun j => ?_,by simp [ha],by simp [hu],by simp [hv]⟩,
    -D,by simp [ht],by simp [hc],by simp [hd]⟩
  change -(x _ : Closure I) = -(h : Closure I)*_
  rw [hx,neg_mul]

-- The two local scalar towers are unfolded when moving the rational face
-- to the residue field and restricting the induced derivation.
set_option maxHeartbeats 1200000 in
theorem conic_centres (hv : VelocityBoundary) (k : Constants ℂ) (hs : IsDStable k I)
    (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hdim : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (hn : ¬ P.InAChart) :
    ConicCentre P 1 (-1) ∨ ConicCentre P 0 1 ∨ ConicCentre P 1 0 := by
  let L := IsLocalRing.ResidueField P.ring
  let T := TimeField I
  letI : Algebra T L := P.residueTime.toAlgebra
  letI : CharZero T := Algebra.charZero_of_charZero ℂ T
  letI : CharZero L := Algebra.charZero_of_charZero T L
  obtain ⟨h,x,hh,hx,j,hj⟩ := P.exists_chart
  have ha : P.residue (x 0) = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr
    (fun hu => hn (P.inAChart_of_unit h x hh hx hu))
  obtain ⟨e,he,heqs⟩ := P.boundary_rows hv k hr h hh x hx
  let u := P.residue (x 1)
  let v := P.residue (x 2)
  let E := P.residue e
  let G := P.residue (P.baseMap (faceG k I))
  let c := P.residueBase (positionParam I 1)
  let d := P.residueBase (positionParam I 2)
  have hpos (i : Fin 3) : P.residueBase (positionParam I i) ≠ 0 :=
    (map_ne_zero _).mpr (fun he => positionImage_ne_zero I i (congrArg Subtype.val he))
  have face : MvPolynomial.aeval ![0,u,v,E,G] (boundaryForm 0) = 0 := by
    have H := heqs 0
    rw [ha] at H
    exact (congrArg (fun m : ℚ →+* L => MvPolynomial.eval₂ m ![0,u,v,E,G] (boundaryForm 0))
      (Subsingleton.elim (algebraMap ℚ L) _)).trans H
  have H := velocity_zero_face_roots hv u v E G face
  obtain ⟨hdim',D,hc,hd,hdu,hdv⟩ := conic_chart_has_flow k hs hr ht hb hdim P h x e hh hx he ha ⟨j,hj⟩
  have centre (a b : ℤ) (h1 : u = a) (h2 : v = b) : ConicCentre P a b :=
    ⟨⟨h,x,hh,hx,ha,h1,h2⟩,P.descend_tangent a b D (hc.trans (congrArg (· * c) h1))
      (hd.trans (congrArg (· * d) h2))⟩
  fin_cases j
  · exact (hn ⟨h,x,hh,hx,hj⟩).elim
  · have hu : u = 1 := (congrArg P.residue hj).trans (map_one _)
    have hDr : D v = -(1+v)*E := hdu hj
    have ode : D v = -(1+v)^2 ∨ D v = v*(1+v)^2 := by
      rw [hu] at H
      rcases H with h | h
      · left; rw [hDr,h]; ring
      · right; rw [hDr,h]; ring
    have hc' : D c = c := hc.trans (by rw [show P.residue (x 1) = 1 from hu,one_mul]; rfl)
    rcases conic_chart_slopes D c d v (hpos 1) (hpos 2) hc' hd ode hdim' with hz | hz
    · exact Or.inr (Or.inr (centre 1 0 (by simpa using hu) (by simpa using hz)))
    · exact Or.inl (centre 1 (-1) (by simpa using hu) (by simpa using hz))
  · have hv' : v = 1 := (congrArg P.residue hj).trans (map_one _)
    have hDr : D u = (1+u)*E := hdv hj
    have ode : D u = -(1+u)^2 ∨ D u = u*(1+u)^2 := by
      rw [hv'] at H
      rcases H with h | h
      · right; rw [hDr,h]; ring
      · left; rw [hDr,h]; ring
    have hd' : D d = d := hd.trans (by rw [show P.residue (x 2) = 1 from hv',one_mul]; rfl)
    rcases conic_chart_slopes D d c u (hpos 2) (hpos 1) hd' hc ode hdim' with hz | hz
    · exact Or.inr (Or.inl (centre 0 1 (by simpa using hz) (by simpa using hv')))
    · exact Or.inl (by simpa using negate_centre P (-1) 1 (centre (-1) 1 (by simpa using hz) (by simpa using hv')))

end
end QS.ThreefoldFibreProof
