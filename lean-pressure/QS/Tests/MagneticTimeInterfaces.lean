module

import QS.Statements.MagneticTimeAnalytic
import QS.Defs.RegularBand
import Mathlib.Analysis.Analytic.Composition
import Mathlib.Analysis.Analytic.Linear

/-! For 33 and 34 a regular band supplies scalar MHD. Given the magnetic
flow and transport identity, 31 yields both time-analytic curves of S6 line 646. -/

namespace QS

example (time : MagneticTimeAnalytic) (V : Set E3) (B K : E3 → E3) (p s : E3 → ℝ)
    (I : Set ℝ) (band : IsRegularBand V B p s I)
    (D : Set (ℝ × E3)) (Φ : ℝ → E3 → E3) (flow : IsLocalMagneticFlow V B D Φ)
    (x : E3) (hx : (magneticTimes D x).Nonempty)
    (transport : ∀ t ∈ magneticTimes D x, fderiv ℝ (Φ t) x (K x) = K (Φ t x)) :
    AnalyticOnNhd ℝ (fun t => Φ t x) (magneticTimes D x) ∧
    AnalyticOnNhd ℝ (fun t => K (Φ t x)) (magneticTimes D x) := by
  have h := band.equilibrium
  obtain ⟨path, variation⟩ := time V B p
    ⟨h.isOpen, h.field_smooth, h.pressure_smooth, h.solenoidal, h.balance⟩
  have curve := flow.trajectory x hx
  refine ⟨path _ _ curve, ?_⟩
  intro t ht
  have a := variation D Φ flow x hx t ht
  let ev := ContinuousLinearMap.apply ℝ E3 (K x)
  apply ((ev.analyticAt _).comp a).congr
  exact Filter.eventually_of_mem (curve.isOpen.mem_nhds ht) (fun u hu => transport u hu)

end QS
