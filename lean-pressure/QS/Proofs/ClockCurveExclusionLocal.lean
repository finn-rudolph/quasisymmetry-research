module

public import QS.Lib.ClockCurveExclusionPrincipal
public import QS.Lib.ClockCurveExclusionUnit
public import QS.Lib.ClockCurveExclusionFrameEnd
public import QS.Lib.ClockCurveExclusionShiftEnd
public import QS.Lib.ClockCurveExclusionMissing
public import QS.Lib.ClockCurveExclusionOrdBounds
public import QS.Lib.ClockCurveExclusionLift
public import QS.Lib.ClockCurveExclusionBelow
public import QS.Lib.ClockCurveExclusionLeadingEnd
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Local tests used in the comparison on the curve

The hypotheses on every line include all ten rows through Curve.rows.
Indices in the comments refer to X152, with the original arclength
derivative and the growing phase z = exp(i n l).
-/

public section

namespace QS.ClockCurve.Curve

open Pressure

variable (u : Curve)

namespace EndPlace

variable {u} (v : EndPlace u)

/-- H §§1–2. The two growing phases in Q₂,C₃₂,Q₃, then the
shifted C₃₂ test at every intermediate exponent. -/
theorem shift_zero (hv : 0 < v.o u.k) :
    ∃ j : ℂ, j^2 = -1 ∧ u.x - c (j*u.n)/u.K ∈ v.reg ∧ ¬ u.present 1 1 := v.choose_sign hv

/-- H §3. Apply the regular null frame to the triangular disk recurrence. -/
theorem frame_zero (hi : HasIncrementsOn u.d u.J) (hv : 0 < v.o u.k)
    {j : ℂ} (hj : j^2 = -1) (hx : u.x - c (j*u.n)/u.K ∈ v.reg)
    (ha : ¬ u.present 1 1) {l m : ℕ} (hl : l ≤ 4) (hm : TransportPairs.slot l m) :
    u.cosMode l m ∈ v.reg ∧ u.sinMode l m ∈ v.reg := by
  have a : ZeroFrame v j := ⟨hv,hj,hx⟩
  obtain ⟨h₁,h₂⟩ := a.regular_modes hi ha l m hl hl hm
  exact ⟨h₁.2.2,h₂.2.2⟩

theorem k_pole (hi : HasIncrementsOn u.d u.J) : v.o u.k < 0 := by
  rcases lt_or_gt_of_ne (v.not_unit hi) with h | h
  · exact h
  obtain ⟨j,hj,hx,ha⟩ := v.shift_zero h
  obtain ⟨l,m,hl,hm,hp⟩ := u.active
  obtain ⟨hc,hs⟩ := v.frame_zero hi h hj hx ha hl hm
  exact (v.pole_mode hl hm hp hc hs).elim

/-- B1, I §4 and the bounded side of C. Includes the two forced quartics. -/
theorem bounded_parameters (hk : v.o u.k < 0) (ht : u.T ∈ v.reg)
    (hs : v.small (u.x-c (-Complex.I*u.n)) ∨ v.small (u.x-c (Complex.I*u.n))) :
    v.small (u.x-c (-Complex.I*u.n)) ∧
      ((u.Half ∧ v.index u.k = 1/2) ∨ (u.Matched ∧ v.index u.k = 1)) := sorry

theorem bounded_pole (hk : v.o u.k < 0) (ht : u.T ∈ v.reg) :
    (u.Half ∧ BoundedAt v (1/2)) ∨ (u.Matched ∧ BoundedAt v 0) := by
  have hy : v.small (u.Y/u.K) := by
    rw [div_eq_inv_mul]
    exact (v.inv_K hk).mul (v.Y_mem hk ht)
  obtain ⟨hx,h⟩ := v.bounded_parameters hk ht (v.signed hk hy)
  rcases h with ⟨hh,he⟩ | ⟨hm,he⟩
  · refine Or.inl ⟨hh,?_⟩
    simpa only [he, Rat.cast_div,Rat.cast_one,Rat.cast_ofNat,
      show (1:ℂ)-1/2 = 1/2 by norm_num] using
        v.bounded_at hk ht (by rw [he]; norm_num) hx
  · refine Or.inr ⟨hm,?_⟩
    simpa only [he,Rat.cast_one,sub_self] using v.bounded_at hk ht he.le hx

/-- C and I §§1–3. The last alternative uses the leading profile
at full speed, with bounded first correction to Y. -/
theorem divergent_rates (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ (v.o u.k = v.o u.z ∧ v.small (u.x-c (-Complex.I*u.n)) ∧
      ∃ t : ℂ, u.Y - c t * u.k ∈ v.reg) := sorry

theorem divergent_pole (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ (v.o u.k = v.o u.z ∧ v.small (u.x-c (-Complex.I*u.n)) ∧ u.g ≠ 0 ∧
      6*(u.C₀-Complex.I*u.C₂₁) = 58*u.g^2+8*u.g+1 ∧
      ∃ t : ℂ, t^2 = u.g ∧ u.Y - c t * u.k ∈ v.reg) := by
  rcases v.divergent_rates hk ht with h | ⟨he,hx,t,hy⟩
  · exact Or.inl h
  have hn : t ≠ 0 := by
    intro hz
    rw [hz,map_zero,zero_mul,sub_zero] at hy
    apply ht
    have hm := v.reg.sub_mem hy (v.reg.mul_mem (v.const u.n) (v.inv_K hk).regular)
    rw [u.Yn,div_eq_mul_inv,add_sub_cancel_right] at hm
    exact hm
  have h₀ : AtValue v (u.Y/u.k) t := by
    unfold AtValue
    convert (v.small_inv hk).mul hy using 1
    have h₁ := u.nk
    field_simp
  obtain ⟨hs,hc⟩ := v.leading_profile he hx h₀ hn
  exact Or.inr ⟨he,hx,hs ▸ pow_ne_zero 2 hn,hc,t,hs,hy⟩

/-- J §2. Coefficient of H in Q,C,M,N after removing exponents below one. -/
theorem first_lift (hk : v.o u.k = v.o u.z)
    (hx : v.small (u.x-c (-Complex.I*u.n))) (hg : u.g ≠ 0)
    (hc : 6*(u.C₀-Complex.I*u.C₂₁) = 58*u.g^2+8*u.g+1)
    {t : ℂ} (ht : t^2 = u.g) (hy : u.Y - c t * u.k ∈ v.reg) :
    ∃ r L : ℂ, Expansion v r L t ∧ u.Coeff r L := by
  have hp := v.speed_regular hk ht hg hx hy
  obtain ⟨r,L,hr,h⟩ := v.expand hk ht hg hx hy hp
  exact ⟨r,L,h,h.coeff hr hg hc⟩

theorem local_type (hi : HasIncrementsOn u.d u.J) : LocalType v := by
  have hk := v.k_pole hi
  by_cases ht : u.T ∈ v.reg
  · exact (v.bounded_pole hk ht).imp id Or.inl
  right
  right
  rcases v.divergent_pole hk ht with h | ⟨he,hx,hg,hc,t,ht',hy⟩
  · exact Or.inl h
  obtain ⟨r,L,h₁,h₂⟩ := v.first_lift he hx hg hc ht' hy
  exact Or.inr ⟨r,L,h₁.full h₂⟩

end EndPlace

/-- J §1 at zero. X151 D with the bounded forced additions. -/
theorem finite_zero (ha : ¬u.present 1 1) (v : Place) (hv : v.o u.z = 0)
    (hk : 0 < v.o u.k) : ∃ j, ZeroOrd u v j := sorry

/-- J §1 at finite nonzero curvature. X151 C and E with the
bounded forced additions. Trivial restrictions are allowed. -/
theorem finite_unit (ha : ¬u.present 1 1) (v : Place) (hv : v.o u.z = 0)
    (hk : v.o u.k = 0) : u.x ∈ v.reg ∧ u.p ∈ v.reg ∧ u.Y ∈ v.reg := sorry

theorem finite_ord (ha : ¬u.present 1 1) : u.FiniteOrd := by
  intro v hv hk
  rcases hk.eq_or_lt with he | he
  · exact Or.inl ⟨he.symm,u.finite_unit ha v hv he.symm⟩
  exact Or.inr (u.finite_zero ha v hv he)

/-- M part 1, including the exceptional shift 33/16. -/
theorem first_zero (ha : u.present 1 1) (v : Place) (hv : v.o u.z = 0) (hk : 0 < v.o u.k) :
    u.A ∈ v.reg ∧ u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) := sorry

/-- M part 2, including the exceptional shift 3. -/
theorem first_unit (ha : u.present 1 1) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k = 0) :
    u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) := sorry

theorem finite_bounds : u.FiniteBounds := by
  by_cases ha : u.present 1 1
  swap
  · exact (u.finite_ord ha).bounds
  intro v hv hk
  exact hk.eq_or_lt.elim (fun h => u.first_unit ha v hv h.symm) (fun h => (u.first_zero ha v hv h).2)

/-- J §1, including the three linear rows before the mixed test. -/
theorem ordinary_table (ha : ¬ u.present 1 1) (hb : u.B = 0) (hc : u.C₂₁ = 0)
    (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0) : u.OrdinaryTable := sorry

theorem small_regular (h : u.SmallType) (ha : ¬ u.present 1 1) : u.NoPole := by
  intro v hv
  have hh : u.B = 0 ∧ u.C₂₁ = 0 := by
    rcases h with hm | hm | hm <;> exact ⟨hm.1,hm.2.1⟩
  exact le_of_not_gt fun hk => h.no_ordinary (u.ordinary_table ha hh.1 hh.2 v hv hk)

theorem no_second_regular (h : u.Full) (ha : ¬ u.present 1 1)
    (hb : ¬ u.present 2 2) : u.NoPole := by
  obtain ⟨_,_,hc⟩ := h (Classical.choice u.infinity)
  obtain ⟨he,hf,_⟩ := hc.toCoeff.missing_second hb
  intro v hv
  exact le_of_not_gt fun hk => hc.toCoeff.no_ordinary hb (u.ordinary_table ha he hf v hv hk)

/-- L §1 and M part 3. Includes cancellation of the first two polar terms. -/
theorem ordinary_partner (h : u.Full) (ha : u.present 1 1 ∨ u.present 2 2)
    (v : Place) (hv : v.o u.z = 0)
    (hk : v.o u.k < 0) : u.AtPole v := sorry

end QS.ClockCurve.Curve
