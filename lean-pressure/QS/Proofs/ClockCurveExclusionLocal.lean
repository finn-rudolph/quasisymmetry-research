module

public import QS.Lib.ClockCurveExclusionPrincipal
public import QS.Lib.ClockCurveExclusionUnit
public import QS.Lib.ClockCurveExclusionFrameEnd
public import QS.Lib.ClockCurveExclusionShiftEnd
public import QS.Lib.ClockCurveExclusionMissing
public import QS.Lib.ClockCurveExclusionOrdBounds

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
theorem bounded_pole (hk : v.o u.k < 0) (ht : u.T ∈ v.reg) :
    (u.Half ∧ BoundedAt v (1/2)) ∨ (u.Matched ∧ BoundedAt v 0) := sorry

/-- C and I §§1–3. The last alternative uses the leading profile
at full speed, with bounded first correction to Y. -/
theorem divergent_pole (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ (v.o u.k = v.o u.z ∧ u.g ≠ 0 ∧
      6*(u.C₀-Complex.I*u.C₂₁) = 58*u.g^2+8*u.g+1 ∧
      ∃ t : ℂ, t^2 = u.g ∧ u.Y - c t * u.k ∈ v.reg) := sorry

/-- J §2. Coefficient of H in Q,C,M,N after removing exponents below one. -/
theorem first_lift (hk : v.o u.k = v.o u.z) (hg : u.g ≠ 0)
    (hc : 6*(u.C₀-Complex.I*u.C₂₁) = 58*u.g^2+8*u.g+1)
    {t : ℂ} (ht : t^2 = u.g) (hy : u.Y - c t * u.k ∈ v.reg) :
    ∃ r L : ℂ, Expansion v r L t ∧ u.Coeff r L := sorry

theorem local_type (hi : HasIncrementsOn u.d u.J) : LocalType v := by
  have hk := v.k_pole hi
  by_cases ht : u.T ∈ v.reg
  · exact (v.bounded_pole hk ht).imp id Or.inl
  right
  right
  rcases v.divergent_pole hk ht with h | ⟨he,hg,hc,t,ht',hy⟩
  · exact Or.inl h
  obtain ⟨r,L,h₁,h₂⟩ := v.first_lift he hg hc ht' hy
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
    u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) := sorry

/-- M part 2, including the exceptional shift 3. -/
theorem first_unit (ha : u.present 1 1) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k = 0) :
    u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) := sorry

theorem finite_bounds : u.FiniteBounds := by
  by_cases ha : u.present 1 1
  swap
  · exact (u.finite_ord ha).bounds
  intro v hv hk
  exact hk.eq_or_lt.elim (fun h => u.first_unit ha v hv h.symm) (u.first_zero ha v hv)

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
