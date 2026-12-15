module

public import QS.Lib.IndependentClockExclusionCross

/-! The remaining two-stage comparison statements. All equations refer
to the same Site. In particular the extra motion in dimension three,
every earlier oscillator and both cubic inputs are retained. -/

public section

namespace QS.ClockExclusion.Site

open ActiveClock MomentField Corner

variable {u : Site}

/-- X161 slow, high residue equations and their first four derivatives.
The first limit is at H = 0 with generic clock. -/
theorem slow_spin (h : u.Slow) : OrdGe u.o u.Y (-1) := sorry

/-- X161 slow, taking a clock endpoint. X165 projection §§1–2 for
the extra tilt. The terminal N comparison includes the real profiles. -/
theorem slow_limits (h : u.Slow) (hy : OrdGe u.o u.Y (-1))
    (hb : ∀ r, OrdGe u.o (u.X r) 0 ∧ OrdGe u.o (u.U r) 0 ∧ OrdGe u.o u.T 0) :
    ∃ e : u.EndPoint, Residue e.speed (e.spin^2) := sorry

/-- The corner comparison hypotheses supplied to the coefficient tests. -/
structure ChartAt (e : u.EndPoint) : Prop where
  slow : u.Slow
  spin : OrdGe u.o u.Y (-1)
  rate : u.vanishes e.ν (u.P/c (orientation e.rev*u.N) + c e.speed)
  speeds : Speed e.speed (e.spin^2)
  rank : LowRank e.speed (e.spin^2)

variable {e : u.EndPoint} {A B : ℂ}

/-- X161 matrix through the first harmonic column, X165 projection
§§3–4. At Z²t the rate is 2R-1 and there is no second-pair source. -/
theorem first_column (h : ChartAt e) (p : u.Polar e.rev 1 A B) :
    FirstDet e.speed (e.spin^2) := sorry

/-- X165 second §§2–3. At Z³t the absolute spin column has source
(0,-1/2,-12T) and rate 3R-2. -/
theorem second_column (h : ChartAt e) (ha : ¬u.present 1 1) (p : u.Polar e.rev 2 A B) :
    SecondDet e.speed e.spin := sorry

/-- X165 projection §5 and second §3. At Z⁰t², divide by the nonzero
tilt coefficient before the rate-two minors are compared. -/
theorem moving_column (h : ChartAt e) (hr : e.speed = 1)
    (hx : u.free) (hm : u.unitAt (u.X e.rev-1) ∧ e.ν (u.X e.rev-1) = 2) :
    Moving (e.spin^2) u.d₀ := sorry

/-- X165 endpoint. The rate-one Riccati resonance is used first.
The order-two second equation at Z¹ contains the opposite amplitude B. -/
theorem opposite_column (h : ChartAt e) (p : u.Polar e.rev 1 A B)
    (hr : e.speed = 1) (hx : ¬u.free) : Opposite u.N e.spin u.d₀ B := sorry

/-- X165 second §3. Rate-two Riccati restricts the Z³t variation in
T to T times the variation in U. -/
theorem fixed_column (h : ChartAt e) (ha : ¬u.present 1 1) (p : u.Polar e.rev 2 A B)
    (hr : e.speed = 1) (hg : e.spin^2 = 1/2 ∨ e.spin^2 = -2/3) (hx : ¬u.free) :
    FixedSecond e.spin A := sorry

/-- X165 second §2. Weight 3s-a through the Z⁶t² term. -/
theorem half_square (h : ChartAt e) (ha : ¬u.present 1 1) (p : u.Polar e.rev 2 A B)
    (hr : e.speed = 1/2) (hg : e.spin = 0) : ∃ v y, HalfZero u.N A v y := sorry

/-- X165 second §4. Coefficient of Z⁶t² log², allowing logarithms
in both dimensions. -/
theorem full_square (h : ChartAt e) (ha : ¬u.present 1 1) (p : u.Polar e.rev 2 A B)
    (hr : e.speed = 1) (hg : e.spin = 0) : ∃ v y, FullZero u.N A v y := sorry

theorem ChartAt.fixed (h : ChartAt e) (hr : e.speed = 1)
    (hg : e.spin^2 = -1 ∨ e.spin^2 = 1/2 ∨ e.spin^2 = -2/3) : ¬u.free :=
  fun hx => (moving_column h hr hx (e.moves hx)).impossible hg

theorem ChartAt.first (h : ChartAt e) (ha : u.present 1 1) : False := by
  obtain ⟨A,B,p⟩ := u.polar e.rev (.inl rfl) ha
  obtain ⟨hr,hg⟩ := (first_column h p).roots h.speeds
  have hx := h.fixed hr (hg.imp_right Or.inl)
  exact (opposite_column h p hr hx).impossible u.N_ne p.neg hg

theorem ChartAt.second (h : ChartAt e) (ha : ¬u.present 1 1) (hb : u.present 2 2) :
    False := by
  obtain ⟨A,B,p⟩ := u.polar e.rev (.inr rfl) hb
  rcases (second_column h ha p).roots h.speeds with ⟨hr,hg⟩|⟨hr,hg|hg⟩
  · obtain ⟨v,y,he⟩ := half_square h ha p hr hg
    exact he.impossible p.pos
  · obtain ⟨v,y,he⟩ := full_square h ha p hr hg
    exact he.impossible p.pos
  exact (fixed_column h ha p hr hg (h.fixed hr (.inr hg))).impossible p.pos

theorem Slow.impossible (h : u.Slow) : False := by
  have hy := slow_spin h
  obtain ⟨e,he⟩ := slow_limits h hy (u.slow_bound h hy)
  have hh : ChartAt e := ⟨h,hy,e.slopeSign,he.speed,low_rank _ _⟩
  exact hh.second hh.first (u.data.pairs.resolve_left hh.first)

end QS.ClockExclusion.Site
