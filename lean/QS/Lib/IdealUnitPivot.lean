module

public import Mathlib.RingTheory.Ideal.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

public section

namespace Ideal

/-- Isolate one generator in a linear combination in an ideal. Only its own
coefficient needs to be a unit, and the other summands may vanish for any reason. -/
theorem mem_of_unit_pivot {A ι : Type*} [CommRing A] [Fintype ι] (I : Ideal A) (c v : ι → A)
    (i : ι) (hc : IsUnit (c i)) (hs : ∑ j, c j * v j ∈ I)
    (ho : ∀ j, j ≠ i → c j * v j ∈ I) : v i ∈ I := by
  classical
  have h := I.sum_mem (t := Finset.univ.erase i) fun j hj => ho j (Finset.ne_of_mem_erase hj)
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ i)] at hs
  exact (I.unit_mul_mem_iff_mem hc).mp (by simpa only [add_sub_cancel_left] using I.sub_mem hs h)

end Ideal
