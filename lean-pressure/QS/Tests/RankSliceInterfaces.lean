module

import QS.Statements.RankOneDisk
import QS.Statements.TransverseKernelRigidity
import QS.Statements.BinormalMixedRigidity
import QS.Statements.BinormalSliceRigidity
import QS.Statements.RankOneCircle
import QS.Proofs.BinormalSliceRigidity
import QS.Proofs.RankSliceConic
import QS.Proofs.RankSliceDrift
import QS.Proofs.RankSlicePhysical
import QS.Proofs.OneCircleMain

/-! Lane M233. Interfaces of companion 15: 12 alone supplies 15 (up to the three named open
lemmas of `RankSlice*`), so 16 needs only 12, 13 and 14 as parameters. -/

namespace QS.RankSliceTest

-- 15 from 12, and 16 from 12–14 through M226's assembly.
example (h12 : RankOneDisk) (h13 : TransverseKernelRigidity) (h14 : BinormalMixedRigidity) :
    RankOneCircle :=
  OneCircle.rankOneCircle_of h12 h13 h14 (RankSlice.binormalSliceRigidity_of h12)

-- The conic exclusion with `y = 0` (no mixed arc): the drift is `m' = 1`, the wave has
-- `v = c = 0`, and no relation `P₁ + 2P₂m + P₃(m² + ν²) = 0` survives on an arc with `x ≠ 0`.
example {E P₁ P₂ P₃ : ℝ} {w x m : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hw : Differentiable ℝ w) (hm : Differentiable ℝ m)
    (hpos : ∀ s ∈ Set.Ioo a b, 0 < w s) (hwd : ∀ s ∈ Set.Ioo a b, deriv w s = 2 * w s * x s)
    (hmd : ∀ s ∈ Set.Ioo a b, deriv m s = 1)
    (hen : ∀ s ∈ Set.Ioo a b, x s ^ 2 = E - w s / 4) (hx : ∀ s ∈ Set.Ioo a b, x s ≠ 0)
    (hrel : ∀ s ∈ Set.Ioo a b, P₁ + 2 * P₂ * m s + P₃ * (m s ^ 2 + (w s)⁻¹ ^ 2) = 0) :
    P₁ = 0 ∧ P₂ = 0 ∧ P₃ = 0 :=
  RankSlice.conic_coeffs_zero (y := fun _ => 0) (v := 0) (c := 0) hab hw hm hpos hwd
    (fun s hs => by rw [hmd s hs]; simp) (fun s hs => by simpa using hen s hs)
    (fun s _ => by simp) hx hrel

end QS.RankSliceTest
