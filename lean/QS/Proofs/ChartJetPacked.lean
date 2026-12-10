module

public import QS.Proofs.ChartJetRing
public import QS.Proofs.ChartJetComponents
public import QS.Lib.CertDeriv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Interpretation of the packed derivative certificates. At depth n the integer numerator
represents the normalized jet times its integer denominator and the nth power of the bias. -/

@[expose] public section

namespace QS.Cert.ChartJet

open TStar ChartRows

noncomputable section

def scaled (k : Constants ℂ) : Derivation ℤ ChartRing ChartRing :=
  (512 : ChartRing) • ((D k).restrictScalars ℤ)

private theorem scaled_apply (k : Constants ℂ) (v : ChartRing) : scaled k v = 512 * D k v := rfl

private theorem component_correct (k : Constants ℂ) (j : ℕ) (i : Coord) (P : CPoly) (c : ℤ)
    (hx : chartVal k j = coord i)
    (h : checkTable x91Alph (dropVar B j) c (fieldTable i) P = true)
    (hs : (c : ℚ) = 512 * (fieldTable i).scale) :
    eval (chartVal k) P = mono (chartVal k) (dropVar B j) * scaled k (chartVal k j) := by
  rw [chart_table k h, hx]
  change _ = _ * ((512 : ChartRing) * D k (coord i))
  rw [Cert.D_coord]
  have hc : (c : ChartRing) = 512 * algebraMap ℚ ChartRing (fieldTable i).scale := by
    have hcast : algebraMap ℚ ChartRing 512 = (512 : ChartRing) := map_natCast _ 512
    simpa only [map_intCast, map_mul, hcast] using congrArg (algebraMap ℚ ChartRing) hs
  rw [hc]
  ring

theorem comps_correct (k : Constants ℂ) : ∀ c ∈ comps, eval (chartVal k) c.2 =
    mono (chartVal k) (dropVar B c.1) * scaled k (chartVal k c.1) := by
  intro c hc
  simp only [comps,List.mem_cons,List.not_mem_nil,or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact component_correct k 0 .t _ _ rfl component0 (by decide +kernel)
  · exact component_correct k 1 .c _ _ rfl component1 (by decide +kernel)
  · exact component_correct k 2 .d _ _ rfl component2 (by decide +kernel)
  · exact component_correct k 3 .a _ _ rfl component3 (by decide +kernel)
  · exact component_correct k 4 .u _ _ rfl component4 (by decide +kernel)
  · exact component_correct k 5 .v _ _ rfl component5 (by decide +kernel)
  · exact component_correct k 6 .eta _ _ rfl component6 (by decide +kernel)

theorem other_constant (k : Constants ℂ) (j : ℕ) (hj : j ∉ comps.map Prod.fst) :
    scaled k (chartVal k j) = 0 := by
  have h7 : ¬j < 7 := by
    intro h
    interval_cases j <;> exact hj (by decide +kernel)
  simp only [scaled, smul_apply, smul_eq_mul, Derivation.restrictScalars_apply, chartVal, h7, dite_false]
  split <;> simp [(D k).map_algebraMap]

def Packed (k : Constants ℂ) (P : CPoly) (den depth : ℕ) (z : ChartRing) : Prop :=
  eval (chartVal k) P = den * mono (chartVal k) B ^ depth * z

private theorem delta_power (k : Constants ℂ) (den n : ℕ) (β z : ChartRing) :
    β * D k ((den : ChartRing) * β ^ n * z) - n * ((den : ChartRing) * β ^ n * z) * D k β =
      den * β ^ (n+1) * D k z := by
  induction n with
  | zero => simp [Derivation.leibniz, smul_eq_mul, (D k).map_natCast] <;> ring
  | succ n ih =>
    rw [show (den : ChartRing) * β ^ (n+1) * z = β * (den * β ^ n * z) by ring, Derivation.leibniz]
    simp only [smul_eq_mul, Nat.cast_add, Nat.cast_one]
    linear_combination β * ih

theorem packed_next (k : Constants ℂ) {p q : CPoly} {d d' n j fac : ℕ} {z : ChartRing}
    (hc : fac * d' = 512 * d) (hf : 0 < fac)
    (h : checkDeriv B n comps p (addP (shiftP fac 0 q) (shiftP (-512) (B + 256^j) p)) = true)
    (hnc : noCarry (orAll ([(1, B+256^j)] : CPoly)) (orAll p) = true)
    (hb : digit B j < 255) (hp : Packed k p d n z) :
    Packed k q d' (n+1) (D k z + chartVal k j * z) := by
  let x := chartVal k
  let β := mono x B
  have e := checkDeriv_sound _ _ _ _ _ h x (scaled k) (comps_correct k) (other_constant k)
  rw [eval_addP, eval_shiftP x _ 0 q (fun t _ i => by simpa [digit] using digit_lt t.2 i),
    eval_shiftP x _ _ p (fun t ht => noCarry_terms hnc (s := (1,B+256^j)) List.mem_cons_self ht),
    mono_zero, mul_one, mono_add_unit x B j hb] at e
  change eval x p = (d : ChartRing) * β ^ n * z at hp
  simp only [scaled_apply, Int.cast_natCast, Int.cast_neg, Int.cast_ofNat] at e
  simp only [← show β = mono x B from rfl] at e
  rw [hp] at e
  have hd := delta_power k d n β z
  have hr : (fac : ChartRing) * (d' : ChartRing) = 512 * (d : ChartRing) := by simpa only [Nat.cast_mul, Nat.cast_ofNat] using congrArg (fun i : ℕ => (i : ChartRing)) hc
  change eval x q = (d' : ChartRing) * β ^ (n+1) * (D k z + x j * z)
  have hu : IsUnit (fac : ChartRing) := by
    simpa using ((isUnit_iff_ne_zero.mpr (Nat.cast_ne_zero.mpr hf.ne') :
      IsUnit (fac : ℚ)).map (algebraMap ℚ ChartRing))
  apply hu.mul_left_cancel
  have h₁ : scaled k ((d : ChartRing) * β ^ n * z) = 512 * D k ((d : ChartRing) * β ^ n * z) := rfl
  have h₂ : scaled k β = 512 * D k β := rfl
  linear_combination e + β * h₁ - n * (d * β ^ n * z) * h₂ +
    512 * hd - β ^ (n+1) * (D k z + x j * z) * hr

end
end QS.Cert.ChartJet
