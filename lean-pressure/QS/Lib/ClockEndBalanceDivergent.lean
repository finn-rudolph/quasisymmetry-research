module

public import QS.Lib.ClockEndBalanceInner
public import QS.Lib.ClockEndBalanceMiddleRows
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Selection of the pole with nonzero limiting spin ratio. The
obstructions in the four exceptional integer expansions are the last
entries of X152 slowjet, in the powers of H=1/k. -/

public section

namespace QS.ClockCurve.Curve

open ActiveClock LaurentSeries IntermediateField Rates

variable {u : Curve} {w : EndPlace u} {s : ℚ} {t a b : ℂ}

namespace Rates.SlowCase.Limit

variable (h : Limit w t)
include h

/-- X152 I §1, half power in Q₂, C₃₂, M and Riccati. -/
theorem first_missing (hp : u.Signature (3/2) (7/2)) : ¬u.present 1 1 := sorry

/-- X152 C §5, after removal of the singular terms of C₄₃. -/
theorem third_bound (hc : Coupled.test = true) : u.cosMode 3 3/u.k^4 ∈ w.reg := by
  have hh : Coupled.Data w 1 t 0 0 := ⟨h.signed,h.spin,h.pair,by norm_num⟩
  obtain ⟨l,m,hv⟩ := hh.result hc (hh.positive_waves rfl (by rw [h.index]; norm_num))
  exact hv.three.regular

/-- X152 I §1, index-one cosine alone at order 5/2. -/
theorem last_missing (hp : u.Signature (3/2) (7/2)) (hn : u.NoEarly) : ¬u.present 3 1 := sorry

theorem finish (hc : Coupled.test = true) : u.Slow := by
  have hp := h.slow_signature
  have ha := h.first_missing hp
  have hc := w.forbidden h.signed.hk (by decide : 3 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 3 3)
    (h.third_bound hc) (by rw [h.index]; norm_num)
  have hn : u.NoEarly := ⟨ha,h.absent,hc⟩
  exact ⟨hp,hn,h.last_missing hp hn⟩

end Rates.SlowCase.Limit

namespace Rates.Fast

variable (h : Fast w s t a b)
include h

/-- X152 I §3, H² in H⁶ C₄₂, negative polarization. -/
theorem negative_raw (hr : w.index u.k*s = -1) (ht : t^2 = 13/2)
    (hp : u.present 1 1 ∨ u.present 2 2) : 552*u.n^3 = 0 := sorry

/-- X152 I §3, H³ in H⁶ C₄₂, third match. -/
theorem third_raw (hs : s = 1) (hr : w.index u.k = 3/4) (ht : t^2 = -11/8) :
    93*t*u.n^2/320 = 0 := sorry

/-- X152 I §3, H³ in H⁶ C₄₂, second match. -/
theorem second_integer (hs : s = 1) (hr : w.index u.k = 2/3) (ht : t^2 = -1/6)
    (hb : b ≠ 0) (he : 3*b = t*(t^2+1)) : 31*t*u.n^2/162 = 0 := sorry

/-- X152 I §3, H³ in H⁶ C₄₂, exceptional unmatched rate. -/
theorem seven_raw (hs : s = 1) (hr : w.index u.k = 7/16) (ht : t^2 = 1/32) :
    10395*t*u.n^2/16384 = 0 := sorry

theorem exclude {l d : ℂ} (hl : l ≠ 0) (hd : d ≠ 0) : l*t*u.n^2/d ≠ 0 :=
  div_ne_zero (mul_ne_zero (mul_ne_zero hl h.nt) (pow_ne_zero 2 u.nn)) hd

theorem classify (hc : Coupled.test = true) : u.Slow ∨ (w.index u.k = 1 ∧ s = 1) := by
  by_cases hb : b = 0
  swap
  · obtain ⟨hs,hr,ht⟩ := h.matched_second hc hb
    exact absurd (h.second_integer hs hr ht hb (h.eqs.fast_matched hb rfl rfl).2.2)
      (h.exclude (by norm_num) (by norm_num))
  by_cases hr : w.index u.k*s = 1
  · have hs := h.orientation (by linarith)
    exact Or.inr ⟨by simpa [hs] using hr,hs⟩
  rcases h.table hc hb hr with ⟨he,ht,hp⟩ | ⟨he,ht⟩ | ⟨he,ht⟩ | ⟨he,ht⟩
  · exact absurd (h.negative_raw he ht hp) (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn))
  · have hs := h.orientation (by linarith)
    exact absurd (h.third_raw hs (by simpa [hs] using he) ht) (h.exclude (by norm_num) (by norm_num))
  · have hs := h.orientation (by linarith)
    exact Or.inl ((h.slow hs (by simpa [hs] using he) ht).finish hc)
  have hs := h.orientation (by linarith)
  exact absurd (h.seven_raw hs (by simpa [hs] using he) ht) (h.exclude (by norm_num) (by norm_num))

end Rates.Fast

namespace EndPlace

variable (v : EndPlace u)

theorem Y_pole (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) : u.Y ≠ 0 ∧ v.o u.Y < 0 := by
  have he : u.Y ∉ v.reg := by
    intro h
    rw [u.Yn,div_eq_mul_inv] at h
    apply ht
    simpa only [add_sub_cancel_right] using v.reg.sub_mem h
      (v.reg.mul_mem (v.const u.n) (v.inv_K hk).regular)
  exact ⟨fun e => he (Or.inl e),lt_of_not_ge fun h => he (Or.inr h)⟩

theorem divergent_table (hc : Coupled.test = true) (hk : v.o u.k < 0) (ht : u.T ∉ v.reg) :
    u.Slow ∨ (v.o u.k = v.o u.z ∧ v.small (u.x-c (-Complex.I*u.n)) ∧
      ∃ t : ℂ, t ≠ 0 ∧ v.small (u.Y/u.k-c t)) := by
  obtain ⟨s,h⟩ := v.sign_exists hk
  obtain ⟨hn,hl⟩ := v.Y_pole hk ht
  have hn' := div_ne_zero hn u.nk
  have ho := (v.mem.mp (v.Y_over_k hk)).resolve_left hn'
  rw [v.law.div hn u.nk] at ho
  have he := (sub_nonneg.mp ho).eq_or_lt.resolve_right (no_inner hc h hn hl)
  obtain ⟨t,nt,hy⟩ := v.nonzero_value (div_mem u.state.2.2.2.2.2 u.state.1) hn'
    (by rw [v.law.div hn u.nk,he,sub_self])
  obtain ⟨a,b,f,hf⟩ := fast_data h hy nt
  have hs : Fast v s t a b := ⟨h,hy,nt,f,hf⟩
  rcases hs.classify hc with hs|⟨hr,rfl⟩
  · exact Or.inl hs
  rw [index,div_eq_iff v.pole.ne,one_mul] at hr
  exact Or.inr ⟨hr,h.growing,t,nt,hy⟩

end EndPlace

end QS.ClockCurve.Curve
