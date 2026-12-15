module

public import QS.Defs.PressureClock
import QS.Lib.ActiveClockFieldRates
import QS.Lib.ActiveClockFieldRecovery
import QS.Lib.ParticularAlgDependence
import QS.Lib.ParticularAlgDeriv
import Mathlib.Tactic.IntervalCases

/-! From the actual P6 rows to a single Taylor center. At a center of
lower algebraicity, only the entries σ and pD are needed for clock recovery. -/

public section

namespace QS

open Pressure ActiveClock IntermediateField

variable {J : Set ℝ} {d : PressureData} {s : ℝ}

/-- Riccati and all ten rows vanish to every order at an interior center.
The index split follows QS/Tests/PressureP6Interfaces. -/
theorem Pressure.P6.taylorRowsThrough (h : P6 d J) (hr : d.RegularOn J) (hs : s ∈ J) :
    TaylorRowsThrough d s 4 := by
  refine ⟨absent_at hr hs (fun l hl => sub_eq_zero.mpr (h.1.1.1 l hl)), ?_⟩
  intro m hlo hhi
  change m ≤ 5 at hhi
  refine ⟨absent_at hr hs ?_, fun i hi hi' => absent_at hr hs ?_⟩
  · intro l hl
    interval_cases m
    · exact (h.1.1.2 l hl).1
    · exact (h.1.1.2 l hl).2.2
    · exact (h.1.2 l hl).2.2
    · exact (h.2 l hl).2.2.2
  · intro l hl
    interval_cases m <;> interval_cases i
    · exact (h.1.1.2 l hl).2.1
    · exact (h.1.2 l hl).1
    · exact (h.1.2 l hl).2.1
    · exact (h.2 l hl).1
    · exact (h.2 l hl).2.1
    · exact (h.2 l hl).2.2.1

/-- Dk = k (pD + n σ) is algebraic over ℂ(k). -/
private theorem derivative_mem (ha : d.LowerAlgebraicAt s) (hr : d.RegularOn J) (hs : s ∈ J) :
    LaurentSeries.derivative ℂ (taylorAt d.k s) ∈ ParticularAlg.alg (taylorAt d.k s) := by
  let k := taylorAt d.k s
  have hu : taylorAt d.σ s ∈ ParticularAlg.alg k := mem_algebraicClosure_iff.mpr (ha 1)
  have hp : taylorAt d.pD s ∈ ParticularAlg.alg k := mem_algebraicClosure_iff.mpr (ha 2)
  rw [D_k hr hs, x_eq, ← algebraMap_C]
  exact mul_mem (ParticularAlg.self_mem k)
    (sub_mem hp (mul_mem (neg_mem (ParticularAlg.const_mem k _)) hu))

/-- The relative algebraic closure of ℂ(k) is stable under differentiation.
Recover the clock there by the terminal lemma of companion 24, then exchange. -/
theorem PressureData.LowerAlgebraicAt.curvature_algebraic (ha : d.LowerAlgebraicAt s)
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (hi : HasIncrementsOn d J) (h : TaylorRowsThrough d s 4) (act : d.ActiveThroughAt s 4) :
    IsAlgebraic (d.clockField s) (taylorAt d.k s) := by
  have hk := derivative_mem ha hr hs
  have hclock : IsAlgebraic (adjoin ℂ {taylorAt d.k s}) (d.clockAt s) :=
    clock_of_state hr hc hs hi h (by decide) le_rfl act
      (fun _ hy => ParticularAlg.deriv_mem hk hy) (mem_adjoin_simple_self ℂ _) (ha 1)
  exact IntermediateField.isAlgebraic_adjoin_iff.mpr
    (ParticularAlg.EndPoint.exchange (clock_transcendental hc.1 s) hclock)

/-- Constant curvature on the real interval gives an algebraic series
directly, without the moving-arc hypothesis of companion 20. -/
theorem PressureData.curvature_algebraic_of_not_moves (hr : d.RegularOn J)
    (hs : s ∈ J) (hm : ¬d.MovesOn J) :
    IsAlgebraic (d.clockField s) (taylorAt d.k s) := by
  have he : Filter.EventuallyEq (nhds s) d.k (fun _ => d.k s) :=
    Filter.eventually_of_mem (hr.isOpen.mem_nhds hs) fun t ht =>
      by_contra fun h => hm ⟨t, ht, s, hs, h⟩
  rw [taylor_congr he, taylor_const]
  exact algebraic_of_mem (C_mem _ _)

end QS
