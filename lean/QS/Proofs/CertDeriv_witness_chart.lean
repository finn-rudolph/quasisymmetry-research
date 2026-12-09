module

public import QS.Statements.CertDeriv_witness_chart
import QS.Lib.CertChart
import Mathlib.Tactic

/-! The careful referee's proof (`swarm/M169/review/referee_chart_witness.lean.txt`), on the lane's chart lemmas:
seven `checkTable` bridges by `decide +kernel` (X91's frozen `D_t … D_e` against the stored components), then
`chart_table` and `D_coord`. -/

namespace QS

open Cert TStar

theorem CertDeriv_witness_chart.dcoord (k : Constants ℂ) (i : Coord) :
    ((512 : ℤ) • (D k).restrictScalars ℤ) (coord i) =
      (512 : ChartRing) * (algebraMap ℚ ChartRing (fieldTable i).scale *
        (fieldTable i).numerator (chartSymbols k)) := by
  rw [smul_apply, Derivation.coe_restrictScalars, D_coord, zsmul_eq_mul]
  norm_num

theorem CertDeriv_witness_chart.sc (q : ℚ) (n : ℕ) (h : (512 : ℚ) * q = n) :
    (512 : ChartRing) * algebraMap ℚ ChartRing q = n := by
  rw [← map_ofNat (algebraMap ℚ ChartRing) 512, ← map_mul, h, map_natCast]

open CertDeriv_witness_chart in
public theorem CertDeriv_witness_chart.proof : CertDeriv_witness_chart := by
  intro k
  refine ⟨?_, ?_⟩
  · intro c hc
    simp only [Witness.d30_comps, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · rw [chart_table k (s := dropVar Witness.d30_B 0) (c := 512) (T := Data.D_t) (by decide +kernel),
        show chartVal k 0 = coord .t by simp [chartVal], dcoord]
      have hs := sc Data.D_t.scale 512 (by norm_num [Data.D_t])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 1) (c := 512) (T := Data.D_c) (by decide +kernel),
        show chartVal k 1 = coord .c by simp [chartVal], dcoord]
      have hs := sc Data.D_c.scale 512 (by norm_num [Data.D_c])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 2) (c := 512) (T := Data.D_d) (by decide +kernel),
        show chartVal k 2 = coord .d by simp [chartVal], dcoord]
      have hs := sc Data.D_d.scale 512 (by norm_num [Data.D_d])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 3) (c := 512) (T := Data.D_a) (by decide +kernel),
        show chartVal k 3 = coord .a by simp [chartVal], dcoord]
      have hs := sc Data.D_a.scale 512 (by norm_num [Data.D_a])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 4) (c := 16) (T := Data.D_u) (by decide +kernel),
        show chartVal k 4 = coord .u by simp [chartVal], dcoord]
      have hs := sc Data.D_u.scale 16 (by norm_num [Data.D_u])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 5) (c := 16) (T := Data.D_v) (by decide +kernel),
        show chartVal k 5 = coord .v by simp [chartVal], dcoord]
      have hs := sc Data.D_v.scale 16 (by norm_num [Data.D_v])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
    · rw [chart_table k (s := dropVar Witness.d30_B 6) (c := 1) (T := Data.D_e) (by decide +kernel),
        show chartVal k 6 = coord .eta by simp [chartVal], dcoord]
      have hs := sc Data.D_e.scale 1 (by norm_num [Data.D_e])
      simp only [fieldTable]
      rw [← mul_assoc (512 : ChartRing), hs]
      push_cast; ring
  · intro j hj
    simp [Witness.d30_comps] at hj
    unfold chartVal
    split_ifs with h1 h2
    · omega
    · simp
    · simp

end QS
