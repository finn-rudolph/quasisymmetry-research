module

public import QS.Statements.TCoreOfParts
import Mathlib.SetTheory.Cardinal.Basic

namespace QS

open TStar

public theorem TCoreOfParts.proof : TCoreOfParts := by
  intro hConst hDim hDom hRows hSurface k hk I hPrime hJ hStable hMoving
  have ht : ¬ ConstMod I (coord .t) := fun hc =>
    hConst k (left_ne_zero_of_mul hk) I hPrime hJ hStable hc hMoving
  have hleThree : trdegMod I ≤ 3 := ((@hDim k hk I hPrime hStable ht).2 hJ).1
  obtain ⟨_, ⟨p, hpPos, hpNe, hpNine⟩, hNineJ⟩ := hRows k hk
  have hNine : nineRowIdeal k ≤ I := hNineJ.trans hJ
  have hneThree : trdegMod I ≠ 3 := fun hThree =>
    hpNe (hDom k hk I hPrime hStable hNine ht hThree p hpPos (hNine hpNine))
  have hleTwo : trdegMod I ≤ 2 := by
    apply (Cardinal.lt_natCast_add_one_iff (n := 2)).mp
    rw [← Nat.cast_succ]
    exact lt_of_le_of_ne hleThree hneThree
  exact lt_of_le_of_ne hleTwo (hSurface k hk I hPrime hJ hStable hMoving)

end QS
