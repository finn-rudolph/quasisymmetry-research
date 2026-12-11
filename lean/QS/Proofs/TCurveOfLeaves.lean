module

public import QS.Statements.TCurveOfLeaves
import QS.Lib.CurveParameterPlace
import QS.Lib.PositionField
import QS.Proofs.SurfaceParameters
import Mathlib.Tactic.NormNum

namespace QS

open TStar

private theorem nonneg_of_double {v : WithTop ℤ} (h : 0 ≤ 2 • v) : 0 ≤ v := by
  contrapose! h
  obtain ⟨n,rfl⟩ := WithTop.ne_top_iff_exists.mp (ne_of_lt (h.trans (show (0 : WithTop ℤ) < ⊤ by decide)))
  simpa only [two_nsmul, ← WithTop.coe_add, ← WithTop.coe_zero, WithTop.coe_lt_coe] using
    (add_neg (WithTop.coe_lt_coe.mp h) (WithTop.coe_lt_coe.mp h))

public theorem TCurveOfLeaves.proof : TCurveOfLeaves := by
  intro cells noI noII noIII k hk I hI hJ hs hm hd
  by_contra hn
  obtain ⟨ν, hν, ht⟩ := exists_curve_parameter_zero I hd _
    (transcendental_of_nonconstant I _ hn)
  let v := ν.comap (toFF I)
  let t := coord .t
  let x := xMean k
  let l := ell k
  let w := coord .c - coord .d
  let z := spin k
  change 0 < v t at ht
  have hconst (a : ℂ) (ha : a ≠ 0) : v (algebraMap ℂ ChartRing a) = 0 := by
    change ν (toFF I _) = 0
    rw [toFF_complex]
    exact hν.trivial_on_const _ ha
  have two : v 2 = 0 := by simpa only [map_ofNat] using hconst 2 (by norm_num)
  have ht2 : 0 < v (algebraMap ℂ ChartRing (k.dl / 2) * t) := by
    rwa [v.map_mul, hconst _ (div_ne_zero (left_ne_zero_of_mul hk) (by norm_num)), zero_add]
  have hw : v w = v (z - algebraMap ℂ ChartRing (k.dl / 2) * t) := by
    rw [show z - algebraMap ℂ ChartRing (k.dl / 2) * t = 2 * w by
      exact add_sub_cancel_right .., v.map_mul, two, zero_add]
  have hwb (hz : 0 ≤ v z) : 0 ≤ v w := hw ▸ v.map_le_sub hz ht2.le
  have hwp (hz : 2 • v z + v t = 0) : 2 • v w + v t = 0 := by
    have hneg : v z < 0 := by
      by_contra! h
      exact (lt_irrefl (0 : WithTop ℤ)) (ht.trans_le ((le_add_of_nonneg_left (nsmul_nonneg h 2)).trans_eq hz))
    rwa [hw, v.map_sub_eq_of_lt_left (hneg.trans ht2)]
  rcases cells k hk I hI hJ hs hm hd ν hν ht with h | h | h | h
  · obtain ⟨hx, hl, hz⟩ := h
    have hF := hconst _ (right_ne_zero_of_mul hk)
    have he : v (x ^ 2) = 0 := (v.map_eq_of_lt_sub (hF.trans_lt hx)).trans hF
    rw [v.map_pow] at he
    exact noI k hk I hI hJ hs hm hd ν hν ht (nonneg_of_double he.ge) (.inl ⟨hl, hwb hz⟩)
  · obtain ⟨hx, _, hz, hl⟩ := h
    exact noI k hk I hI hJ hs hm hd ν hν ht hx.ge
      (.inr ⟨hl.imp id And.left, hwp hz⟩)
  · obtain ⟨_, hl, hz, hx⟩ := h
    apply noII k hk I hI hJ hs hm hd ν hν ht _ _ hl
    · rcases hx with hx | ⟨hx, _⟩
      · exact hx.ge
      · exact nonneg_of_double (ht.le.trans_eq hx.symm)
    · apply hwb
      rcases hz with hz | hz
      · exact hz.ge
      · exact nonneg_of_double (ht.trans hz).le
  · obtain ⟨hx, hl, hz⟩ := h
    have h2x : v (2 * x) = v x := by rw [v.map_mul, two, zero_add]
    have hle : v x ≤ v l := by
      rw [show l = (l + 2 * x) - 2 * x from (add_sub_cancel_right ..).symm]
      exact v.map_le_sub hl.le h2x.ge
    apply noIII k hk I hI hJ hs hm hd ν hν ht hx
      (hx ▸ add_le_add_left (nsmul_le_nsmul_right hle 2) (v t))
    rcases hz with ⟨hz, _⟩ | ⟨hz, _⟩
    · exact add_nonneg (nsmul_nonneg (hwb hz) 2) ht.le
    · exact (hwp hz).ge

end QS
