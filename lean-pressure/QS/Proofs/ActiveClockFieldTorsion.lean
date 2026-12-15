module

public import QS.Lib.ActiveClockFieldActualPole
public import QS.Lib.ActiveClockFieldReality
public import QS.Lib.ActiveClockFieldTorsionLeading
import Mathlib.Algebra.CharP.IntermediateField

/-! Large-torsion argument at the formal center. -/

public section

namespace QS.ActiveClock.Torsion

open Pressure LaurentSeries IntermediateField LogOrder

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {r : ℕ}

/-- Dependence in X152 D §1, with only the first pair required in the
base. The second pair can be removed by the oscillator equation. -/
theorem Y_over_x (hr : d.RegularOn J) (hs : s ∈ J) (h : TaylorRowsThrough d s r)
    (he : PilotEquations d s) {A : IntermediateField ℂ ℂ⸨X⸩}
    (hk : taylorAt d.k s ∈ A) (hd : ∀ a ∈ A, derivative ℂ a ∈ A)
    (ha : taylorAt (d.modes.a 1 1) s ∈ A) (hb : taylorAt (d.modes.b 1 1) s ∈ A) :
    IsAlgebraic (over A (taylorAt d.x s)) (taylorAt d.Yc s) := sorry

/-- Signed compatibility in X152 D §2. -/
theorem signed_compatibility (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s r)
    (hy : IsAlgebraic (over (d.curvatureClockField s) (taylorAt d.x s)) (taylorAt d.Yc s))
    (ht : Transcendental (d.curvatureClockField s) (taylorAt d.Yc s))
    {o : ℂ⸨X⸩ → ℚ} (p : AtY (jetVars d s) laurentD.intDeriv o)
    (ho : DifferentialPole (realBase (d.curvatureClockField s)) (taylorAt d.Yc s) o (derivative ℂ))
    {j : ℂ⸨X⸩} (hj : j = HahnSeries.C Complex.I ∨ j = -HahnSeries.C Complex.I)
    (hu : Higher o (U (jetVars d s) - j) 0) (hv : Higher o (V (jetVars d s) - j) 0) :
    Resonance (jetVars d s) j := sorry

theorem projection (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (hi : HasIncrementsOn d J) (hr2 : 2 ≤ r) (hr4 : r ≤ 4)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r) (he : PilotEquations d s) :
    IsAlgebraic (d.curvatureClockField s) (taylorAt d.Yc s) := by
  by_contra ht
  have hcoeff := coeffs_mem hr hc hs
  have hy := Y_over_x hr hs h he (curvature_le d s (k_mem d s)) (curvatureClock_D_mem d s)
    (hcoeff 19 (by decide)) (hcoeff 20 (by decide))
  obtain ⟨o, p, ho⟩ := actual_pole hr hc hs h he hy ht
  let := charZero_of_injective_algebraMap (algebraMap ℂ ℂ⸨X⸩).injective
  have hi' : (HahnSeries.C Complex.I : ℂ⸨X⸩) ^ 2 = -1 := by
    rw [← map_pow, Complex.I_sq, map_neg, map_one]
  obtain ⟨j, hj, hu, hv⟩ := (p.plane p.leading).signed hi'
  have hsigned := signed_compatibility hr hc hs h hy ht p ho hj hu hv
  obtain ⟨h₁, h₂, hk⟩ := resonant_end hr hs h hj hsigned
  have hy' := Y_over_x hr hs h he (k_mem d s) (curvature_D_mem d s)
    (by rw [h₁]; exact zero_mem _) (by rw [h₂]; exact zero_mem _)
  exact ht (constant_end hr hc hs hi hr2 hr4 h ha hy' hk)

end QS.ActiveClock.Torsion
