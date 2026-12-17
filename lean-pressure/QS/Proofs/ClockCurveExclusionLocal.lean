module

public import QS.Lib.ClockCurveExclusionPrincipal
public import QS.Lib.ClockCurveExclusionUnit
public import QS.Lib.ClockCurveExclusionFrameEnd
public import QS.Lib.ClockCurveExclusionShiftEnd
public import QS.Lib.ClockCurveExclusionMissing
public import QS.Lib.ClockCurveExclusionOrdBounds
public import QS.Lib.ClockZeroPlaceWitness
public import QS.Lib.ClockCurveExclusionLift
public import QS.Lib.ClockCurveExclusionBelow
public import QS.Lib.ClockCurveExclusionLeadingEnd
public import QS.Lib.ClockEndBalanceFifth
public import QS.Lib.ClockEndBalanceBounded
public import QS.Lib.ClockEndBalanceDivergent
public import QS.Lib.ClockEndBalanceStationaryLarge
public import QS.Lib.ClockEndBalanceReverseLarge
public import QS.Lib.ClockEndBalanceFullLarge
public import QS.Lib.ClockEndBalanceCoupledLarge
public import QS.Lib.ClockEndBalanceInnerLarge
import QS.Lib.ClockUnitPlaceEnd
import QS.Lib.ClockUnitPlaceChecks
import QS.Lib.ClockUnitPlaceLiftChecks
public import QS.Lib.ClockOrdinaryPoleComparison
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
      ((u.Half ∧ v.index u.k = 1/2) ∨ (u.Matched ∧ v.index u.k = 1)) :=
  v.stationary_parameters Rates.Stationary.third_growth Rates.Stationary.third_leading
    Rates.Stationary.Reverse.verified Full.leadingN hk ht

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
at full speed before the test for fractional corrections. -/
theorem divergent_rates (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ (v.o u.k = v.o u.z ∧ v.small (u.x-c (-Complex.I*u.n)) ∧
      ∃ t : ℂ, t ≠ 0 ∧ v.small (u.Y/u.k-c t)) :=
  v.divergent_table Rates.Coupled.verified Rates.Band.leadingN hk ht

/-- X151 J and X152 J §2. Project directly at 6/5 using the clock
derivative. The quadratic variation needs no profile from M at order
zero and no explicit elimination of intermediate orders. -/
theorem three_fifths (hk : v.o u.k = v.o u.z) (hx : v.small (u.x-c (-Complex.I*u.n)))
    (hg : u.g = -1) (hc : 6*(u.C₀-Complex.I*u.C₂₁) = 58*u.g^2+8*u.g+1)
    {t : ℂ} (ht : t^2 = u.g) (f : Fraction v) (a b : ℂ)
    (hf : f.order = 3/5) (hb : b ≠ 0)
    (hp : v.small ((u.P-c (Complex.I*u.n))/f.e-c a))
    (hy : v.small ((u.Y/u.k-c t)/f.e-c b))
    (he : 5*Complex.I*a+6*u.n*b*t = 0) : (224:ℂ) = 0 :=
  f.fifth hk hx hg ht hf hb hp hy he

/-- J §2. Leading Q,M, the indicial test below order one and the
first ordinary coefficients in all four scaled rows Q,C,M,N. -/
theorem divergent_pole (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ ∃ t r L : ℂ, Expansion v r L t ∧ u.Coeff r L := by
  rcases v.divergent_rates hk ht with h | ⟨he,hx,t,hn,h₀⟩
  · exact Or.inl h
  obtain ⟨hs,hc⟩ := v.leading_profile he hx h₀ hn
  have hg : u.g ≠ 0 := hs ▸ pow_ne_zero 2 hn
  have hh : u.firstSpeed ∈ v.reg ∧ u.Y-c t*u.k ∈ v.reg := by
    by_contra h'
    obtain ⟨f,a,b,hf,hg',hb,hp,hy,hd⟩ := v.first_fraction he hs hn hx h₀ h'
    have hm := v.three_fifths he hx hg' hc hs f a b hf hb hp hy hd
    norm_num at hm
  obtain ⟨r,L,hr,h⟩ := v.expand he hs hg hx hh.2 hh.1
  exact Or.inr ⟨t,r,L,h,h.coeff hr hg hc⟩

theorem local_type (hi : HasIncrementsOn u.d u.J) : LocalType v := by
  have hk := v.k_pole hi
  by_cases ht : u.T ∈ v.reg
  · exact (v.bounded_pole hk ht).imp id Or.inl
  right
  right
  rcases v.divergent_pole hk ht with h | ⟨t,r,L,h₁,h₂⟩
  · exact Or.inl h
  exact Or.inr ⟨r,L,h₁.full h₂⟩

end EndPlace

/-- J §1 at zero. X151 D with the bounded forced additions. -/
theorem finite_zero (ha : ¬u.present 1 1) (v : Place) (hv : v.o u.z = 0)
    (hk : 0 < v.o u.k) : ∃ j, ZeroOrd u v j :=
  ZeroPlace.finite (ZeroPlace.ordinary hv hk) ha

/-- J §1 at finite nonzero curvature. X151 C and E with the
bounded forced additions. Trivial restrictions are allowed. -/
theorem finite_unit (ha : ¬u.present 1 1) (v : Place) (hv : v.o u.z = 0)
    (hk : v.o u.k = 0) : u.x ∈ v.reg ∧ u.p ∈ v.reg ∧ u.Y ∈ v.reg :=
  UnitPlace.absent UnitPlace.Face.checks hv hk ha

theorem finite_ord (ha : ¬u.present 1 1) : u.FiniteOrd := by
  intro v hv hk
  rcases hk.eq_or_lt with he | he
  · exact Or.inl ⟨he.symm,u.finite_unit ha v hv he.symm⟩
  exact Or.inr (u.finite_zero ha v hv he)

/-- M part 1, including the exceptional shift 33/16 and the bound on Kp for P. -/
theorem first_zero (ha : u.present 1 1) (v : Place) (hv : v.o u.z = 0) (hk : 0 < v.o u.k) :
    u.K*u.p ∈ v.reg ∧ u.A ∈ v.reg ∧ u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) :=
  ZeroPlace.first (ZeroPlace.ordinary hv hk)

/-- M part 2, including the exceptional shift 3 and regularity of p,Y in P. -/
theorem first_unit (ha : u.present 1 1) (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k = 0) :
    (u.d₀ = 26/3 → u.p ∈ v.reg ∧ u.Y ∈ v.reg) ∧
      u.G ∈ v.reg ∧ (u.F ∈ v.reg ∨ u.IrregularAt v) :=
  UnitPlace.bounds UnitPlace.Face.checks UnitPlace.Lift.checks hv hk

theorem finite_bounds : u.FiniteBounds := by
  by_cases ha : u.present 1 1
  swap
  · exact (u.finite_ord ha).bounds
  intro v hv hk
  exact hk.eq_or_lt.elim (fun h => (u.first_unit ha v hv h.symm).2)
    (fun h => (u.first_zero ha v hv h).2.2)

/-- J §1, including the three linear rows before the mixed test. -/
theorem ordinary_table (ha : ¬ u.present 1 1) (hb : u.B = 0) (hc : u.C₂₁ = 0)
    (v : Place) (hv : v.o u.z = 0) (hk : v.o u.k < 0) : u.OrdinaryTable :=
  OrdinaryPole.table ⟨hv,hk⟩ ha hb hc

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
    (hk : v.o u.k < 0) : u.AtPole v :=
  OrdinaryPole.partner ⟨hv,hk⟩ h

end QS.ClockCurve.Curve
