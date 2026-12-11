module

public import QS.Lib.ThreefoldFibreLineGrowth
public import QS.Lib.ThreefoldFibreLineConstant
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Tactic.LinearCombination

/-! The pole of time contradicts the order-zero trace when the invariant
product z varies. For z constant the linear trace already gave a polynomial
contradiction in the free position. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading AtInfinity
noncomputable section
variable {L : Type} [Field L] [Algebra ℂ L] [CharZero L] {r : LineTrace L} {s : Bool}

theorem LineMotion.varying_excluded (M : LineMotion r s) (hz : Transcendental ℂ r.z)
    (dim : Algebra.trdeg ℂ L ≤ 2) (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0)
    (κ dl h hff g : ℂ) (hn : dl ≠ 0) (eκ : r.κ=algebraMap ℂ L κ) (eδ : r.dl=algebraMap ℂ L dl)
    (eh : r.h=algebraMap ℂ L h) (ef : r.hff=algebraMap ℂ L hff) (eg : r.g=algebraMap ℂ L g) : False := by
  obtain ⟨E⟩ := M.expansion dim hz ht hc hd κ dl h g eκ eδ eh eg
  obtain ⟨P⟩ := E.place
  let O := P.ring
  let F := ParameterCurve r.z
  let i := F.val.toRingHom.codRestrict O.toSubring P.base
  let f := (IsLocalRing.residue O).comp i
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  letI : CharZero (IsLocalRing.ResidueField O) := charZero_of_injective_ringHom f.injective
  have kr : r.κ ∈ O := eκ ▸ P.constant κ
  have dr : r.dl ∈ O := eδ ▸ P.constant dl
  have hr : r.h ∈ O := eh ▸ P.constant h
  have hf : r.hff ∈ O := ef ▸ P.constant hff
  have gr : r.g ∈ O := eg ▸ P.constant g
  have Z := E.position_bounds P hz.ne_zero ht hc hd kr dr
  obtain ⟨U,V,W⟩ := E.line_bounds P M Z hz ht hc hd kr (eκ ▸ M.ζ.map_algebraMap _)
  have row := r.constant_trace (mul_ne_zero hc hd) ht
  rw [← M.ζH] at row
  change TStar.RegularChartPoint.velocityRow r.t r.c r.d (r.dl/2*r.t) (-(r.dl/2)) _ _ _ _ _ _ _=0 at row
  rw [mul_comm (r.dl/2) r.t] at row
  have pn := unit_not_small O (mul_ne_zero hc hd) Z.pinv
  have wr := O.nonunits_subset P.small_w
  have yr : r.Y ∈ O := by
    have eq : r.Y=r.κ*r.w*r.p⁻¹ := by unfold LineTrace.Y LineTrace.w; ring
    rw [eq]; exact O.toSubring.mul_mem (O.toSubring.mul_mem kr wr) Z.pinv
  have ac : r.w*r.A ∈ O := by
    have eq : r.w*r.A=r.w*r.h-2*r.dl*r.c := by unfold LineTrace.A LineTrace.w; field_simp <;> ring
    rw [eq]; exact O.toSubring.sub_mem (O.toSubring.mul_mem wr hr) (O.toSubring.mul_mem (O.toSubring.mul_mem (by simpa using P.rational 2) dr) Z.c)
  have aZ : r.w^2*(r.Y*r.A+M.ζ r.H) ∈ O.nonunits := by
    have eq : r.w^2*(r.Y*r.A+M.ζ r.H)=r.w*(r.Y*(r.w*r.A))+r.w^2*M.ζ r.H := by ring
    rw [eq]; exact O.nonunits.add_mem (small_mul O P.small_w (O.toSubring.mul_mem yr ac)) W
  have half : (2:L)⁻¹ ∈ O := by simpa using P.rational (1/2)
  have br : r.dl/2 ∈ O := by rw [div_eq_mul_inv]; exact O.toSubring.mul_mem dr half
  have bn : -(r.dl/2) ∉ O.nonunits := by
    have ev : -(r.dl/2)=algebraMap ℂ L (-(dl/2)) := by rw [eδ,map_neg,map_div₀,map_ofNat]
    rw [ev]
    apply unit_not_small O ((map_ne_zero _).mpr (neg_ne_zero.mpr (div_ne_zero hn (by norm_num))))
    rw [← map_inv₀]; exact P.constant _
  exact trace_impossible O r.t r.c r.d (r.dl/2) (-(r.dl/2)) _ _ _ r.h r.hff (12*r.κ+4) r.g ht row
    P.small_w Z.c Z.d pn br (O.toSubring.neg_mem br) bn U V aZ hr hf
    (O.toSubring.add_mem (O.toSubring.mul_mem (by simpa using P.rational 12) kr) (by simpa using P.rational 4)) gr

variable {I : Ideal ChartRing} [I.IsPrime]

theorem isolated_line_excluded (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0) (hs : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I)=2)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0)) (s : Bool) (u v : FibreConstants I)
    (hu : planeVelocity I 1=(((lineData k u v).u₁ s : FibreConstants I):FunctionField I)*planeVelocity I 0+u)
    (hv : planeVelocity I 2=(((lineData k u v).v₁ s : FibreConstants I):FunctionField I)*planeVelocity I 0+v) : False := by
  let B := positionField I
  let L := FibreConstants I
  let r := lineData k u v
  letI : CharZero L := Algebra.charZero_of_charZero ℂ L
  obtain ⟨M⟩ := line_motion k hs ha s u v hu hv
  by_cases H : IsAlgebraic ℂ r.z
  · exact line_constant_excluded k hk ht hb s u v M H
  have dim : Algebra.trdeg ℂ L ≤ 2 := by
    rw [← trdeg_add_eq ℂ B (A := L),trdeg_eq_zero (R := B) (A := L),add_zero,hb]
  have n (j : Fin 3) := (map_ne_zero (algebraMap B L)).mpr (position_nonzero (I := I) j)
  exact M.varying_excluded H dim (n 0) (n 1) (n 2) (profileG k/12) k.dl k.hF k.hFF k.omG
    (left_ne_zero_of_mul hk) rfl rfl rfl rfl rfl

end
end QS.ThreefoldFibreProof
