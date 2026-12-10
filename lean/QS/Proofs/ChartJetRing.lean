module

public import QS.Proofs.Bridge_TStar4
public import QS.Statements.ChartIdentities
public import QS.Lib.CertChart
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Tactic.Ring

/-! Normalized quadrupole jets in the Laurent chart. Apply the chart chain rule to a
polynomial representative and differentiate Q times the preceding normalized jet. -/

@[expose] public section

namespace QS.ChartRows

open TStar

noncomputable section

def ringJet (k : Constants ℂ) (b : Bool) : ℕ → ChartRing
  | 0 => 1
  | 1 => coord (if b then .v else .u)
  | n+2 => D k (ringJet k b (n+1)) + coord (if b then .v else .u) * ringJet k b (n+1)

theorem iteratedDeriv_eq_ringJet {P : ℝ → Coord → ℂ} {I : Set ℝ} (hI : IsOpen I)
    (k : Constants ℂ) (b : Bool) (hpos : ∀ r ∈ I, ∀ j, P r (position j) ≠ 0)
    (hP : ∀ r ∈ I, ∀ i, HasDerivAt (fun s => P s i) (polyEval (P r) (field k i)) r)
    {q : ℝ → ℂ} (hq : ∀ s ∈ I, HasDerivAt q (q s * P s (if b then .v else .u)) s) (n : ℕ) :
    ∀ s ∈ I, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (P s) → iteratedDeriv n q s = q s * φ (ringJet k b n) := by
  induction n with
  | zero => intro s hs φ hφ; simp [ringJet]
  | succ n ih =>
    cases n with
    | zero => intro s hs φ hφ; rw [iteratedDeriv_one,(hq s hs).deriv,ringJet,hφ]
    | succ n =>
      intro s hs φ hφ
      obtain ⟨p,hp⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations (ringJet k b (n+1))
      change proj p = ringJet k b (n+1) at hp
      have he : iteratedDeriv (n+1) q =ᶠ[nhds s] fun r => q r * polyEval (P r) p :=
        Filter.eventuallyEq_of_mem (hI.mem_nhds hs) fun r hr => by
          rw [ih r hr _ (isChartPoint_chartEval (P r) (hpos r hr)),← hp,chartEval_proj]
      have hd := (hq s hs).mul (hasDerivAt_polyEval (hpos s hs) (hP s hs) p)
      rw [iteratedDeriv_succ,(hd.congr_of_eventuallyEq he).deriv,ringJet,← hp,map_add,map_mul,hφ,
        hφ.unique (isChartPoint_chartEval (P s) (hpos s hs)),D,chartDerivation_proj,chartEval_proj,chartEval_proj]
      ring

end
end QS.ChartRows
