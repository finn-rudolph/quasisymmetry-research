module

public import QS.Lib.ThreefoldFibreLinePlace
import Mathlib.Tactic.LinearCombination

/-! Bounds at the pole of time. The corrected product and nonmoving position
are in the coefficient curve, so both positions are units. The exact scalar
solution controls the time growth of the two logarithmic velocities. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading AtInfinity
noncomputable section
variable {L : Type} [Field L] [Algebra ℂ L] [CharZero L] {r : LineTrace L} {s : Bool}

structure PositionBounds (r : LineTrace L) (V : ValuationSubring L) : Prop where
  c : r.c ∈ V
  d : r.d ∈ V
  p : r.p ∈ V
  pinv : r.p⁻¹ ∈ V
  τ : r.w*r.τ ∈ V
  wH : r.w*r.H ∈ V.nonunits

namespace LineExpansion
variable (e : LineExpansion r s) (P : TimePlace r)

include e in
theorem position_bounds (hz : r.z ≠ 0) (ht : r.t ≠ 0) (nc : r.c ≠ 0) (nd : r.d ≠ 0)
    (hκ : r.κ ∈ P.ring) (hδ : r.dl ∈ P.ring) : PositionBounds r P.ring := by
  let V := P.ring
  let F := ParameterCurve r.z
  have zw : r.z ∈ V := P.base (curveTime r.z)
  have zi : r.z⁻¹ ∈ V := P.base (curveTime r.z)⁻¹
  have nw : r.n s ∈ V := e.hn ▸ P.base e.n
  have ni : (r.n s)⁻¹ ∈ V := by rw [← e.hn]; exact P.base e.n⁻¹
  have sm := P.small_w
  have w := V.nonunits_subset sm
  have half : (2:L)⁻¹ ∈ V := by simpa using P.rational (1/2)
  have khalf : r.κ/2 ∈ V := by rw [div_eq_mul_inv]; exact V.toSubring.mul_mem hκ half
  have cor : r.κ/2*r.w ∈ V.nonunits := mul_small V khalf sm
  have pp : r.p = r.z+r.κ/2*r.w := by unfold LineTrace.z; ring
  have pv := pp ▸ V.toSubring.add_mem zw (V.nonunits_subset cor)
  have pn : r.p ∉ V.nonunits := fun h => unit_not_small V hz zi (V.nonunits.sub_mem h cor)
  have pi := inv_regular V pn
  have n0 : r.n s ≠ 0 := by cases s <;> first | exact nc | exact nd
  have ep : r.pol s = r.p*(r.n s)⁻¹ := by
    cases s <;> simp only [LineTrace.n,LineTrace.p,LineTrace.pol,ite_true,Bool.false_eq_true,ite_false] <;> field_simp
  have po := ep ▸ V.toSubring.mul_mem pv ni
  have C : r.c ∈ V := by cases s <;> first | exact nw | exact po
  have D : r.d ∈ V := by cases s <;> first | exact nw | exact po
  have wt : r.w*r.τ=2*r.w*(r.c+r.d)-r.dl := by unfold LineTrace.w LineTrace.τ; field_simp <;> ring
  have two : (2:L) ∈ V := by simpa using P.rational 2
  refine ⟨C,D,pv,pi,wt ▸ V.toSubring.sub_mem (V.toSubring.mul_mem (V.toSubring.mul_mem two w) (V.toSubring.add_mem C D)) hδ,?_⟩
  have jr := V.toSubring.add_mem (V.toSubring.add_mem (P.base e.a₀) (V.toSubring.mul_mem (P.base e.a₁) w)) (V.toSubring.mul_mem (P.base e.a₂) (V.pow_mem w 2))
  have wb : r.w*e.b ∈ V.nonunits := by
    apply fourth_small
    have b := P.base (⟨_,e.quartic⟩ : F)
    have eq : (r.w*e.b)^4=r.w*r.w*r.w*(e.b^4*r.w) := by ring
    rw [eq]; exact small_mul V (V.nonunits.mul_mem (V.nonunits.mul_mem sm sm) sm) b
  have H : r.w*r.H=(r.w*((e.a₀:L)+(e.a₁:L)*r.w+(e.a₂:L)*r.w^2)+r.w*e.b)*r.p⁻¹ := by
    rw [← mul_add,← e.sum]
    have pn' : r.p ≠ 0 := mul_ne_zero nc nd
    field_simp <;> ring
  rw [H]
  exact small_mul V (V.nonunits.add_mem (small_mul V sm jr) wb) pi

theorem coefficient_derivatives (M : LineMotion r s) (hz : Transcendental ℂ r.z) :
    ∀ a : ParameterCurve r.z, ∃ b : ParameterCurve r.z, M.ζ (a:L)=M.ζ r.z*(b:L) := by
  let F := ParameterCurve r.z
  let Z : F := curveTime r.z
  obtain ⟨θ,hθ⟩ := curve_euler r.z hz
  intro a
  have H := on_parameter_curve (B := L) (E := L) r.z hz M.ζ θ hθ (M.ζ r.z/r.z)
    (by change M.ζ r.z=M.ζ r.z/r.z*r.z; rw [div_mul_cancel₀ _ hz.ne_zero]) a
  refine ⟨θ a/Z,?_⟩
  change M.ζ (a:L)=M.ζ r.z/r.z*(θ a:L) at H
  rw [H]; change _ = M.ζ r.z*((θ a:L)/r.z); ring

include e in
theorem line_bounds (M : LineMotion r s) (Z : PositionBounds r P.ring)
    (hz : Transcendental ℂ r.z) (ht : r.t ≠ 0) (nc : r.c ≠ 0) (nd : r.d ≠ 0)
    (hκ : r.κ ∈ P.ring) (dκ : M.ζ r.κ=0) :
    r.w*(r.u+r.σ) ∈ P.ring.nonunits ∧ r.w*(r.v-r.σ) ∈ P.ring.nonunits ∧
      r.w^2*M.ζ r.H ∈ P.ring.nonunits := by
  let V := P.ring
  let F := ParameterCurve r.z
  have sm := P.small_w
  have w := V.nonunits_subset sm
  have half : (2:L)⁻¹ ∈ V := by simpa using P.rational (1/2)
  have khalf : r.κ/2 ∈ V := by rw [div_eq_mul_inv]; exact V.toSubring.mul_mem hκ half
  have wz : r.w*M.ζ r.z ∈ V.nonunits := by
    rw [M.ζz dκ ht]
    have eq : r.w*(r.p*r.H+r.κ/2*r.w*r.τ)=r.p*(r.w*r.H)+r.w*((r.κ/2)*(r.w*r.τ)) := by ring
    rw [eq]
    exact V.nonunits.add_mem (mul_small V Z.p Z.wH) (small_mul V sm (V.toSubring.mul_mem khalf Z.τ))
  have mild (a : F) : Mild V M.ζ r.w (a:L) := by
    obtain ⟨b,hb⟩ := coefficient_derivatives (r := r) M hz a
    exact ⟨P.base a,by rw [hb,← mul_assoc]; exact small_mul V wz (P.base b)⟩
  have nonpolar : r.w*(if s then r.u+r.σ else r.v-r.σ) ∈ V.nonunits := by
    have H := (mild e.n).rate
    rw [e.hn] at H
    have dn : M.ζ (r.n s)=r.n s*(if s then r.u+r.σ else r.v-r.σ) := by cases s <;> first | exact M.ζd | exact M.ζc
    rw [dn,mul_left_comm] at H
    have ni : (r.n s)⁻¹ ∈ V := by rw [← e.hn]; exact P.base e.n⁻¹
    have nn : r.n s ≠ 0 := by cases s <;> first | exact nc | exact nd
    have hh := mul_small V ni H
    rwa [← mul_assoc,inv_mul_cancel₀ nn,one_mul] at hh
  have sum : r.w*(r.u+r.σ)+r.w*(r.v-r.σ)=r.w*r.H := by unfold LineTrace.H; ring
  have both : r.w*(r.u+r.σ) ∈ V.nonunits ∧ r.w*(r.v-r.σ) ∈ V.nonunits := by
    cases s
    · exact ⟨by rw [eq_sub_of_add_eq sum]; exact V.nonunits.sub_mem Z.wH nonpolar,nonpolar⟩
    · exact ⟨nonpolar,by rw [eq_sub_of_add_eq' sum]; exact V.nonunits.sub_mem Z.wH nonpolar⟩
  refine ⟨both.1,both.2,?_⟩
  let A : F := ⟨e.b^4*r.w,e.quartic⟩
  have four : (4:L)⁻¹ ∈ V := by simpa using P.rational (1/4)
  have db := (small_quartic_derivative V M.ζ e.b r.w r.t r.τ (A:L) ht rfl rfl sm M.ζt Z.τ
    (P.base A) (P.base A⁻¹) (mild A).rate four).2
  have mw : Mild V M.ζ r.w r.w := ⟨w,by
    rw [M.ζw ht,neg_mul, mul_neg]
    exact V.nonunits.neg_mem (small_mul V sm Z.τ)⟩
  let J := (e.a₀:L)+(e.a₁:L)*r.w+(e.a₂:L)*r.w^2
  have mj : Mild V M.ζ r.w J := by
    simpa only [J,sq] using ((mild e.a₀).add ((mild e.a₁).mul mw)).add ((mild e.a₂).mul (mw.mul mw))
  have prod : r.w^2*M.ζ (r.p*r.H) ∈ V.nonunits := by
    rw [e.sum,map_add,mul_add]
    exact V.nonunits.add_mem (by simpa only [J,sq,mul_assoc] using mul_small V w mj.rate) db
  have pn : r.p ≠ 0 := mul_ne_zero nc nd
  have eq : r.w^2*M.ζ r.H=(r.w^2*M.ζ (r.p*r.H)-r.p*(r.w*r.H)^2)*r.p⁻¹ := by
    rw [M.ζ.leibniz,smul_eq_mul,smul_eq_mul,M.ζp]
    field_simp <;> ring
  rw [eq]
  exact small_mul V (V.nonunits.sub_mem prod (mul_small V Z.p (by rw [sq]; exact V.nonunits.mul_mem Z.wH Z.wH))) Z.pinv

end LineExpansion
end
end QS.ThreefoldFibreProof
